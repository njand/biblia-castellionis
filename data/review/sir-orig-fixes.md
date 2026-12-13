# Sirach in the printed text: corrections after its approval

*2026-12-13.* Found in phase 2 (the notes reader) after the printed text was approved (decision 107), checked by Claude on 1738's page.
Items 2–3 found by proofreader p2, checked by Claude on the page the same way. The read lines (`data/witnesses/read-1738/Sir1-51.tsv`)
are corrected now; the draft by `sir1-51-draft-fixes.md` §5 and §7. To apply once accepted: `python -m pipeline review apply
data/review/sir-orig-fixes.md --items 1 2 3 --to text/orig/SIR.usfm --write`.

**Decision:** accept (Nathan, 2026-12-13: "Yes, as recommended", on `sir1-51-edition.md`); applied to `text/orig/SIR.usfm`.

1. **Sir 29:15** *adferet* → *adseret* (long ſ read as f). Leaf 799, column 0, line 5 (`sources/archive/crops/1738-page-0799.jpg`,
   enlarged by Claude): *te ab omni malo adſeret.L.*; the letter after *ad* has its nub on the left and no crossbar on the right.
   1573 (canvas 473) and 1554 (canvas 410) print *aſſeret* (the notes reader, page images): *ea te ab omni malo asseret*, it will set
   you free from every evil, the Greek ἐξελεῖταί σε ἐκ πάσης κακώσεως. 29:6 *dimidium vix adferet* is a true *f* and stays.
   **Recommendation (Claude): accept.**
    **Apply:** `Sir.29.15` la: `ab omni malo adferet.` → `ab omni malo adseret.`
2. **Sir 28:28** *feras* → *seras* (long ſ read as f). Leaf 798, column 0, line 43 (enlarged by Claude): *tuo fores, et auribus ſeras
   facito.*; its first letter has no crossbar on the right and matches the ſ of *circumſepito* two lines above. The sense wants bolts
   beside doors (the Vulgate 28:28 *ostia … et seras*); *feras*, wild beasts, does not construe. **Recommendation (Claude): accept.**
    **Apply:** `Sir.28.28` la: `auribus feras facito` → `auribus seras facito`
3. **Sir 36:27** *transfilienti* → *transsilienti* (long ſ read as f). Leaf 805, column 0, line 20 (enlarged by Claude):
   *transſilienti?*; *transfilio* is no Latin word, *trānsiliō*/*transsiliō* (to leap across) is the sense (a robber who leaps from city
   to city, the Greek ἀφαλλομένῳ). **Recommendation (Claude): accept.**
    **Apply:** `Sir.36.27` la: `transfilienti?` → `transsilienti?`
