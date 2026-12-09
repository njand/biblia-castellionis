# Haggai 1:3: *operā*, the ablative

*2026-12-09.* Found by Zechariah's verse reader r2 (`zech1-14-phase2/r2.md`): settled Haggai 1:3 reads *Ergō Jōva Haggæī vātis opera sīc verba facit.*, where *opera*
is the ablative of means, "through the prophet Haggai's agency" (KJV 'by Haggai the prophet'), so *operā*, as the settled books' *vātum operā* (three times). The
preview left it unmarked (*opera*, nominative or neuter plural, fits the form). To apply:
`python -m pipeline review apply data/review/hag-settled-opera.md --to text/HAG.usfm --write`, then `python -m pipeline gold Hag`.

**Decision:** accept (Claude, 2026-12-09, under Nathan's standing order of 2026-12-09).

1. **Hag 1:3** *opera* → *operā*.
    **Apply:** `Hag.1.3` la: `vātis opera sīc` → `vātis operā sīc`
