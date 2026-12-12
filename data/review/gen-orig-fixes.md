# Genesis in the printed text: three misreadings found by the final audit

*2026-12-11.* The final audit's readers of Genesis (`data/review/audit/Gen/r4`, `r11`) doubted three words that make
no sense. Each was checked on 1738's page image (archive.org bibliasacraexseb01cast; the crops are in
`sources/archive/crops/`), and each was misread when the printed text was drawn up, so `text/orig/GEN.usfm` and the
edited text both carry it. The edited text's corrections are in `data/review/gen-audit.md`, under the standing order
(misreadings checked on the page). Once accepted, apply the printed-text items with
`python -m pipeline review apply data/review/gen-orig-fixes.md --to text/orig/GEN.usfm --write`.

**Decision:** accept (Nathan, 2026-12-12: "Accept them")

1. **Genesis 15:7** *cum* → *eum*: leaf 73 prints *et eum ſic adfatus eſt* (crop `1738-gen15-7.jpg`); 1750 and 1726
   read *eum* too, and the Hebrew has אֵלָיו, "to him".
    **Apply:** `Gen.15.7` la: `et cum sic adfatus` → `et eum sic adfatus`

2. **Genesis 16:5** *sit* → *fit*: leaf 74 prints *mihi per te fit iniuria*, the f with its crossbar (crop
   `1738-gen16-5.jpg`): "I am wronged through you". (*Ioua sit inter me et te vindex* later in the verse is *sit*.)
    **Apply:** `Gen.16.5` la: `per te sit iniuria` → `per te fit iniuria`

3. **Genesis 44:28** *ne* → *nec*: leaf 107 prints *deplorasset, nec eum vnquam postea vidisset* (crop
   `1738-gen44-28.jpg`): "nor had he seen him since".
    **Apply:** `Gen.44.28` la: `deplorasset, ne eum` → `deplorasset, nec eum`
