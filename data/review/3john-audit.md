# 3John: the final audit's changes

Built by `python -m pipeline audit 3John --proposals` from the readers' verses (`data/review/audit/3John/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **1:4** (punct) 2.5 no comma before comparative quam, none before the acc.+inf.
    **Apply:** `3John.1.4` la: `habeō,` → `habeō`
    **Apply:** `3John.1.4` la: `audiam,` → `audiam`

2. **1:6** (punct) 2.2 colon → ; before the connecting relative
    **Apply:** `3John.1.6` la: `sunt:` → `sunt;`

3. **1:7** (punct) 2.2 colon → , (two verbs, one subject, joined by -que)
    **Apply:** `3John.1.7` la: `sunt:` → `sunt,`

4. **1:9** (punct) 2.2 colon → ; (contrast)
    **Apply:** `3John.1.9` la: `ecclēsiæ:` → `ecclēsiæ;`

5. **1:10** (punct) 2.2 colon → , (the subjunctives run on in the quī clause; no ; before a dependent clause)
    **Apply:** `3John.1.10` la: `garriat:` → `garriat,`

6. **1:11** (punct) 2.2 colon → ; (contrast)
    **Apply:** `3John.1.11` la: `est:` → `est;`

7. **1:12** (punct) 2.2 colon → ;; 2.5 no commas around the acc.+inf.
    **Apply:** `3John.1.12` la: `est:` → `est;`
    **Apply:** `3John.1.12` la: `vōs,` → `vōs`
    **Apply:** `3John.1.12` la: `nostrum,` → `nostrum`

## Edge cases, for Nathan

**Decision:** 

8. **1:2** (para) the letter's body begins after the one-line salutation (vocative turn); NRSVue breaks at 2
    **Apply:** `3John.1.2` la: `\v 2` → `\p \v 2`
