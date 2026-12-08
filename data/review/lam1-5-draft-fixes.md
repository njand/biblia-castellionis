# Lamentations 1–5: changes to the draft before phase 2

*2026-12-07 (Claude; Nathan's "Continue through the end of the book … apply your best judgement").*

1. **The acrostic letters** (א ב ג … ת, 1738's printed 132: one before every verse's first word in chapters 1–4, as the
   readers found) are taken out of `text/draft/LAM.usfm`, as Psalm 119's stanza headings (*Aleph* … *Thau*) were left
   out of the edition. They stay in `text/orig/LAM.usfm` (the printed text) and in the read lines. **For Nathan's later
   call**: the edition could show them as `\qa` stanza headings (USFM's acrostic marker; the site has Ezra SIL for
   Hebrew), chapter 3 with each letter once for its three verses; not built, as the pipeline has no `\qa` support yet.
   1738 puts ע before פ in chapters 2–4 (the Hebrew chapter 1's order; the Masoretic chapters 2–4 have פ first).
2. **The preamble** *G. L. POSTQVAM … his verbis: H.* is verse 0, as the read lines have it. Phase 2 turns its marks
   into a note (the Psalms' device).
3. **Versification**: `data/versification/Lam1-5.draft.edits.tsv` (5:19 split at *cur nostri*; 1738's repeat of 5:21
   joined to 5:22, which the draft carries as a second line of the verse).
4. **1738's slips** (decision 30's standing rule; each seen on the page or in the readers' notes, 1573 agreeing):
   1:21 *tu eceris* → *tu feceris* (no f on the page, sheet 9 row 117); 2:5 *conflaui* → *conflauit*; 2:16 *nacti fumus*
   → *nacti sumus* (long s read as f); 3:64 *Red de eis* → *Redde eis* (the line-end *Red-/de*); 4:10 *adcibum* →
   *ad cibum*; 5:16 *pecauimus* → *peccavimus*; **2:15 *qua totius orbis voluptas* → *quae totius …*** (1573 reads *quae*;
   the sentence needs the nominative; the proofreader's find). The printed text keeps all seven as 1738 prints them.
5. **A spelling rule** (`data/rules/orthography.tsv`): *consumtam* → *consumptam* (3:22), after the approved *consumtum*,
   *consumti*, *consumto*.
