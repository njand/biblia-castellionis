# 1Thess: the final audit's changes

Built by `python -m pipeline audit 1Thess --proposals` from the readers' verses (`data/review/audit/1Thess/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **1:1** (punct) no comma in the et … et list or before et joining words that share a verb
    **Apply:** `1Thess.1.1` la: `Paulus,` → `Paulus`
    **Apply:** `1Thess.1.1` la: `Silvānus,` → `Silvānus`
    **Apply:** `1Thess.1.1` la: `est,` → `est`
    **Apply:** `1Thess.1.1` la: `nostrō,` → `nostrō`

2. **1:3** (punct) no comma before -que/et joining objects; verse-final colon → , (the participle scientēs goes on)
    **Apply:** `1Thess.1.3` la: `vestræ,` → `vestræ`
    **Apply:** `1Thess.1.3` la: `labōrem,` → `labōrem`
    **Apply:** `1Thess.1.3` la: `tolerantiam:` → `tolerantiam,`

3. **2:1** (punct) verse-final colon → . (2:2 begins a sentence)
    **Apply:** `1Thess.2.1` la: `fuisse:` → `fuisse.`

4. **2:2** (punct) no comma before the infinitive's phrase
    **Apply:** `1Thess.2.2` la: `sumus,` → `sumus`

5. **2:3** (punct) no comma before aut joining words; verse-final colon → . (2:4 begins a sentence)
    **Apply:** `1Thess.2.3` la: `errōris,` → `errōris`
    **Apply:** `1Thess.2.3` la: `obscēnitātis,` → `obscēnitātis`
    **Apply:** `1Thess.2.3` la: `fraudis:` → `fraudis.`

6. **2:6** (punct) verse-final colon → , (licet clause; main clause tamen in 2:7)
    **Apply:** `1Thess.2.6` la: `apostolī:` → `apostolī,`

7. **2:7** (punct) tamen continues the licet sentence: no capital
    **Apply:** `1Thess.2.7` la: `Tamen` → `tamen`

8. **2:15** (punct) no comma before -que joining objects; colon → ; (no speech or explanation)
    **Apply:** `1Thess.2.15` la: `Jēsum,` → `Jēsum`
    **Apply:** `1Thess.2.15` la: `exēgērunt:` → `exēgērunt;`

9. **2:16** (punct) colon → ; (consequence, not an explanation)
    **Apply:** `1Thess.2.16` la: `expleantur:` → `expleantur;`

10. **3:2** (punct) no comma before et/ac joining the appositions or the gerundives
    **Apply:** `1Thess.3.2` la: `nostrum,` → `nostrum`
    **Apply:** `1Thess.3.2` la: `ministrum,` → `ministrum`
    **Apply:** `1Thess.3.2` la: `cōnfirmandōs,` → `cōnfirmandōs`

11. **3:3** (punct) colon → . (new sentence, as the Greek); no comma before the accusative and infinitive
    **Apply:** `1Thess.3.3` la: `percellātur: scītis` → `percellātur. Scītis`
    **Apply:** `1Thess.3.3` la: `ipsī,` → `ipsī`

12. **3:4** (punct) no comma before the infinitive fore; colon → , before the quemadmodum clause; none in the et … et list
    **Apply:** `1Thess.3.4` la: `prædīcēbāmus,` → `prædīcēbāmus`
    **Apply:** `1Thess.3.4` la: `adflīgerēmur:` → `adflīgerēmur,`
    **Apply:** `1Thess.3.4` la: `accidit,` → `accidit`

13. **3:6** (punct) no comma before the accusative and infinitive joined by -que; verse-final colon → , (main clause in 3:7)
    **Apply:** `1Thess.3.6` la: `nūntiāsset,` → `nūntiāsset`
    **Apply:** `1Thess.3.6` la: `vōs:` → `vōs,`

14. **3:7** (punct) main clause of the cum sentence of 3:6: no capital
    **Apply:** `1Thess.3.7` la: `Proptereā` → `proptereā`

15. **3:10** (punct) no comma before the infinitive or before et joining the infinitives
    **Apply:** `1Thess.3.10` la: `ōrantēs,` → `ōrantēs`
    **Apply:** `1Thess.3.10` la: `cōram,` → `cōram`

16. **3:12** (punct) no comma in the et … et list; verse-final colon → , (ut clause of purpose follows)
    **Apply:** `1Thess.3.12` la: `vōs,` → `vōs`
    **Apply:** `1Thess.3.12` la: `sumus:` → `sumus,`

17. **4:1** (punct) no comma before -que joining infinitives
    **Apply:** `1Thess.4.1` la: `gerere,` → `gerere`

18. **4:9** (punct) verse-final colon → , (4:10 quippe cum is dependent)
    **Apply:** `1Thess.4.9` la: `didicerītis:` → `didicerītis,`

19. **4:10** (punct) dependent quippe cum clause: no capital
    **Apply:** `1Thess.4.10` la: `Quippe` → `quippe`

20. **4:11** (punct) no comma before et/-que joining the infinitives
    **Apply:** `1Thess.4.11` la: `quiēscere,` → `quiēscere`
    **Apply:** `1Thess.4.11` la: `agere,` → `agere`

21. **4:15** (punct) no comma before the infinitive fore; comma closing the relative clause quī … supererimus
    **Apply:** `1Thess.4.15` la: `dīcimus,` → `dīcimus`
    **Apply:** `1Thess.4.15` la: `supererimus` → `supererimus,`

22. **4:16** (punct) no comma before -que; verse-final colon → . (4:17 Deinde begins a sentence)
    **Apply:** `1Thess.4.16` la: `vōce,` → `vōce`
    **Apply:** `1Thess.4.16` la: `prīmum:` → `prīmum.`

23. **5:1** (punct) no comma before -que joining words
    **Apply:** `1Thess.5.1` la: `vērō,` → `vērō`

24. **5:2** (punct) no comma before the accusative and infinitive
    **Apply:** `1Thess.5.2` la: `sciātis,` → `sciātis`

25. **5:3** (punct) no comma before the accusative and infinitive (reported speech)
    **Apply:** `1Thess.5.3` la: `hominēs,` → `hominēs`

26. **5:4** (punct) verse-final colon → . (5:5 begins a sentence)
    **Apply:** `1Thess.5.4` la: `opprimat:` → `opprimat.`

27. **5:5** (punct) verse-final colon → . (5:6 begins a sentence)
    **Apply:** `1Thess.5.5` la: `tenebrārum:` → `tenebrārum.`

28. **5:7** (punct) colon → , (two coordinated clauses, no speech or explanation)
    **Apply:** `1Thess.5.7` la: `dormiunt:` → `dormiunt,`

29. **5:8** (punct) comma opening the cum clause; no comma before -que joining objects
    **Apply:** `1Thess.5.8` la: `nōs` → `nōs,`
    **Apply:** `1Thess.5.8` la: `lōrīcam,` → `lōrīcam`

30. **5:20** (punct) verse-final colon → ; (the commands run on)
    **Apply:** `1Thess.5.20` la: `contemnite:` → `contemnite;`

31. **5:21** (punct) continues the list of commands after ;: no capital
    **Apply:** `1Thess.5.21` la: `Omnia` → `omnia`

32. **5:23** (punct) no comma in the et … et list
    **Apply:** `1Thess.5.23` la: `spīritūs,` → `spīritūs`
    **Apply:** `1Thess.5.23` la: `animæ,` → `animæ`

## Edge cases, for Nathan

**Decision:** 

33. **1:4** (punct) participle continues the sentence of 1:2: capital off; colon → , before the quandoquidem clause
    **Apply:** `1Thess.1.4` la: `Scientēs,` → `scientēs,`
    **Apply:** `1Thess.1.4` la: `ēlēctōs:` → `ēlēctōs,`

34. **1:5** (punct) dependent quandoquidem clause, no capital; no comma before -que/et joining words
    **Apply:** `1Thess.1.5` la: `Quandoquidem` → `quandoquidem`
    **Apply:** `1Thess.1.5` la: `potentiā,` → `potentiā`
    **Apply:** `1Thess.1.5` la: `Spīritū,` → `Spīritū`

35. **2:5** (punct) colons → ; and , (testis Deus a parenthesis); verse-final colon → . (2:6 begins a sentence). Edge: comma before testis Deus
    **Apply:** `1Thess.2.5` la: `scītis:` → `scītis;`
    **Apply:** `1Thess.2.5` la: `fēcimus:` → `fēcimus,`
    **Apply:** `1Thess.2.5` la: `Deus:` → `Deus.`

36. **2:10** (punct) verse-final colon → . (2:11 Quemadmodum scītis can begin a sentence). Edge
    **Apply:** `1Thess.2.10` la: `gesserīmus:` → `gesserīmus.`

37. **2:19** (punct,note) no comma before aut joining words; capital after ? (nōnne opens a new question); Chrīstō is the TR's alone (Χριστοῦ), bracketed. Edge: the bracket of one word
    **Apply:** `1Thess.2.19` la: `est,` → `est`
    **Apply:** `1Thess.2.19` la: `lætitia,` → `lætitia`
    **Apply:** `1Thess.2.19` la: `nōnne` → `Nōnne`
    **Apply:** `1Thess.2.19` la: `Chrīstō,` → `[Chrīstō],`

38. **3:11** (punct,note) no commas round et joining the subjects; verse-final colon → . (3:12 begins a sentence); Chrīstus the TR's alone, bracketed. Edge: the bracket of one word
    **Apply:** `1Thess.3.11` la: `noster,` → `noster`
    **Apply:** `1Thess.3.11` la: `Chrīstus,` → `[Chrīstus]`
    **Apply:** `1Thess.3.11` la: `secundet:` → `secundet.`

39. **3:13** (punct,note) dependent ut clause: no capital; Chrīstī the TR's alone, bracketed. Edge: the bracket of one word
    **Apply:** `1Thess.3.13` la: `Ut` → `ut`
    **Apply:** `1Thess.3.13` la: `Chrīstī` → `[Chrīstī]`

40. **4:5** (punct) verse-final colon → . (4:6 Nē quis … an independent prohibition). Edge: or ; if nē depends on 4:3's ut
    **Apply:** `1Thess.4.5` la: `possidēre:` → `possidēre.`

41. **5:9** (punct) dependent sīquidem clause after 5:8's colon (explanation): no capital. Edge: or 5:8 colon → ,
    **Apply:** `1Thess.5.9` la: `Sīquidem` → `sīquidem`

42. **5:25** (para) the closing requests begin (NRSVue breaks here). Edge
    **Apply:** `1Thess.5.25` la: `\v 25` → `\p \v 25`

43. **5:27** (note) sānctīs the TR's alone (ἁγίοις), bracketed like 5:28's Āmēn. Edge: the bracket of one word
    **Apply:** `1Thess.5.27` la: `sānctīs` → `[sānctīs]`
