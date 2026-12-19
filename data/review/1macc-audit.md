# 1Macc: the final audit's changes

Built by `python -m pipeline audit 1Macc --proposals` from the readers' verses (`data/review/audit/1Macc/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Spelling, macrons and word forms

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **1:7** (form) slip: long s read as f; 1738 adfectatores in the read lines (leaf 1096, col 0, line 38; page not re-read); 1573 prints aſſectatores (canvas 669, image seen: no crossbar, as the ſ of ſuos beside it); the Greek παῖδας, his companions; adsectātōrēs as the settled 1 Kgs, 2 Chr, Esth
    **Apply:** `1Macc.1.7` la: `adfectātōrēs` → `adsectātōrēs`

2. **1:22** (form) macrons missing (Gaffiot appositīcius; the settled OT writes appositītiōrum)
    **Apply:** `1Macc.1.22` la: `appositiciorum,` → `appositīciōrum,`

3. **3:22** (form) adverb modo, not the ablative modō
    **Apply:** `1Macc.3.22` la: `modō` → `modo`

4. **3:37** (form) -mpt- (approved sumtus → sumptus, adsumto → adsumpto; adsūmptā 1×, adsūmptīs 13× settled); 1738 adsumta
    **Apply:** `1Macc.3.37` la: `adsūmtā` → `adsūmptā`

5. **5:19** (form) prœlium as everywhere else in the book (23×); 1738 prælio
    **Apply:** `1Macc.5.19` la: `præliō` → `prœliō`

6. **10:30** (form) note: the quoted ablatives take their macrons (ex Samarīā et Galilæā, the Vulgate's ex Samaria et Galilaea)
    **Apply:** `1Macc.10.30` la: `Samarīa` → `Samarīā`
    **Apply:** `1Macc.10.30` la: `Galilæa’` → `Galilæā’`

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

7. **1:1** (punct) 2.4 detached apposition marked off (as 2:1); no comma before et joining two ablative absolutes
    **Apply:** `1Macc.1.1` la: `Alexander` → `Alexander,`
    **Apply:** `1Macc.1.1` la: `fīlius` → `fīlius,`
    **Apply:** `1Macc.1.1` la: `rēge,` → `rēge`

8. **2:55** (punct) 2.4 gerundive phrase marked off both sides (as 2:59); no comma between subject and verb
    **Apply:** `1Macc.2.55` la: `Jōsua` → `Jōsua,`

9. **3:6** (punct) 2.4 no comma before et joining two ablative absolutes
    **Apply:** `1Macc.3.6` la: `improbīs,` → `improbīs`

10. **3:46** (punct) 2.4 participle phrase marked off both sides
    **Apply:** `1Macc.3.46` la: `locus` → `locus,`

11. **8:6** (punct) 2.4 participle phrase (centum … habēns) marked off both sides
    **Apply:** `1Macc.8.6` la: `eōs` → `eōs,`

12. **8:22** (punct) 2.4 participle phrase marked off both sides
    **Apply:** `1Macc.8.22` la: `exemplum` → `exemplum,`

13. **11:23** (punct) 2.2 verse-final colon leads into nothing (11:24 goes on with sūmptōque): → ;
    **Apply:** `1Macc.11.23` la: `commīsit:` → `commīsit;`

## Edge cases, for Nathan

**Decision:** accept all (Claude, under Nathan's order of 2026-12-16: "Work through the whole night, pacing yourself. Accept any recommendations you propose, and proceed to the next books."; on the recommendation below). Applied 2026-12-19.

Recommendation: accept all sixteen. Commas by the settled rules (1:23, 4:56, 9:11, 12:6, 12:16, 12:47, 14:22); 1:64's note opens with the house formula; *Alcimī*/*Alcimō* take their long endings (7:5, 7:9, 7:20, 7:23), as the forms row itself writes them; the letters at 10:18 and 12:20 in paragraphs of their own, as the others; 8:12 runs on in the report of the Romans; 15:36 a new paragraph at Athenobius' return.

Words checked: 1:7 *adsectātōrēs* for *adfectātōrēs* (1573 canvas 669, image seen: aſſectatores; 1554 hOCR canvas 575 the same; 1738's page not re-read, so `text/orig/` keeps the read lines' *adfectatores* until it is). Kept as Castellio printed them (1573 hOCR): 4:10 *memorēs este* (canvas 673), 9:36 *Mēdabā ingressī* (canvas 679), against the Greek. 7:32 *quīngentīs* kept (the Greek and the Vulgate 5,000, the NRSVue 500), no note. For Nathan's later reading: names the harmonization may have missed, *Joppem* (12:33, 15:28) beside *Joppēn*, *Jaribī* (14:29) beside *Jōaribō* (2:1), *Jambrinos*, *Zabadei*, *Arathi* unmarked; whether 10:20 *Simulque* opens a paragraph; *Carnai*/*Carnaim* (5:26, 5:43–44); and 1 Sam 16:15 *adfectātōrēs* (1554 hOCR *affectatores*, canvas 161; not seen on the page).

14. **1:23** (punct) 2.4 no comma between object and verb (antecedent inside the relative)
    **Apply:** `1Macc.1.23` la: `thēsaurōs,` → `thēsaurōs`

15. **1:64** (note) house formula, true of both (Greek 1:64, Vulgate 1:67)
    **Apply:** `1Macc.1.64` la: `Hīc additur Græcē et in Vulgātā:` → `Versiōnēs antīquæ addunt`

16. **4:56** (punct) ruling 4B: short et … et list
    **Apply:** `1Macc.4.56` la: `lætī,` → `lætī`
    **Apply:** `1Macc.4.56` la: `salūte,` → `salūte`

17. **7:5** (form) 2nd-declension ending long (forms row 7:20 itself writes Alcimō); a name, so edge
    **Apply:** `1Macc.7.5` la: `Alcimi,` → `Alcimī,`

18. **7:9** (form) ending long, as 7:5
    **Apply:** `1Macc.7.9` la: `Alcimo` → `Alcimō`

19. **7:20** (form) ending long; data/decisions/1Macc.forms.tsv 7:20 writes dēlēgātā Alcimō prōvinciā
    **Apply:** `1Macc.7.20` la: `Alcimo` → `Alcimō`

20. **7:23** (form) ending long, as 7:5
    **Apply:** `1Macc.7.23` la: `Alcimo` → `Alcimō`

21. **8:12** (para) 2.7 merge: the report of the Romans runs on (8:1–16); no break in 1738 or the NRSVue (next at 17)
    **Apply:** `1Macc.8.12` la: `\p \v 12` → `\v 12`

22. **9:11** (punct) 2.3 the three ut clauses are a list without commas of their own: ; → , (the list runs on to 9:12 Bacchidēs in dextrō cornū)
    **Apply:** `1Macc.9.11` la: `dīvīsus;` → `dīvīsus,`
    **Apply:** `1Macc.9.11` la: `præcēderent;` → `præcēderent,`

23. **10:18** (para) letters stand in paragraphs of their own, as 10:25, 11:30, 12:6, 13:36, 15:2, 15:16
    **Apply:** `1Macc.10.18` la: `\v 18` → `\p \v 18`

24. **12:6** (punct) ruling 4B: et … et list of short phrases, no commas
    **Apply:** `1Macc.12.6` la: `pontifex,` → `pontifex`
    **Apply:** `1Macc.12.6` la: `senātus,` → `senātus`

25. **12:16** (punct) 2.4 no comma before et joining the two objects, none between object and verb
    **Apply:** `1Macc.12.16` la: `Antiochī,` → `Antiochī`
    **Apply:** `1Macc.12.16` la: `fīlium,` → `fīlium`

26. **12:20** (para) the letter in a paragraph of its own after its heading (12:19), as 12:5–6
    **Apply:** `1Macc.12.20` la: `\v 20` → `\p \v 20`

27. **12:47** (punct) 2.3 ; before the relative quōrum → , (a connecting relative: Nathan's call)
    **Apply:** `1Macc.12.47` la: `mīllibus;` → `mīllibus,`

28. **14:22** (punct) 2.4 no comma before et joining the two subjects (as 12:16); the apposition Jūdæōrum lēgātī stays marked off
    **Apply:** `1Macc.14.22` la: `Antiochī,` → `Antiochī`

29. **15:36** (para) 2.7 after Simon's speech the narrative turns to Athenobius's return; NRSVue breaks here
    **Apply:** `1Macc.15.36` la: `\v 36` → `\p \v 36`
