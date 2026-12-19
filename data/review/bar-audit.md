# Bar: the final audit's changes

Built by `python -m pipeline audit Bar --proposals` from the readers' verses (`data/review/audit/Bar/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Spelling, macrons and word forms

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **2:26** (form) S: genitive domus → domūs (Greek διὰ πονηρίαν οἴκου Ἰσραήλ)
    **Apply:** `Bar.2.26` la: `domus` → `domūs`

## Edge cases, for Nathan

**Decision:** accept all (Claude, under Nathan's order of 2026-12-16: "Work through the whole night, pacing yourself. Accept any recommendations you propose, and proceed to the next books."; on the recommendation below). Applied 2026-12-19.

Recommendation: accept all ten. Paragraphs at 1:3, 1:5, 2:6, 2:16, 3:15 and 3:27 where the Latin turns and the NRSVue breaks; 3:10–11 one question; 3:17's short relative in the Greek set off by commas (2:28's brackets kept). 1:14: the confession (1:15–3:8) is what the letter tells them to say, so the letter's speech stays open at 1:14 and 1:15 reopens “, closing once at 3:8, as a quotation running across paragraphs.

Words checked and kept: the 1:4 trace flag is 1738's misprint *audientibns*, corrected in phase 2; the notes at 1:1, 3:3 and 3:36 are accurate. One slip fixed: 2:26 *domūs*.

2. **1:3** (para) 2.7 the scene turns from the book's heading to its reading; the NRSVue breaks here (its v. 3); sentence starts at Cujus
    **Apply:** `Bar.1.3` la: `cremārunt.` → `cremārunt. \p`

3. **1:5** (para) 2.7 the people's response, a new action; the NRSVue breaks at v. 5
    **Apply:** `Bar.1.5` la: `\v 5` → `\p \v 5`

4. **1:14** (quote) 2.6 the confession (1:15–3:8) is what the letter tells them to say, part of the letter's speech: the paragraph is left open and 1:15 reopens “ (as the NRSVue: no close at v. 14); 3:8's ” then closes both
    **Apply:** `Bar.1.14` la: `dīcētis:”` → `dīcētis:`

5. **2:6** (para,quote) 2.7 the confession's refrain (= 1:15) begins a new section; the NRSVue breaks at v. 6; the speech reopens with “
    **Apply:** `Bar.2.6` la: `\v 6 Ā` → `\p \v 6 “Ā`

6. **2:16** (para,quote) 2.7 the prayer turns to petition (look, hear); the NRSVue breaks at v. 16; reopening “
    **Apply:** `Bar.2.16` la: `\v 16 Et` → `\p \v 16 “Et`

7. **3:10** (punct) after ?: the three ut clauses (3:10–11) all hang on Quæ causa est: one question, one ? at 3:11's end (as Neh 4:2); or keep the ?s and capitalize Ut … Ut?
    **Apply:** `Bar.3.10` la: `dēgās?` → `dēgās,`

8. **3:11** (punct) after ?: see 3:10, one question
    **Apply:** `Bar.3.11` la: `cōnsenēscās?` → `cōnsenēscās,`

9. **3:15** (para) 2.7 the poem turns from exhortation to the search for wisdom's place; the NRSVue breaks at v. 15
    **Apply:** `Bar.3.15` la: `\v 15` → `\p \v 15`

10. **3:17** (punct) paren: a short relative clause (Greek ἐν ᾧ πεποιθότες ἦσαν ἄνθρωποι, so not Castellio's ill-fitting mark) → commas; or keep the brackets?
    **Apply:** `Bar.3.17` la: `aurumque (cui` → `aurumque, cui`
    **Apply:** `Bar.3.17` la: `hominēs)` → `hominēs,`

11. **3:27** (para) 2.7 a new strophe of questions (who went up to heaven); the NRSVue breaks here (its v. 29)
    **Apply:** `Bar.3.27` la: `\v 27` → `\p \v 27`
