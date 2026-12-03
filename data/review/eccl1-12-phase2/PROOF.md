# Ecclesiastes 1–12, phase 2: the proofreader's brief (2026-12-03)

As Nehemiah's two proofreaders (`../neh1-13-phase2/PROOF.md`, `p1.md`, `p2.md`) and 2 Chronicles' (`../2chr1-36-phase2/p2.md`,
`p4.md`: they found preview forms copied from slips in settled books, so don't trust a settled form blindly). Read
**every verse of Ecclesiastes in the preview** `text/draft/ECC.preview.usfm` (built by `propose` from the draft, the
approved spelling rules, and the merged calls in `data/decisions/Eccl.layout.tsv` and `Eccl.forms.tsv`) as a reader of the
finished edition would, against the BSB (`sources/parallel/bsb/Eccl.tsv`, with its layout), the Vulgate, the Hebrew (wlc)
and 1738's printed text (`text/orig/ECC.usfm`, approved: never edit it). Read `BRIEF.md` beside this file and the verse readers' reports `r1.md` and `r2.md` (their conventions), and `STATUS.md` (the merge, the rules added); and `CLAUDE.md`, `brief.md`.

Check:
- **Words**: compare the preview's words with 1738's word by word (a script printing each verse's preview and printed
  text with the differences marked, a chapter at a time). Every difference must be an approved spelling rule
  (`data/rules/orthography.tsv`) or a listed draft fix (`../eccl1-12-draft-fixes.md` §1; §5's one word, 5:12 *parvum*, waits
  on Nathan and is not applied). Report any omission, misreading or unexplained change, any u/v or i/j the draft got
  wrong, and any word where 1738 may have been misread in phase 1 (Proverbs had one long *ſ* read as *f*, 2:7 *reſeruat*, and Job five; Ecclesiastes' readers corrected 3:2 *serendi*, *sata*, 8:14 *sontes*, 11:4 *serit*: check any
  doubtful *f*/*ſ*, *c*/*e*, *u*/*n* word against the page image `sources/archive/crops/1738-page-0LLL.jpg`, leaf per
  verse in `data/orig/Eccl.pages.tsv`, zooming with ffmpeg into your own scratch folder).
- **Macrons**: every word's quantities in context (case, tense, *hīc*/*hic*, *vēnit*/*venit*, *īdem*/*idem* …), with
  `python -m pipeline latin macron WORD`; the names (*Dāvīd*, *Hierosolyma*, *Israēlītæ*) as the settled books mark them. `propose`'s words unknown to every
  source (in `../eccl1-12-chNN.md`, flag *unknown*) need a look each.
- **Layout**: quotation marks (each speech one quotation; *inquit* outside the marks; inner ‘…’ only for direct
  words), prose paragraphs and the verse passages on the BSB's lines broken only at Castellio's clause ends, stanza breaks,
  the heading 1:1, 1:2 and 12:8 (*inquit concionator*) set alike, capitals, punctuation (the readers changed a few stops,
  each on 1573's page: see their reports). Consistency across the two readers' ranges (1–6, 7–12) matters most: the same
  construction set the same way throughout.

Write ONLY `data/review/eccl1-12-phase2/p1-layout.tsv`, `p1-forms.tsv` (the columns of the decision files; a layout row
replaces the merged row for its verse, so copy the merged row's text from `data/decisions/Eccl.layout.tsv` and change
only what you correct; notes start `proofread:` and end `(proofreader p1, 2026-12-03)`) and `p1.md` (a short report:
what you corrected, spelling gaps that need a rule, what you left and why, and anything for Nathan). Never edit the
decision files, the rules, the draft, the preview or `text/`; never run `propose` (it rewrites shared files). Write as
you go, two chapters at a time, so nothing is lost if you are stopped (say in `p1.md` the last chapter done).

One proofreader, **p1**, all twelve chapters.
