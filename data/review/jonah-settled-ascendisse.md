# Jonah 1:2: *ascendisse*, a spelling rule missed

*2026-12-09.* Found by Habakkuk's proofreader p1 (`hab1-3-phase2/p1.md`): settled Jonah 1:2 keeps 1738's *adscendisse*, because no word rule covered this form,
though decision 37 assimilates every other *adscend-* form (the rules *adscendisset* → *ascendisset*, *adscendit* → *ascendit* and some forty more); the settled
books have no other *adscend-*. The rule *adscendisse* → *ascendisse* is added the same day. To apply:
`python -m pipeline review apply data/review/jonah-settled-ascendisse.md --to text/JON.usfm --write`, then `python -m pipeline gold Jonah`.

**Decision:** accept (Claude, 2026-12-09, under Nathan's standing order of 2026-12-09).

1. **Jonah 1:2** *adscendisse* → *ascendisse* (no long vowel: the perfect infinitive *ascendisse*, as the settled *ascendisset*).
    **Apply:** `Jonah.1.2` la: `cōnspectum adscendisse.` → `cōnspectum ascendisse.`
