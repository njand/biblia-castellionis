# Wis: the final audit's changes

Built by `python -m pipeline audit Wis --proposals` from the readers' verses (`data/review/audit/Wis/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Spelling, macrons and word forms

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **14:24** (form) macron: cōnūbium/connūbium ū (Gaffiot cōnūbĭum; the lookup connūbium); the text has connūbia at 14:22 and Josh
    **Apply:** `Wis.14.24` la: `connubiōrum` → `connūbiōrum`

2. **19:2** (form) slip: 1738 eodem (leaf 771, col 1, line 61) dropped the s; 1554 prints eoſdem (canvas 395), the correlative of quōs
    **Apply:** `Wis.19.2` la: `eōdem` → `eōsdem`

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

3. **1:16** (punct) 2.4 participle phrase with its object closed by a comma (none after et)
    **Apply:** `Wis.1.16` la: `arbitrantēs` → `arbitrantēs,`

4. **7:15** (punct) 4B short et … et phrases: no comma
    **Apply:** `Wis.7.15` la: `auctor,` → `auctor`

5. **8:11** (punct) 4B short et … et phrases: no comma
    **Apply:** `Wis.8.11` la: `vulgus,` → `vulgus`

6. **10:17** (punct) 4B short et … et phrases: no comma
    **Apply:** `Wis.10.17` la: `interdiū,` → `interdiū`

7. **10:20** (punct) 2.4 participle phrase with its object marked off on both sides
    **Apply:** `Wis.10.20` la: `jūstī` → `jūstī,`

8. **18:3** (punct) 4B short et … et phrases: no comma
    **Apply:** `Wis.18.3` la: `dux,` → `dux`

9. **18:21** (punct) 2.4 the apposition precēs et suffīmentī piāculum closed by a comma
    **Apply:** `Wis.18.21` la: `piāculum` → `piāculum,`

## Edge cases, for Nathan

**Decision:** accept all (Claude, under Nathan's order of 2026-12-16: "Work through the whole night, pacing yourself. Accept any recommendations you propose, and proceed to the next books."; on the recommendation below). Applied 2026-12-18.

Recommendation: accept all 15: new stanzas where the Latin turns and the NRSVue breaks (2:12, with “ reopened; 15:14, 16:5, 16:20, 16:24) and the break at 10:10 moved to 10:9; 7:17–20 the list read in pairs, commas before *et* out; 11:7 and 15:19 short bracketed asides with commas (not the long parentheses decision 93 keeps; `text/orig/` keeps the brackets); 12:25 a comma; 17:4 the commas round *quæ … latebra* out.

Words checked: 19:2 *eōsdem* for 1738's *eodem* (leaf 771, column 1, line 61), a dropped *s*: 1554 prints *eoſdem* (canvas 395, image seen), the correlative of *quōs*; Claude's row, high. 14:24 *connūbiōrum*, the ū as Gaffiot's *cōnūbium*. Both notes checked by the reader: 1:1's eleven places from 1:15 to 17:6 agree with `text/orig/WIS.usfm`; 17:6 agrees with the Vulgate and the Greek.

10. **2:12** (para,quote) 2.7 new stanza where the ungodly turn from revelry to plotting against the just (NRSVue breaks at its 2:12); the speech reopens with “ as at 2:6
    **Apply:** `Wis.2.12` la: `\q1 \v 12 Īnsidiēmur` → `\b \q1 \v 12 “Īnsidiēmur`

11. **7:17** (punct) 2.4 no comma before et joining two objects of sciam; the list 7:17–20 then reads in its Greek pairs, commas between the pairs
    **Apply:** `Wis.7.17` la: `statum,` → `statum`

12. **7:18** (punct) as 7:17: pairs joined by et without a comma
    **Apply:** `Wis.7.18` la: `vicissitūdinēs,` → `vicissitūdinēs`

13. **7:19** (punct) as 7:17
    **Apply:** `Wis.7.19` la: `orbēs,` → `orbēs`

14. **7:20** (punct) as 7:17: one pair per line, the comma at the line end only
    **Apply:** `Wis.7.20` la: `animantium,` → `animantium`
    **Apply:** `Wis.7.20` la: `impetūs,` → `impetūs`
    **Apply:** `Wis.7.20` la: `differentiās,` → `differentiās`

15. **10:9** (para) 2.7 stanza at At sapientia, the summary line that opens the Jacob stanza (NRSVue breaks at 10:9, not 10:10); paired with 10:10
    **Apply:** `Wis.10.9` la: `\q1 \v 9` → `\b \q1 \v 9`

16. **10:10** (para) 2.7 the stanza break moves up to 10:9 (paired)
    **Apply:** `Wis.10.10` la: `\b \q1 \v 10` → `\q1 \v 10`

17. **11:7** (punct) brackets → commas: a short concessive clause, in the Greek (καίπερ … παιδευόμενοι), plainly not one of Castellio's marks of passages that fit ill
    **Apply:** `Wis.11.7` la: `adficerentur (quamquam` → `adficerentur, quamquam`
    **Apply:** `Wis.11.7` la: `castīgābantur),` → `castīgābantur,`

18. **12:25** (punct) 2.4 no comma between the dative ceu puerīs … carentibus and its verb phrase
    **Apply:** `Wis.12.25` la: `carentibus,` → `carentibus`

19. **15:14** (para) 2.7 new stanza: the turn from the potter to the enemies of the people (NRSVue breaks at 15:14)
    **Apply:** `Wis.15.14` la: `\q1 \v 14` → `\b \q1 \v 14`

20. **15:19** (punct) brackets → commas: a short relative clause (the Greek καθ᾽ ὅσον ἐν ὄψει ζῴων), not a mark of an ill-fitting passage
    **Apply:** `Wis.15.19` la: `prædita (quālem` → `prædita, quālem`
    **Apply:** `Wis.15.19` la: `capit),` → `capit,`

21. **16:5** (para) 2.7 new stanza: the serpents in the desert (NRSVue breaks at 16:5)
    **Apply:** `Wis.16.5` la: `\q1 \v 5` → `\b \q1 \v 5`

22. **16:20** (para) 2.7 new stanza: the manna (NRSVue breaks at 16:20)
    **Apply:** `Wis.16.20` la: `\q1 \v 20` → `\b \q1 \v 20`

23. **16:24** (para) 2.7 new stanza: creation serving its maker (NRSVue breaks at 16:24)
    **Apply:** `Wis.16.24` la: `\q1 \v 24` → `\b \q1 \v 24`

24. **17:4** (punct) 2.4 the relative clause with its antecedent drawn in (quæ … latebra) is the subject: no comma after enim nor between subject and verb
    **Apply:** `Wis.17.4` la: `enim,` → `enim`
    **Apply:** `Wis.17.4` la: `latebra,` → `latebra`
