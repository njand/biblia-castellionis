# 2John: the final audit's changes

Built by `python -m pipeline audit 2John --proposals` from the readers' verses (`data/review/audit/2John/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **1:3** (punct) 2.5 no comma before et joining the two ā phrases
    **Apply:** `2John.1.3` la: `Patre,` → `Patre`

2. **1:12** (punct) 2.2 colon → ; before enim; 2.5 no comma before the acc.+inf.
    **Apply:** `2John.1.12` la: `ātrāmentō:` → `ātrāmentō;`
    **Apply:** `2John.1.12` la: `enim,` → `enim`

## Edge cases, for Nathan

**Decision:** 

3. **1:1** (punct) 2.5 no comma before -que joining the datives (high); colon → , (the relative runs on, high); verse-final . → , since 2 Propter … cannot begin a sentence (edge)
    **Apply:** `2John.1.1` la: `dominæ,` → `dominæ`
    **Apply:** `2John.1.1` la: `amō:` → `amō,`
    **Apply:** `2John.1.1` la: `nōvērunt.` → `nōvērunt,`

4. **1:2** (punct) 2.5 no comma in an et … et pair (high); lowercase propter, continuing 1:1's sentence (edge)
    **Apply:** `2John.1.2` la: `Propter` → `propter`
    **Apply:** `2John.1.2` la: `manet,` → `manet`

5. **1:6** (punct) 2.2 verse-final colon → . (1:7 begins Quoniam with a capital and a paragraph; edge: its quoniam clause has no main clause of its own)
    **Apply:** `2John.1.6` la: `vīvātis:` → `vīvātis.`
