# Obad: the final audit's changes

Built by `python -m pipeline audit Obad --proposals` from the readers' verses (`data/review/audit/Obad/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **1:2** (punct) 2.2 verse-final colon → , (the cum clause runs into 1:3's main clause tū … turgēs)
    **Apply:** `Obad.1.2` la: `contemptissimus:` → `contemptissimus,`

2. **1:5** (punct) 2.1 ! after exclamatory ō quam (not a question); brackets kept round the aside
    **Apply:** `Obad.1.5` la: `es?)` → `es!)`

3. **1:6** (punct) 2.1 exclamatory quam (H אֵיךְ, how!) → !
    **Apply:** `Obad.1.6` la: `Ēsāīnī?` → `Ēsāīnī!`
    **Apply:** `Obad.1.6` la: `intima?` → `intima!`

4. **1:7** (punct) 2.2 colon → ;
    **Apply:** `Obad.1.7` la: `pācātī:` → `pācātī;`

5. **1:8** (punct) no comma before et joining objects of perdam; verse-final colon → ; (1:9 pavēbuntque)
    **Apply:** `Obad.1.8` la: `sapientēs,` → `sapientēs`
    **Apply:** `Obad.1.8` la: `prūdentiam:` → `prūdentiam;`

6. **1:11** (punct) 2.4 participle phrase marked off
    **Apply:** `Obad.1.11` la: `aliēnigenæ` → `aliēnigenæ,`

7. **1:13** (punct) 2.2 colons → ; (the prohibitions go on in 1:14)
    **Apply:** `Obad.1.13` la: `erit eōrum exitium: \q1 nē spectā` → `erit eōrum exitium; \q1 nē spectā`
    **Apply:** `Obad.1.13` la: `eōrum exitium: \q1 nēve` → `eōrum exitium; \q1 nēve`
    **Apply:** `Obad.1.13` la: `cōpiās, \q2 cum erit eōrum exitium:` → `cōpiās, \q2 cum erit eōrum exitium;`

8. **1:14** (punct) 2.2 colon → ;
    **Apply:** `Obad.1.14` la: `perdās:` → `perdās;`

9. **1:15** (punct) 2.2 colons → ;
    **Apply:** `Obad.1.15` la: `omnēs:` → `omnēs;`
    **Apply:** `Obad.1.15` la: `fīet:` → `fīet;`

10. **1:18** (punct) 2.2 colon → ;
    **Apply:** `Obad.1.18` la: `stipulā:` → `stipulā;`

11. **1:19** (punct) no comma before -que joining objects; verse-final colon → ; (1:20 istīus autem)
    **Apply:** `Obad.1.19` la: `montem,` → `montem`
    **Apply:** `Obad.1.19` la: `Galaadītidem:` → `Galaadītidem;`

## Edge cases, for Nathan

**Decision:** accept all (Claude, under Nathan's order of 2026-12-16: "Work through the whole night, pacing yourself. Accept any recommendations you propose, and proceed to the next books."; on the recommendation below). Applied 2026-12-17.

Recommendation: accept: 1:4 *posuerīs* → *posueris*, the perfect subjunctive like *ēvēxeris* in the same *etiamsī* clause.

Words checked and kept: 1:16 *pōtābuntur* (Castellio's passive); 1:6 *At* (documented in obad-draft-fixes.md).

12. **1:4** (form) edge: posuerīs → posueris, future perfect beside ēvēxeris in the same etiamsī clause (phase 2 listed the mismatch, obad1-1-ch01.md 41–42)
    **Apply:** `Obad.1.4` la: `posuerīs` → `posueris`
