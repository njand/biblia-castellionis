# Jude: the final audit's changes

Built by `python -m pipeline audit Jude --proposals` from the readers' verses (`data/review/audit/Jude/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **1:1** (punct) no comma before et joining two participles
    **Apply:** `Jude.1.1` la: `Patre,` → `Patre`

2. **1:2** (punct) no commas in an et … et … list
    **Apply:** `Jude.1.2` la: `misericordiam,` → `misericordiam`
    **Apply:** `Jude.1.2` la: `pācem,` → `pācem`

3. **1:3** (punct) no comma before the infinitive; relative clause quæ … trādita marked off both sides
    **Apply:** `Jude.1.3` la: `habuī,` → `habuī`
    **Apply:** `Jude.1.3` la: `fidē` → `fidē,`

4. **1:5** (punct) verse-final colon → . (1:6 Angelōsque … cūrāvit can begin a sentence)
    **Apply:** `Jude.1.5` la: `perdidit:` → `perdidit.`

5. **1:7** (punct) no comma before -que joining subjects
    **Apply:** `Jude.1.7` la: `Gomorra,` → `Gomorra`

6. **1:8** (punct) no comma between subject and verb (somniantēs has no words of its own)
    **Apply:** `Jude.1.8` la: `somniantēs,` → `somniantēs`

7. **1:10** (punct) colon → ; (two contrasted main clauses)
    **Apply:** `Jude.1.10` la: `maledīcunt:` → `maledīcunt;`

8. **1:18** (punct) no comma before the acc.+inf.
    **Apply:** `Jude.1.18` la: `dīxērunt,` → `dīxērunt`

9. **1:22** (punct) verse-final colon → . (1:23 Aliōs … servāte begins a sentence)
    **Apply:** `Jude.1.22` la: `habentēs:` → `habentēs.`

10. **1:24** (punct) no comma before et joining two infinitives of potest
    **Apply:** `Jude.1.24` la: `servāre,` → `servāre`

11. **1:25** (punct) : Āmēn → . Āmēn (as Rom, Gal, Heb)
    **Apply:** `Jude.1.25` la: `sæcula:` → `sæcula.`

## Edge cases, for Nathan

**Decision:** accept 12, 13 (Nathan, 2026-12-11, rulings on the NT audit: 4B lists, 7C verse moves, 8 notes; data/review/nt-audit-lists.md, nt-audit-verse-moves.md, nt-audit-notes.md); the rest wait on his other answers

12. **1:14** (slip) edge: Ventūrus est … legiōnibus belongs to 1:14 (Greek and KJV: Ἰδοὺ ἦλθεν κύριος ἐν ἁγίαις μυριάσιν αὐτοῦ ends 1:14); moved from 1:15
    **Apply:** `Jude.1.14` la: `dīcēns:` → `dīcēns: “Ventūrus est Dominus cum suīs sānctīs legiōnibus,`

13. **1:15** (slip) edge: opening words moved to 1:14 (ποιῆσαι κρίσιν begins 1:15)
    **Apply:** `Jude.1.15` la: `“Ventūrus est Dominus cum suīs sānctīs legiōnibus, ut` → `ut`
