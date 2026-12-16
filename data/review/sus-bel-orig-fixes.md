# Susanna and Bel in the printed text: corrections after its approval (2026-12-14)

Found in phase 2 (proofreader p1, `sus-bel-phase2/p1.md`) after the printed text was approved with Daniel (2026-12-08), checked by
Claude on 1738's page. The read lines (`data/witnesses/read-1738/Dan1-14.tsv`, rows 1018/1/73 and 1020/1/69, and their
corrections rows) are corrected now; the drafts by `sus-bel-draft-fixes.md`. To apply once accepted:
`python -m pipeline review apply data/review/sus-bel-orig-fixes.md --items 1 --to text/orig/SUS.usfm --write` and `--items 2 --to text/orig/BEL.usfm`.

**Decision:** items 1–3 accepted; item 3 edited by hand by Claude in `text/orig/SUS.usfm`, the draft and the read lines (Nathan, 2026-12-14, "Yes, as recommended", on `data/review/sus1-bel1-edition.md`; decision 117).

1. **Susanna 20** *fumus* → *sumus* (long ſ read as f). Leaf 1018, column 2, lines 73–74 (crop seen by Claude): *et ſu-/mus tui
   cupidi*, the long s without the f's crossbar; *fumus tui cupidi* makes no sense. **Recommendation (Claude): accept.**
    **Apply:** `Sus.1.20` la: `et fumus tui` → `et sumus tui`
2. **Bel 12** *secerant* → *fecerant* (f read as long ſ). Leaf 1020, column 2, lines 69–70 (crop seen by Claude): *sub menſa fe-/cerant*,
   the f's crossbar plain. **Recommendation (Claude): accept.**
    **Apply:** `Bel.1.12` la: `mensa secerant` → `mensa fecerant`
3. **Susanna 3: where the verse begins** (no word changed). The read lines put 3 at *et ab iisdem*; 1738's margin numeral 3
   stands on the line *bonisque ortam parentibus, et ab* (leaf 1018, column 1, line 16; crop seen by Claude), and 1738's margin
   numerals stand on the line where a verse begins wherever in the line it begins, so the page fits either. 1573 prints *3 bonisq;*
   (notes reader, 1573 page image), and the Vulgate's and the Greek's verse 3 begin with the parents (*parentes enim illius*;
   Brenton *καὶ οἱ γονεῖς αὐτῆς*). **Recommendation (proofreader and Claude): move it to *bonisque*.** Not an Apply line: the
   verse division would be edited by hand in `text/orig/SUS.usfm`, the draft and the read lines (row 1018/0/16), with new layout
   rows for 2–3.
