# Sus: the final audit's changes

Built by `python -m pipeline audit Sus --proposals` from the readers' verses (`data/review/audit/Sus/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Slips (misprint, typo, OCR, misspelling)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **1:36** (slip) S: ablative absolute iīs … āmandātīs, ablative plural -īs (āmandātis is only the 2nd pl. present); macron slip from phase 2
    **Apply:** `Sus.1.36` la: `āmandātis,` → `āmandātīs,`

2. **1:46** (slip) S: ablative magnā vōce (42× so in the settled text; here and Bel 17 the only magna vōce)
    **Apply:** `Sus.1.46` la: `magna` → `magnā`

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

3. **1:10** (punct) 2.2/2.3 verse-final colon before the dependent quippe quōs pudēret (11) → comma
    **Apply:** `Sus.1.10` la: `indicābant:` → `indicābant,`

4. **1:16** (punct) 2.4 no comma before et joining two participles of one noun
    **Apply:** `Sus.1.16` la: `latentēs,` → `latentēs`

5. **1:18** (punct) 2.4 no comma after et before the ablative absolute
    **Apply:** `Sus.1.18` la: `et,` → `et`

6. **1:28** (punct) 2.4 no comma before et joining the two phrases of one apposition
    **Apply:** `Sus.1.28` la: `plēnī,` → `plēnī`

7. **1:47** (punct) 2.4 no comma after et before the nested indirect question
    **Apply:** `Sus.1.47` la: `et, quidnam` → `et quidnam`

8. **1:48** (punct) 2.4 no comma after ut before the ablative absolutes; ruling 4B neque … neque short phrases
    **Apply:** `Sus.1.48` la: `ut,` → `ut`
    **Apply:** `Sus.1.48` la: `habitā,` → `habitā`

9. **1:53** (punct) 2.4 no comma after cum before the nested ablative phrase
    **Apply:** `Sus.1.53` la: `cum,` → `cum`

10. **1:63** (punct) 2.4 no comma between the compound subject (A et B) and its verb
    **Apply:** `Sus.1.63` la: `autem,` → `autem`
    **Apply:** `Sus.1.63` la: `uxor,` → `uxor`

## Edge cases, for Nathan

**Decision:** accept all (Claude, under Nathan's order of 2026-12-16: "Work through the whole night, pacing yourself. Accept any recommendations you propose, and proceed to the next books."; on the recommendation below). Applied 2026-12-19.

Recommendation: accept both. Paragraphs at 1:5 (the two judges enter) and 1:52 (Daniel's examination begins), where the NRSVue breaks.

Words checked and kept: the notes at 1:1 and 1:45 are accurate; 1:32's *(erat enim vēlāta,)* kept. Slips fixed: 1:36 *āmandātīs* (ablative absolute), 1:46 *magnā vōce*.

11. **1:5** (para) 2.7 the story turns from Joakim's household to the two judges; NRSVue breaks here (edge)
    **Apply:** `Sus.1.5` la: `\v 5` → `\p \v 5`

12. **1:52** (para) 2.7 Daniel's examination begins (Deinde); NRSVue breaks here (edge)
    **Apply:** `Sus.1.52` la: `\v 52` → `\p \v 52`
