# Romans in the printed text: misreadings found by the final audit

*2026-12-10.* The final audit's reader of Romans 7–9 (`data/review/audit/Rom/r3`) found *ita ut adultera nōn fit* at
7:3, where *ut* needs the subjunctive. Checked on the 1573 page image (MDZ bsb10141277, canvas 860, box
380,2770–1080,2880): the page prints *vt adultera non ſit, ſi fiat*. Its *ſit* has the same long s as the *ſi* after
it, with no crossbar, where *fiat* beside it has one. The OCR read the long s as f, and `text/orig/ROM.usfm` and the
edited text both carry *fit*. Once accepted, apply the printed-text item with
`python -m pipeline review apply data/review/rom-orig-fixes.md --items 1 --to text/orig/ROM.usfm --write`; the
edited text's item is accepted under the standing order (a misreading, checked on the page).

**Decision:** accept (Nathan, 2026-12-11, ruling 10 on the NT audit: "Apply the recommendations")

1. **Romans 7:3** (printed text) *fit* → *sit*: 1573 prints *ſit* (s for ſ, decision 58).
    **Apply:** `Rom.7.3` la: `non fit,` → `non sit,`

**Decision:** accept (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

2. **Romans 7:3** (edited text) *nōn fit* → *nōn sit*, as 1573 prints it.
    **Apply:** `Rom.7.3` la: `nōn fit,` → `nōn sit,`
