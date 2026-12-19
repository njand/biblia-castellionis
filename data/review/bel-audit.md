# Bel: the final audit's changes

Built by `python -m pipeline audit Bel --proposals` from the readers' verses (`data/review/audit/Bel/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: `docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.

## Slips (misprint, typo, OCR, misspelling)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **1:17** (slip) S: ablative magnā vōce (as Sus 46)
    **Apply:** `Bel.1.17` la: `magna` → `magnā`

## Punctuation and capitals (`docs/style-rules.md`)

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

2. **1:2** (punct) 2.4 series A, B et C: no comma before et
    **Apply:** `Bel.1.2` la: `quadrāgintā,` → `quadrāgintā`

3. **1:7** (punct) 2.4 no comma between subject and object
    **Apply:** `Bel.1.7` la: `rēx,` → `rēx`

4. **1:10** (punct) 2.4 no comma before et joining two short ablative absolutes
    **Apply:** `Bel.1.10` la: `appositīs,` → `appositīs`

5. **1:11** (punct) 2.4 no comma between verb and object (invēneris omnia … comēsa)
    **Apply:** `Bel.1.11` la: `invēneris,` → `invēneris`

6. **1:13** (punct) 2.4 no comma after cum / et before an ablative absolute (twice)
    **Apply:** `Bel.1.13` la: `cum,` → `cum`
    **Apply:** `Bel.1.13` la: `et, eā` → `et eā`

7. **1:19** (punct) ruling 4B: et … et list of single words, no commas
    **Apply:** `Bel.1.19` la: `virōrum,` → `virōrum`
    **Apply:** `Bel.1.19` la: `mulierum,` → `mulierum`

8. **1:27** (punct) 2.4 no comma after ut before the participle phrase
    **Apply:** `Bel.1.27` la: `ut,` → `ut`

9. **1:34** (punct) 2.4 no comma before et joining two participle phrases of one object
    **Apply:** `Bel.1.34` la: `prehēnsum,` → `prehēnsum`

## Edge cases, for Nathan

**Decision:** accept all (Claude, under Nathan's order of 2026-12-16: "Work through the whole night, pacing yourself. Accept any recommendations you propose, and proceed to the next books."; on the recommendation below). Applied 2026-12-19.

Recommendation: accept all three. 1:4 and 1:39: the bracketed *(inquit,)* set as *inquit* is elsewhere inside speech; 1:15 marks off the *cum* clause.

Words checked and kept, for Nathan's later reading: 1:6 *(nē tū errēs, ō rēx,)* kept in brackets; 1:5 *vīvēns Deus* keeps its capital; the connecting relatives after a semicolon at 1:29 and 1:31–32 kept. The 1:1 note is accurate. Slip fixed: 1:17 *magnā vōce*.

10. **1:4** (punct,quote) bracketed (inquit,) → the house pattern for inquit inside speech (2 Macc, 1 Esd 4:42 audit, 1 Kgs): printer's parenthesis, not Castellio's ( ) mark (edge)
    **Apply:** `Bel.1.4` la: `veneror, (inquit,) simulācra` → `veneror,” inquit, “simulācra`

11. **1:15** (punct) 2.4 cum clause marked off both sides (edge: māne may be read with the cum clause; then Māne rēx cum … as now)
    **Apply:** `Bel.1.15` la: `rēx cum` → `rēx, cum`

12. **1:39** (punct,quote) bracketed (inquit,) → the house pattern for inquit inside speech (as Bel 4) (edge)
    **Apply:** `Bel.1.39` la: `es, (inquit,) Domine` → `es,” inquit, “Domine`
