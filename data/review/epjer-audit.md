# EpJer: the final audit's changes

Built by `python -m pipeline audit EpJer --proposals` from the readers' verses (`data/review/audit/EpJer/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Spelling, macrons and word forms

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **1:47** (form) S: genitive domus → domūs (the door of a house; Greek θύρα ἐν οἰκίᾳ)
    **Apply:** `EpJer.1.47` la: `domus,` → `domūs,`

## Edge cases, for Nathan

**Decision:** accept all (Claude, under Nathan's order of 2026-12-16: "Work through the whole night, pacing yourself. Accept any recommendations you propose, and proceed to the next books."; on the recommendation below). Applied 2026-12-19.

Recommendation: accept all three. The refrain's question (1:28, 1:34, 1:45) runs through its *cum* clause, the Greek's ground for it, so its ? stands at the end.

Words checked and kept: the 1:1 head note's claim that the *L.* mark stands only at 1:33 holds in `text/orig/LJE.usfm` (the title line's *G. L.* aside); the 1:2 note is accurate. One slip fixed: 1:47 *domūs*.

2. **1:28** (punct) after ?: the cum clause (Greek ὅτι) belongs to the question; ? moved to its end (as Neh 2:2); or keep 1738's ? and capitalize Cum?
    **Apply:** `EpJer.1.28` la: `diī?` → `diī,`
    **Apply:** `EpJer.1.28` la: `cēnā.` → `cēnā?`

3. **1:34** (punct) after ?: the cum clause (Greek genitive absolute) belongs to the question; ? after possit, where the Greek's question ends; Nec begins a sentence (; → ? and capital)
    **Apply:** `EpJer.1.34` la: `dīcī?` → `dīcī,`
    **Apply:** `EpJer.1.34` la: `possit; nec` → `possit? Nec`

4. **1:45** (punct) after ?: the cum clause gives the question's ground; ? moved to the verse's end (same call as 1:28, 1:34)
    **Apply:** `EpJer.1.45` la: `vocārī?` → `vocārī,`
    **Apply:** `EpJer.1.45` la: `subveniunt.` → `subveniunt?`
