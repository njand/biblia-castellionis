# 2Macc: the final audit's changes

Built by `python -m pipeline audit 2Macc --proposals` from the readers' verses (`data/review/audit/2Macc/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Spelling, macrons and word forms

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **2:10** (form) S: -mps- as Gaffiot and the settled text (sūmps- 110×; approved sumtum → sumptum, consumti → consumpti); only these two -ms- forms in text/
    **Apply:** `2Macc.2.10` la: `cōnsūmsisset,` → `cōnsūmpsisset,`
    **Apply:** `2Macc.2.10` la: `absūmsisset;` → `absūmpsisset;`

2. **2:30** (form) S: genitive domūs
    **Apply:** `2Macc.2.30` la: `domus` → `domūs`

3. **5:14** (form) S: vēneō, as the approved vaeniitque → veniitque, vaenirent → venirent
    **Apply:** `2Macc.5.14` la: `væniērunt.` → `vēniērunt.`

4. **5:18** (form) S: ablative after ab (macron); fustigio left, see r1.md
    **Apply:** `2Macc.5.18` la: `audācia` → `audāciā`

5. **9:8** (form,punct) S: adverb *modo* (just now), not the ablative *modō* (1738 *qui modo*, Greek ἄρτι; cf. 13:11 *modo*); 2.4 *is, humī dējectus,* marked off
    **Apply:** `2Macc.9.8` la: `modō,` → `modo,`
    **Apply:** `2Macc.9.8` la: `is humī` → `is, humī`

6. **13:22** (form) S: *Bethsūr-* as 13:19 *Bethsūra*, 11:5 *Bethsūram*; the suffix *-ēnsis* long
    **Apply:** `2Macc.13.22` la: `Bethsurensibus` → `Bethsūrēnsibus`

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

7. **1:3** (punct) 2.4 no comma before -que joining two gerund genitives of one mentem
    **Apply:** `2Macc.1.3` la: `suī,` → `suī`

8. **1:23** (punct) 2.4 dum clause marked off both sides; Castellio's comma in cum … tum restored (4B does not cover cum … tum; orig quum ceteris, tum)
    **Apply:** `2Macc.1.23` la: `Intereā` → `Intereā,`
    **Apply:** `2Macc.1.23` la: `cēterīs` → `cēterīs,`

9. **2:13** (punct) Castellio's comma in cum … tum restored (4B does not cover cum … tum; orig quum in aliis scriptis, tum)
    **Apply:** `2Macc.2.13` la: `scrīptīs` → `scrīptīs,`

10. **3:6** (punct) 2.4 participle phrase marked off both sides
    **Apply:** `2Macc.3.6` la: `quæ` → `quæ,`

11. **5:5** (punct) 2.4 no comma before the accusative and infinitive
    **Apply:** `2Macc.5.5` la: `exstitisset,` → `exstitisset`

12. **6:1** (punct) 2.4 no comma before -que joining two infinitives of one cōgeret
    **Apply:** `2Macc.6.1` la: `dēscīscere,` → `dēscīscere`

13. **6:2** (punct) 2.4 no comma before ac joining infinitives of one cōgeret (as 6:1)
    **Apply:** `2Macc.6.2` la: `polluere,` → `polluere`

14. **8:35** (punct) 2.4 the participle phrase after *is* marked off on both sides
    **Apply:** `2Macc.8.35` la: `is auxiliō` → `is, auxiliō`

15. **10:11** (punct) 2.4 participle phrase marked off
    **Apply:** `2Macc.10.11` la: `Is` → `Is,`

16. **11:34** (punct) 2.4 detached apposition marked off
    **Apply:** `2Macc.11.34` la: `Mānlius` → `Mānlius,`
    **Apply:** `2Macc.11.34` la: `lēgātī` → `lēgātī,`

17. **12:2** (punct) 2.4 detached appositions *Gennæī fīlius*, *Cyprī prætor* marked off
    **Apply:** `2Macc.12.2` la: `Apollōnius` → `Apollōnius,`
    **Apply:** `2Macc.12.2` la: `Nīcānor` → `Nīcānor,`

18. **12:12** (punct) 2.4 participle phrase marked off
    **Apply:** `2Macc.12.12` la: `Jūdās` → `Jūdās,`

19. **12:14** (punct) 2.4 participle phrase marked off
    **Apply:** `2Macc.12.14` la: `Quī` → `Quī,`

20. **12:32** (punct) 2.4 detached apposition marked off
    **Apply:** `2Macc.12.32` la: `Gorgiam` → `Gorgiam,`

21. **12:35** (punct) 2.4 no comma between the subject *quīdam Thrāx eques* and its verb (*eques, eī* → *eques eī*)
    **Apply:** `2Macc.12.35` la: `eques, eī` → `eques eī`

22. **14:1** (punct) 2.4 detached apposition marked off
    **Apply:** `2Macc.14.1` la: `Dēmētrium` → `Dēmētrium,`

23. **14:15** (punct) 2.4 participle phrase marked off
    **Apply:** `2Macc.14.15` la: `illī` → `illī,`
    **Apply:** `2Macc.14.15` la: `cōnspersī` → `cōnspersī,`

24. **14:17** (punct) 2.4 detached apposition marked off
    **Apply:** `2Macc.14.17` la: `Simōn` → `Simōn,`
    **Apply:** `2Macc.14.17` la: `frāter` → `frāter,`

25. **14:44** (punct) 2.4 the second ablative absolute *datō locō* closed by a comma
    **Apply:** `2Macc.14.44` la: `locō` → `locō,`

## Edge cases, for Nathan

**Decision:** accept all (Claude, under Nathan's order of 2026-12-16: "Work through the whole night, pacing yourself. Accept any recommendations you propose, and proceed to the next books."; on the recommendation below). Applied 2026-12-19.

Recommendation: accept all eighteen. The 1:1 note opens with the house formula (*Castelliō hunc quoque librum …*); paragraphs where a letter's body follows its salutation (1:2, 1:11) and where the narrative turns and the NRSVue breaks (3:14, 3:35, 4:35, 10:10, 11:12, 12:36, 12:38); short asides in brackets set as commas (1:13, 1:18, 2:18, 4:36, 11:3); 9:9 one *adeō ut* clause; 12:31 no comma before *-que*; 12:44 *revīctūrōs* (from *revīvō*, *vīctum*).

Words checked and kept as Castellio printed them (hOCR of 1573 and 1554): 8:6 *oppida virōsque* (1573 canvas 694, 1554 canvas 599; the Greek villages); 10:35 *vīcēsimō quīntō diē* (1573 canvas 696, 1554 canvas 602), where the Greek has twenty young men at dawn of the fifth day and his own 10:33 four days: a candidate note for Nathan, not added. For Nathan's later reading: 5:18 *fustigium*, which no source knows, left unmarked; *Chasleu* (1:9, 1:18) beside *Casleu* (10:5, 1 Maccabees), both as 1738 prints them; 14:19 *Matthathīam* beside 1 Maccabees' *Mattathīās*. The four notes checked and kept.

26. **1:1** (note) note opens with the house formula Castelliō … (as 1 Macc 1:1); words unchanged otherwise; content checked: accurate
    **Apply:** `2Macc.1.1` la: `Hunc` → `Castelliō hunc`
    **Apply:** `2Macc.1.1` la: `Castelliō ex` → `ex`

27. **1:2** (para,punct) para (edge): the letter's body after its salutation, as the NRSVue; punct (high): apposition suīs fīdīs cultōribus closed (2.4)
    **Apply:** `2Macc.1.2` la: `\v 2` → `\p \v 2`
    **Apply:** `2Macc.1.2` la: `cultōribus` → `cultōribus,`

28. **1:11** (para) the second letter's body after its salutation (1:10), as the NRSVue
    **Apply:** `2Macc.1.11` la: `\v 11` → `\p \v 11`

29. **1:13** (punct) short aside, not a long parenthesis: commas (brief, brackets)
    **Apply:** `2Macc.1.13` la: `invictō (ut vidēbātur)` → `invictō, ut vidēbātur,`

30. **1:18** (punct) ablative absolute in brackets → commas (2.4); 1738 prints commas inside the brackets, Nehemias,(exstructo fano et ara,)
    **Apply:** `2Macc.1.18` la: `Nehemīās (exstrūctō` → `Nehemīās, exstrūctō`
    **Apply:** `2Macc.1.18` la: `ārā)` → `ārā,`

31. **2:18** (punct) short quemadmodum clause in brackets → commas (2.4); 1738 sacra, (quemadmodum … promiscrat,)
    **Apply:** `2Macc.2.18` la: `sacra (quemadmodum` → `sacra, quemadmodum`
    **Apply:** `2Macc.2.18` la: `prōmīserat)` → `prōmīserat,`

32. **3:14** (para) para inside the verse at Tum vērō: the city's distress (3:14b–21), the NRSVue's break
    **Apply:** `2Macc.3.14` la: `īnspiciendās.` → `īnspiciendās. \p`

33. **3:35** (para) Heliodorus's return to the king, a new scene (NRSVue heading)
    **Apply:** `2Macc.3.35` la: `\v 35` → `\p \v 35`

34. **4:35** (para) para inside the verse: the reaction and Andronicus punished (NRSVue break)
    **Apply:** `2Macc.4.35` la: `interēmit.` → `interēmit. \p`

35. **4:36** (punct) ablative absolute in brackets → commas (2.4)
    **Apply:** `2Macc.4.36` la: `Jūdæī (Græcīs` → `Jūdæī, Græcīs`
    **Apply:** `2Macc.4.36` la: `accūsantibus),` → `accūsantibus,`

36. **9:9** (punct) 2.3 no semicolon inside the one *adeō ut* clause: *scaterent; vīventisque* → *scaterent, vīventisque* (edge)
    **Apply:** `2Macc.9.9` la: `scaterent;` → `scaterent,`

37. **10:10** (para) 2.7 new section (Eupator's reign) after 10:9's closing summary; NRSVue breaks here (edge: leaves 10:9 a one-sentence paragraph)
    **Apply:** `2Macc.10.10` la: `\v 10` → `\p \v 10`

38. **11:3** (punct) paren: a four-word comparison, not one of Castellio's long parentheses: brackets → commas (edge)
    **Apply:** `2Macc.11.3` la: `quæstuī (sīcuti` → `quæstuī, sīcuti`
    **Apply:** `2Macc.11.3` la: `dēlūbra)` → `dēlūbra,`

39. **11:12** (para) 2.7 NRSVue breaks at 11:13 (Lysias makes peace), inside Castellio's sentence; the break moved to its start, *Ipse Lȳsiās* (edge)
    **Apply:** `2Macc.11.12` la: `ēvāsērunt.` → `ēvāsērunt. \p`

40. **12:31** (punct) 2.4 the ablative absolute and *eōsque hortātī* (joined by -que) marked off together after *illī*; no comma before -que (edge)
    **Apply:** `2Macc.12.31` la: `illī` → `illī,`
    **Apply:** `2Macc.12.31` la: `Scythopolītīs,` → `Scythopolītīs`

41. **12:36** (para) 2.7 NRSVue breaks here: Judas's prayer and the rout after the Dositheus episode (edge)
    **Apply:** `2Macc.12.36` la: `\v 36` → `\p \v 36`

42. **12:38** (para) 2.7 new place and time (Adullam, the sabbath); NRSVue breaks here (edge; 12:39 keeps its break)
    **Apply:** `2Macc.12.38` la: `\v 38` → `\p \v 38`

43. **12:44** (form) S: *revīctūrōs* from revīvō (vīvō, vīxī, vīctum: Gaffiot *vīctūrus*), not vincō's *vict-*; the tool's W lists *revictūrōs* short, so edge
    **Apply:** `2Macc.12.44` la: `revictūrōs` → `revīctūrōs`
