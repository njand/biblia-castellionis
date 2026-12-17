# Zeph: the final audit's changes

Built by `python -m pipeline audit Zeph --proposals` from the readers' verses (`data/review/audit/Zeph/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Spelling, macrons and word forms

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **2:6** (form,punct) S: cōnsēpta → cōnsæpta (decision 18, the brief); 2.4 no comma before -que joining the predicates
    **Apply:** `Zeph.2.6` la: `mānsiōnēs,` → `mānsiōnēs`
    **Apply:** `Zeph.2.6` la: `cōnsēpta,` → `cōnsæpta,`

2. **3:11** (form,punct) S: protervos → protervōs (accusative masculine plural, the macron tool; Gaffiot protervus); 2.2 colon → ; before enim; verse-final colon → ; (3:12 et … relinquam goes on with removēbō)
    **Apply:** `Zeph.3.11` la: `peccāveris:` → `peccāveris;`
    **Apply:** `Zeph.3.11` la: `protervos,` → `protervōs,`
    **Apply:** `Zeph.3.11` la: `monte:` → `monte;`

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

3. **1:2** (punct) 2.2 verse-final colon → ; (1:3 repeats the verb in parallel, nothing announced)
    **Apply:** `Zeph.1.2` la: `Jōva:` → `Jōva;`

4. **1:3** (punct) 2.2 colon between parallel clauses → ;
    **Apply:** `Zeph.1.3` la: `pecudēs:` → `pecudēs;`

5. **1:4** (punct) 2.4 no comma after Ac before the ablative absolute, none before inque inside it; verse-final colon → , (1:5 et quī … goes on with the objects of exstirpābō)
    **Apply:** `Zeph.1.4` la: `Ac,` → `Ac`
    **Apply:** `Zeph.1.4` la: `Jūdæam,` → `Jūdæam`
    **Apply:** `Zeph.1.4` la: `Hierosolymītānōs,` → `Hierosolymītānōs`
    **Apply:** `Zeph.1.4` la: `nōmen:` → `nōmen,`

6. **1:5** (punct) verse-final colon → , (1:6 et quī … the last object)
    **Apply:** `Zeph.1.5` la: `jūrent:` → `jūrent,`

7. **1:8** (punct) 2.4 no comma before et joining the phrases of animadvertam
    **Apply:** `Zeph.1.8` la: `fīliōs,` → `fīliōs`

8. **1:9** (punct) 2.2 verse-final colon → . (1:10 can begin a sentence)
    **Apply:** `Zeph.1.9` la: `replent:` → `replent.`

9. **1:10** (punct) 2.5 capital after 1:9's full stop; 2.4 no commas before et/-que joining the subjects of erit
    **Apply:** `Zeph.1.10` la: `eritque` → `Eritque`
    **Apply:** `Zeph.1.10` la: `piscium,` → `piscium`
    **Apply:** `Zeph.1.10` la: `parte,` → `parte`

10. **1:11** (punct) 2.4 vocative marked off; colon → ; before quippe; no comma before -que joining the two ablatives absolute
    **Apply:** `Zeph.1.11` la: `Ejulāte` → `Ejulāte,`
    **Apply:** `Zeph.1.11` la: `habitātōrēs:` → `habitātōrēs;`
    **Apply:** `Zeph.1.11` la: `genere,` → `genere`

11. **1:13** (punct) 2.4 no comma before et (domūs shares cēdent); 2.2 colons → ;
    **Apply:** `Zeph.1.13` la: `rapīnam,` → `rapīnam`
    **Apply:** `Zeph.1.13` la: `vāstitātem:` → `vāstitātem;`
    **Apply:** `Zeph.1.13` la: `habitābunt:` → `habitābunt;`

12. **1:15** (punct) 2.4 no comma before -que joining two genitives (as the other pairs)
    **Apply:** `Zeph.1.15` la: `angustiæ,` → `angustiæ`

13. **1:16** (punct) 2.4 no comma before -que joining the phrases; 2.2 verse-final colon → . (1:17 can begin a sentence)
    **Apply:** `Zeph.1.16` la: `urbēs,` → `urbēs`
    **Apply:** `Zeph.1.16` la: `altās:` → `altās.`

14. **1:17** (punct) 2.5 capital after 1:16's full stop; 2.2 colon → ;; 2.4 no commas between the subjects and fundētur (ut pulvis has no verb)
    **Apply:** `Zeph.1.17` la: `adeōque` → `Adeōque`
    **Apply:** `Zeph.1.17` la: `peccārunt:` → `peccārunt;`
    **Apply:** `Zeph.1.17` la: `sanguis,` → `sanguis`
    **Apply:** `Zeph.1.17` la: `pulvis,` → `pulvis`
    **Apply:** `Zeph.1.17` la: `stercora,` → `stercora`

15. **1:18** (punct) 2.2 colons → ;
    **Apply:** `Zeph.1.18` la: `Jōvā:` → `Jōvā;`
    **Apply:** `Zeph.1.18` la: `rēgiō:` → `rēgiō;`

16. **2:3** (punct) 2.4 vocative marked off; 2.2 colon → ;; verse-final , → ; before 2:4's nam
    **Apply:** `Zeph.2.3` la: `Jōvæ` → `Jōvæ,`
    **Apply:** `Zeph.2.3` la: `exsequiminī:` → `exsequiminī;`
    **Apply:** `Zeph.2.3` la: `Jōvā,` → `Jōvā;`

17. **2:4** (punct) 2.4 no comma in the et … et pair sharing futūra est
    **Apply:** `Zeph.2.4` la: `dērelicta,` → `dērelicta`

18. **2:7** (punct) 2.3 colon before the dependent cum clause → ,
    **Apply:** `Zeph.2.7` la: `stabulantēs:` → `stabulantēs,`

19. **2:8** (punct) 2.4 no comma before -que joining the objects
    **Apply:** `Zeph.2.8` la: `ignōminiam,` → `ignōminiam`

20. **2:9** (punct) 2.4 no comma before et (the Ammonites share similēs erunt), none in the et … et list (4B), none before -que joining the genitives nor between the agent and its gerundives; verse-final colon → , (2:10 id quod … sums up the sentence)
    **Apply:** `Zeph.2.9` la: `Sodomæ,` → `Sodomæ`
    **Apply:** `Zeph.2.9` la: `urtīcēta,` → `urtīcēta`
    **Apply:** `Zeph.2.9` la: `salīnæ,` → `salīnæ`
    **Apply:** `Zeph.2.9` la: `populī,` → `populī`
    **Apply:** `Zeph.2.9` la: `superstitibus,` → `superstitibus`
    **Apply:** `Zeph.2.9` la: `obtinendī:` → `obtinendī,`

21. **2:11** (punct) 2.4 no comma between venerentur and its subject
    **Apply:** `Zeph.2.11` la: `locō,` → `locō`

22. **2:12** (punct) 2.4 Æthiopēs (apposition to vōs, addressed) marked off
    **Apply:** `Zeph.2.12` la: `quoque Æthiopēs` → `quoque, Æthiopēs,`

23. **3:2** (punct) 2.1 ! closing the heu-exclamation of 3:1 (as Hab 2:9)
    **Apply:** `Zeph.3.2` la: `accēdit.` → `accēdit!`

24. **3:3** (punct) 2.2 colon → ;; 2.3 verse-final , → ; between list members with commas of their own (3:4)
    **Apply:** `Zeph.3.3` la: `leōnēs:` → `leōnēs;`
    **Apply:** `Zeph.3.3` la: `exossantēs,` → `exossantēs;`

25. **3:4** (punct) 2.3 ; between the members (prophets; priests)
    **Apply:** `Zeph.3.4` la: `perfidī,` → `perfidī;`

26. **3:5** (punct) 2.2 colons → ;
    **Apply:** `Zeph.3.5` la: `facit:` → `facit;`
    **Apply:** `Zeph.3.5` la: `intermittit:` → `intermittit;`

27. **3:7** (punct) 2.4 participle phrase marked off; 2.2 colon → ; (contrast); verse-final colon → . (3:8 can begin a sentence)
    **Apply:** `Zeph.3.7` la: `ea certē` → `ea, certē`
    **Apply:** `Zeph.3.7` la: `mē admitteret` → `mē, admitteret`
    **Apply:** `Zeph.3.7` la: `animadvertente:` → `animadvertente;`
    **Apply:** `Zeph.3.7` la: `mātūrant:` → `mātūrant.`

28. **3:8** (punct) 2.5 capital after 3:7's full stop; 2.4 no comma before et ending the list of infinitives
    **Apply:** `Zeph.3.8` la: `quamobrem` → `Quamobrem`
    **Apply:** `Zeph.3.8` la: `congregāre,` → `congregāre`

29. **3:10** (punct) 2.3 ; between two main clauses without a conjunction
    **Apply:** `Zeph.3.10` la: `ōrent,` → `ōrent;`

30. **3:13** (punct) 2.2 colons → ;
    **Apply:** `Zeph.3.13` la: `loquentur:` → `loquentur;`
    **Apply:** `Zeph.3.13` la: `fraudulenta:` → `fraudulenta;`

31. **3:14** (punct) 2.4 vocative marked off; 2.2 colons → ;
    **Apply:** `Zeph.3.14` la: `Sīōn:` → `Sīōn;`
    **Apply:** `Zeph.3.14` la: `exclāmāte Isrāēlītæ:` → `exclāmāte, Isrāēlītæ;`

32. **3:15** (punct) 2.2 colon → ;
    **Apply:** `Zeph.3.15` la: `dēpulit:` → `dēpulit;`

33. **3:18** (punct) colon before a vocative (nothing announced) → , marking off the vocative
    **Apply:** `Zeph.3.18` la: `erunt:` → `erunt,`

## Edge cases, for Nathan

**Decision:** accept all (Claude, under Nathan's order of 2026-12-16: "Work through the whole night, pacing yourself. Accept any recommendations you propose, and proceed to the next books."; on the recommendation below). Applied 2026-12-17.

Recommendation: accept all 4: 2:5 ! after the *heu* exclamation, a new sentence at *Vōs* and a stanza break at the oracle on Philistia; 2:15 the after-? run as one question; 3:16–17 the words to Jerusalem quoted through 3:17, where the NRSVue closes them.

Words checked and kept: *cōnsæpta* (2:6, decision 18) and *protervōs* (3:11) corrected; the other words kept as settled.

34. **2:5** (punct,para) edge: ! closing the heu-exclamation, then a new sentence (the NRSVue so); \b at the new oracle on Philistia (the NRSVue breaks; the Latin turns with Heu); high: colon before the relative quam → ,
    **Apply:** `Zeph.2.5` la: `\q1 \v 5` → `\b \q1 \v 5`
    **Apply:** `Zeph.2.5` la: `gēns,` → `gēns!`
    **Apply:** `Zeph.2.5` la: `vōs` → `Vōs`
    **Apply:** `Zeph.2.5` la: `mercātōrēs:` → `mercātōrēs,`

35. **2:15** (punct) high: 2.4 no comma before the accusative and infinitive, none after ut before the nested quisquis clause; edge, after-? flags: stabulum ferārum (apposition to vāstitātem) and the ita ut clause belong to the one question, so one ? at its end
    **Apply:** `Zeph.2.15` la: `dīcēbat,` → `dīcēbat`
    **Apply:** `Zeph.2.15` la: `est?` → `est,`
    **Apply:** `Zeph.2.15` la: `ferārum?` → `ferārum,`
    **Apply:** `Zeph.2.15` la: `ut,` → `ut`
    **Apply:** `Zeph.2.15` la: `sībilet.` → `sībilet?`

36. **3:16** (quote) edge: the words said to Jerusalem go on in 3:17 (Jōva Deus tuus in tē versātur, of God in the third person); the NRSVue runs the quotation into 3:18; close it at 3:17's end (3:18 is God speaking, colligam)
    **Apply:** `Zeph.3.16` la: `remollēscant.”` → `remollēscant.`

37. **3:17** (quote) edge: the quotation from 3:16 closes here (see 3:16)
    **Apply:** `Zeph.3.17` la: `exsultāns.` → `exsultāns.”`
