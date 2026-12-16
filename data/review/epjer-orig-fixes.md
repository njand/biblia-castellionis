# The Letter of Jeremiah in the printed text: corrections after its approval

*2026-12-14.* Found in phase 2 (verse reader r1) after the printed text was approved (decision 113), checked by Claude on 1738's
page. The read lines (`data/witnesses/read-1738/EpJer1.tsv`) are corrected now; the draft by `epjer-bar-draft-fixes.md` §2. To
apply once accepted: `python -m pipeline review apply data/review/epjer-orig-fixes.md --items 1 --to text/orig/LJE.usfm --write`.

**Decision:** item 1 accepted (Nathan, 2026-12-14, "Yes, as recommended", on `data/review/epjer1-bar1-5-edition.md`; decision 114).

1. **EpJer 52** *præstatiores* → *præstantiores* (a letter restored wrongly). Leaf 940, column 1, line 24
   (`sources/archive/crops/1738-page-0940.jpg`, cropped by Claude): the photograph's right edge cuts the line after
   *præſta*; the *n* and the hyphen are beyond it, and phase 1 restored the line end as *præsta-*. The next line begins *tiores*.
   1750 prints *præstantiores*; *præstatiores* is no Latin word (the stars, moon and sun are not *præstantiores* than beasts,
   which at least can shelter). **Recommendation (Claude): accept**; another copy of 1738 could confirm the letter.
    **Apply:** `EpJer.1.52` la: `illis præstatiores` → `illis præstantiores`
