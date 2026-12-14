# *cithara*, not *cythara*: one spelling across the edition

*2026-12-13.* The final audit of 1 Samuel (`data/review/audit/1Sam/r4.tsv`, 10:5) found *cytharā* in the
settled text. Everywhere else the settled text spells the word *cithar-* (52 times across the OT and NT). The one
other *y* spelling is Nehemiah 12:27 *cytharīs*, outside 1 Samuel. `python -m pipeline latin macron cytharis`
says "no source knows this form". The printed text (`text/orig/NEH.usfm`) reads *cytharis*, 1738's own spelling,
and stays as printed (decision 58). The edited text follows Gaffiot's spelling, as for any other word.

1 Samuel 10:5 is corrected in `data/review/1sam-audit.md`. This file corrects Nehemiah.

**Recommendation:** *citharīs*, as the edition spells the word everywhere else.

**Decision:** accept (Nathan, 2026-12-13: "Accept them", with the 1 Samuel audit)

1. **Nehemiah 12:27** *cytharīs* → *citharīs*.
    **Apply:** `Neh.12.27` la: `nablīs et cytharīs` → `nablīs et citharīs`
