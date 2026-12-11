# 1 Corinthians in the printed text: misreadings found by the final audit

*2026-12-10.* The final audit's reader of 1 Corinthians 13–16 (`data/review/audit/1Cor/r5`) doubted *ita sit, ut* at
14:25 and *ut sit* at 14:33. Both were checked on the 1573 page image (MDZ bsb10141277, canvas 876). The page prints
*fit* at both, the f's crossbar plain: 14:25 *ita fit, vt pronus accidat* (box 1360,1950–1760,2010) and 14:33
*pacis : vt fit* (box 2030,2770–2530,2840), Greek ὡς at 14:33 ("as in all the churches"). `text/orig/1CO.usfm`
and the edited text both carry *sit*. Once accepted, apply the printed-text items with
`python -m pipeline review apply data/review/1cor-orig-fixes.md --items 1 2 --to text/orig/1CO.usfm --write`; the
edited text's items are accepted under the standing order (misreadings, checked on the page).

Checked and left alone: 16:4, where the reader thought *pretium* missing: the printed text has *operæprecium*, one
word, as 1573 prints it.

**Decision:** accept (Nathan, 2026-12-11, ruling 10 on the NT audit: "Apply the recommendations")

1. **1 Corinthians 14:25** (printed text) *sit* → *fit*.
    **Apply:** `1Cor.14.25` la: `ita sit, vt` → `ita fit, vt`

2. **1 Corinthians 14:33** (printed text) *sit* → *fit*.
    **Apply:** `1Cor.14.33` la: `vt sit in` → `vt fit in`

**Decision:** accept (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

3. **1 Corinthians 14:25** (edited text) *ita sit, ut* → *ita fit, ut*, as 1573 prints it.
    **Apply:** `1Cor.14.25` la: `ita sit, ut` → `ita fit, ut`

4. **1 Corinthians 14:33** (edited text) *ut sit* → *ut fit*, as 1573 prints it.
    **Apply:** `1Cor.14.33` la: `ut sit in` → `ut fit in`
