# The New Testament's audit: fixes across books

Found by the final audit's readers (`data/review/audit/RUN.md`) and checked by Claude against the text, the settled forms and `text/orig/`. Apply: `python -m pipeline review apply` on this file.

## Slips and forms

**Decision:** accept all (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

1. **John 2:6** (slip) soft hyphen (U+00AD) inside *ternārumve* removed: an invisible leftover, not in the printed text
    **Apply:** `John.2.6` la: `ter­nārumve` → `ternārumve`

2. **Luke 4:5** (slip) soft hyphen (U+00AD) inside *mōmentō* removed: an invisible leftover, not in the printed text
    **Apply:** `Luke.4.5` la: `mōmen­tō` → `mōmentō`

3. **Luke 6:47** (slip) soft hyphen (U+00AD) inside *Quisquis* removed: an invisible leftover, not in the printed text
    **Apply:** `Luke.6.47` la: `Quis­quis` → `Quisquis`

4. **Luke 7:1** (slip) soft hyphen (U+00AD) inside *Capharnaum* removed: an invisible leftover, not in the printed text
    **Apply:** `Luke.7.1` la: `Caphar­naum.` → `Capharnaum.`

5. **Luke 7:19** (slip) soft hyphen (U+00AD) inside *quōsdam* removed: an invisible leftover, not in the printed text
    **Apply:** `Luke.7.19` la: `quōs­dam` → `quōsdam`

6. **Matt 9:31** (slip) soft hyphen (U+00AD) inside *dīvulgārunt* removed: an invisible leftover, not in the printed text
    **Apply:** `Matt.9.31` la: `dīvul­gārunt.` → `dīvulgārunt.`

7. **Matt 10:3** (slip) soft hyphen (U+00AD) inside *cognōminātus* removed: an invisible leftover, not in the printed text
    **Apply:** `Matt.10.3` la: `cognōmi­nātus]` → `cognōminātus]`

8. **Acts 1:5** (slip) *baptīz-* as settled (over 60 forms, `data/decisions/1Cor.forms.tsv` 1Cor.15.29); *baptīzāsse* in this verse
    **Apply:** `Acts.1.5` la: `baptizandōs` → `baptīzandōs`

9. **Acts 2:38** (slip) *baptīz-* as settled
    **Apply:** `Acts.2.38` la: `baptizāminī` → `baptīzāminī`

10. **John 10:40** (slip) *baptīz-* as settled
    **Apply:** `John.10.40` la: `baptizāverat` → `baptīzāverat`

11. **John 11:40** (slip) 1573 prints *Dixi ne ego*, the enclitic question particle set apart (Greek Οὐκ εἶπόν σοι, a question); *nē* 'truly' was a misreading of it
    **Apply:** `John.11.40` la: `Dīxī nē ego` → `Dīxīne ego`
