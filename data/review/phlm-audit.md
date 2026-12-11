# Phlm: the final audit's changes

Built by `python -m pipeline audit Phlm --proposals` from the readers' verses (`data/review/audit/Phlm/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **1:1** (punct) no comma before -que inside the apposition
    **Apply:** `Phlm.1.1` la: `amīcō,` → `amīcō`

2. **1:3** (punct) no comma before et joining the objects of ā (as Titus 1:4)
    **Apply:** `Phlm.1.3` la: `nostrō,` → `nostrō`

3. **1:9** (punct) verse-final colon → . (1:10 Tē, inquam, rogō begins a sentence)
    **Apply:** `Phlm.1.9` la: `vīnctus:` → `vīnctus.`

4. **1:12** (punct) verse-final colon → . (1:13 Quem ego … begins a sentence)
    **Apply:** `Phlm.1.12` la: `προσλαβοῦ.\f*:` → `προσλαβοῦ.\f*.`

5. **1:13** (punct) verse-final colon → . (1:14 Sed … begins a sentence)
    **Apply:** `Phlm.1.13` la: `vinculīs:` → `vinculīs.`

6. **1:19** (punct) colon → comma before the dependent ut-clause
    **Apply:** `Phlm.1.19` la: `dissolvam:` → `dissolvam,`

7. **1:20** (punct) vocative marked off
    **Apply:** `Phlm.1.20` la: `Age` → `Age,`

8. **1:21** (punct) colon → comma before the participle; no comma before the acc. and inf. or comparative quam
    **Apply:** `Phlm.1.21` la: `tibi: sciēns,` → `tibi, sciēns`
    **Apply:** `Phlm.1.21` la: `etiam,` → `etiam`
    **Apply:** `Phlm.1.21` la: `petō,` → `petō`

9. **1:23** (punct) verse-final colon → comma: 1:24 has no verb of its own
    **Apply:** `Phlm.1.23` la: `comes:` → `comes,`

10. **1:24** (punct) lowercase, continues 1:23
    **Apply:** `Phlm.1.24` la: `Et` → `et`

## Edge cases, for Nathan

**Decision:** 

11. **1:2** (punct) edge: no comma in an et … et list, though the items carry appositions
    **Apply:** `Phlm.1.2` la: `cārissimæ,` → `cārissimæ`
    **Apply:** `Phlm.1.2` la: `nostrō,` → `nostrō`

12. **1:15** (punct) edge: colon → comma, 1:16 continues the sentence (or keep the colon as explanation, lowercase nōn)
    **Apply:** `Phlm.1.15` la: `æternum:` → `æternum,`

13. **1:16** (punct) edge: lowercase, continues 1:15
    **Apply:** `Phlm.1.16` la: `Nōn` → `nōn`
