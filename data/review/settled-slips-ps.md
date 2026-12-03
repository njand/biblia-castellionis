# Quantities in settled books corrected (found in the Psalms' phase 2)

*2026-12-03.* Found by the Psalms' proofreaders (`ps1-151-phase2/p2.md`, `p4.md`) and by Claude, checking Nathan's
question on *narrō* and *segmentum*: Gaffiot marks neither the *a* of *narrō* nor the *e* of *segmentum*, and the
settled books write *narr-* short 46 times; these words slipped through long (or, for *fēcundus*, short). Each is
Gaffiot's quantity (`python -m pipeline latin macron`: G *narrō*, *dictērium*, *fēcundō*; *lectus*, the bed, short,
against *lēctus* "chosen"). The front matter's *nārrat* (`text/FRT.usfm`, *Vulgāta quidem eandem historiam nārrat*) is
corrected by hand with these, since the Apply lines take verse ids.

**Decision:** accept (Nathan, 2026-12-03, `ps1-151-edition.md` point 11: "Fix them now"; the *narr-* words with his
question "Let's make sure to maintain consistency across the whole Bible")

1. **Job 30:9** *dīctēriō* → *dictēriō* (p2; elsewhere *dictēriīs*, Deut 28:37).
    **Apply:** `Job.30.9` la: `nunc iīs dīctēriō,` → `nunc iīs dictēriō,`
2. **Genesis 17:16, 17:20** *fecundābō* → *fēcundābō* (p4; Gaffiot *fēcundō*, *fēcundus*).
    **Apply:** `Gen.17.16` la: `quam ego fecundābō,` → `quam ego fēcundābō,`
    **Apply:** `Gen.17.20` la: `eumque fecundābō` → `eumque fēcundābō`
3. **Exodus 21:18** *in lēctum dēcubuerit* → *lectum* (p4; the bed, *lectus*, short).
    **Apply:** `Exod.21.18` la: `sed in lēctum` → `sed in lectum`
4. ***nārr-* → *narr-***: 1 Chr 11:12 (a note), 1 Sam 11:5, Esther 5:1 (a note), Job 12:8, 15:17.
    **Apply:** `1Chr.11.12` la: `hordeī fundō nārrantur,` → `hordeī fundō narrantur,`
    **Apply:** `1Sam.11.5` la: `Jābēnsium nārrāta` → `Jābēnsium narrāta`
    **Apply:** `Esth.5.1` la: `Quæ 5:1–4 nārrantur` → `Quæ 5:1–4 narrantur`
    **Apply:** `Job.12.8` la: `piscēs ēnārrent` → `piscēs ēnarrent`
    **Apply:** `Job.15.17` la: `perspexerim, ēnārrābō,` → `perspexerim, ēnarrābō,`

Not in `text/`: stale *nārr-* rows remain in the settled books' old forms files (`data/decisions/Gen.forms.tsv`,
`Exod.forms.tsv`, `Acts.forms.tsv`), which the settled text no longer follows; left as the record of those passes.
