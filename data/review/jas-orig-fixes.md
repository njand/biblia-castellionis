# James in the printed text: a misreading found by the final audit

*2026-12-10.* The final audit's reader of James (`data/review/audit/Jas/r1`) doubted *et falsam et dulcem aquam* at
3:12, where the Greek has ἁλυκόν, "salt water". Checked on the 1573 page image (MDZ bsb10141277, canvas 918, box
1820,1480–2320,1560): the page prints *& ſalſam & dulcem aquam*, both s long and without the f's crossbar. The OCR
read *falfam*, and `text/orig/JAS.usfm` and the edited text both carry *falsam*. Once accepted, apply the
printed-text item with
`python -m pipeline review apply data/review/jas-orig-fixes.md --items 1 --to text/orig/JAS.usfm --write`; the
edited text's item is accepted under the standing order (a misreading, checked on the page).

**Decision:** accept (Nathan, 2026-12-11, ruling 10 on the NT audit: "Apply the recommendations")

1. **James 3:12** (printed text) *falsam* → *salsam*: 1573 prints *ſalſam* (s for ſ, decision 58).
    **Apply:** `Jas.3.12` la: `et falsam et` → `et salsam et`

**Decision:** accept (Nathan's standing order for the final audit, 2026-12-09: "Fix anything that you have high confidence in. Present only edge cases to me."; docs/audit-plan.md §0)

2. **James 3:12** (edited text) *falsam* → *salsam*, as 1573 prints it.
    **Apply:** `Jas.3.12` la: `et falsam et` → `et salsam et`
