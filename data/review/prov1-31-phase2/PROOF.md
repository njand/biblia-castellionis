# Proverbs 1–31, phase 2: the proofreaders' brief (2026-12-02)

As Nehemiah's two proofreaders (`../neh1-13-phase2/PROOF.md`, `p1.md`, `p2.md`) and 2 Chronicles' (`../2chr1-36-phase2/p2.md`,
`p4.md`: they found preview forms copied from slips in settled books, so don't trust a settled form blindly). Read
**every verse of your chapters in the preview** `text/draft/PRO.preview.usfm` (built by `propose` from the draft, the
approved spelling rules, and the merged calls in `data/decisions/Prov.layout.tsv` and `Prov.forms.tsv`) as a reader of the
finished edition would, against the BSB (`sources/parallel/bsb/Prov.tsv`, with its layout), the Vulgate, the Hebrew (wlc)
and 1738's printed text (`text/orig/PRO.usfm`, approved: never edit it; `../prov-orig-fixes.md` lists two readings to be
corrected in it). Read `BRIEF.md` beside this file and the verse readers' reports `r1.md` to `r8.md` (their conventions; r8
decided the names of 30–31), and `STATUS.md` (the merge, the rules added); and `CLAUDE.md`, `brief.md`.

Check:
- **Words**: compare the preview's words with 1738's word by word (a script printing each verse's preview and printed
  text with the differences marked, a chapter at a time). Every difference must be an approved spelling rule
  (`data/rules/orthography.tsv`) or a listed draft fix (`../prov1-31-draft-fixes.md` §1–4; §5's one word, 9:18 *ut alienam*, waits
  on Nathan and is not applied). Report any omission, misreading or unexplained change, any u/v or i/j the draft got
  wrong, and any word where 1738 may have been misread in phase 1 (one long *ſ* read as *f* was found, 2:7 *reſeruat*, and Job had five: check any
  doubtful *f*/*ſ*, *c*/*e*, *u*/*n* word against the page image `sources/archive/crops/1738-page-0LLL.jpg`, leaf per
  verse in `data/orig/Prov.pages.tsv`, zooming with ffmpeg into your own scratch folder).
- **Macrons**: every word's quantities in context (case, tense, *hīc*/*hic*, *vēnit*/*venit*, *īdem*/*idem* …), with
  `python -m pipeline latin macron WORD`; names as r8 decided them. `propose`'s 8 words unknown to every source
  (in `../prov1-31-chNN.md`, flag *unknown*) need a look each.
- **Layout**: quotation marks (each speech one quotation; *inquit* outside the marks; inner ‘…’ only for direct
  words), poetry on the BSB's lines broken only at Castellio's clause ends, stanza breaks, the headings (1:1, 24:23,
  25:1, 30:1, 31:1), Castellio's Greek additions set as verse, capitals, punctuation (the readers changed a few stops,
  each on 1573's page: see their reports). Consistency across the readers' ranges matters most: the same
  construction set the same way throughout.

Write ONLY `data/review/prov1-31-phase2/pN-layout.tsv`, `pN-forms.tsv` (the columns of the decision files; a layout row
replaces the merged row for its verse, so copy the merged row's text from `data/decisions/Prov.layout.tsv` and change
only what you correct; notes start `proofread:` and end `(proofreader pN, 2026-12-02)`) and `pN.md` (a short report:
what you corrected, spelling gaps that need a rule, what you left and why, and anything for Nathan). Never edit the
decision files, the rules, the draft, the preview or `text/`; never run `propose` (it rewrites shared files). Write as
you go, a few chapters at a time, so nothing is lost if you are stopped (say in `pN.md` the last chapter done).

| id | chapters |
|---|---|
| p1 | 1–15 |
| p2 | 16–31 |
