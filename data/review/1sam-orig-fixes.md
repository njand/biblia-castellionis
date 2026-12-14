# 1 Samuel in the printed text: corrections after its approval

*2026-12-13.* Found in the final audit (`data/review/audit/1Sam/r10.tsv`, 26:7) after the printed text was approved
(2026-11-20), checked by Claude on 1738's page. The read lines (`data/witnesses/read-1738/1Sam1-31.tsv`, leaf 352,
column 0, line 26) are corrected now; the edited text by `data/review/1sam-audit.md`. To apply once accepted:
`python -m pipeline review apply data/review/1sam-orig-fixes.md --items 1 --to text/orig/1SA.usfm --write`.

**Decision:** accept (Nathan, 2026-12-13: "Accept them"); applied to `text/orig/1SA.usfm`.

1. **1 Sam 26:7** *ostendunt* → *offendunt* (ff ligature read as ſt). Leaf 352, column 0, lines 26–27
   (`sources/archive/crops/1738-page-0352.jpg`, enlarged four times by Claude): *per noctem, offen-* / *dunt Saulum*; both tall
   letters carry the hooked top of an *f*, and there is no short *t*. 1573 prints *offendunt Saulum* (MDZ full-text search,
   2026-12-13), and Wikisource *offendunt*: they find Saul asleep, as the Hebrew וְהִנֵּה שָׁאוּל שֹׁכֵב. *ostendunt* (they show)
   does not construe here. 14:11 *præsidiō ostendunt* (they show themselves) is a true *st* and stays.
   **Recommendation (Claude): accept.**
    **Apply:** `1Sam.26.7` la: `per noctem, ostendunt Saulum` → `per noctem, offendunt Saulum`
