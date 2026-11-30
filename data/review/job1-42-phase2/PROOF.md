# Job 1–42, phase 2: the proofreaders' brief (2026-11-30)

As Nehemiah's two proofreaders (`../neh1-13-phase2/PROOF.md`, `p1.md`, `p2.md`) and 2 Chronicles' (`../2chr1-36-phase2/p2.md`,
`p4.md`: they found preview forms copied from slips in settled books, so don't trust a settled form blindly). Read
**every verse of your chapters in the preview** `text/draft/JOB.preview.usfm` (built by `propose` from the draft, the
approved spelling rules, and the merged calls in `data/decisions/Job.layout.tsv` and `Job.forms.tsv`) as a reader of the
finished edition would, against the BSB (`sources/parallel/bsb/Job.tsv`, with its layout), the Vulgate, the Hebrew (wlc)
and 1738's printed text (`text/orig/JOB.usfm`, approved: never edit it; `../job-orig-fixes.md` lists five readings to be
corrected in it). Read `BRIEF.md` beside this file and the verse readers' reports `r1.md` (its conventions) to `r10.md`,
`names.md`, and `STATUS.md` (the merge: a running speech reopens with “ at a chapter start); and `CLAUDE.md`, `brief.md`.

Check:
- **Words**: compare the preview's words with 1738's word by word (a script printing each verse's preview and printed
  text with the differences marked, a chapter at a time). Every difference must be an approved spelling rule
  (`data/rules/orthography.tsv`) or a listed draft fix (`../job1-42-draft-fixes.md` §1, §3, §4; §5's ten words wait on
  Nathan and are not applied). Report any omission, misreading or unexplained change, any u/v or i/j the draft got
  wrong, and any word where 1738 may have been misread in phase 1 (five long *ſ* read as *f* were found: check any
  doubtful *f*/*ſ*, *c*/*e*, *u*/*n* word against the page image `sources/archive/crops/1738-page-0LLL.jpg`, leaf per
  verse in `data/orig/Job.pages.tsv`, zooming with ffmpeg into your own scratch folder).
- **Macrons**: every word's quantities in context (case, tense, *hīc*/*hic*, *vēnit*/*venit*, *īdem*/*idem* …), with
  `python -m pipeline latin macron WORD`; names as decided in `names.md`. `propose`'s 21 words unknown to every source
  (in `../job1-42-chNN.md`, flag *unknown*) need a look each.
- **Layout**: quotation marks (each speech one quotation, reopened at a chapter start; *inquit* outside the marks;
  inner ‘…’ only for direct words), poetry on the BSB's lines broken only at Castellio's clause ends, stanza breaks,
  paragraphs in the prose, capitals, punctuation. Consistency across the readers' ranges matters most: the same
  construction set the same way throughout.

Write ONLY `data/review/job1-42-phase2/pN-layout.tsv`, `pN-forms.tsv` (the columns of the decision files; a layout row
replaces the merged row for its verse, so copy the merged row's text from `data/decisions/Job.layout.tsv` and change
only what you correct; notes start `proofread:` and end `(proofreader pN, 2026-11-30)`) and `pN.md` (a short report:
what you corrected, spelling gaps that need a rule, what you left and why, and anything for Nathan). Never edit the
decision files, the rules, the draft, the preview or `text/`; never run `propose` (it rewrites shared files). Write as
you go, a few chapters at a time, so nothing is lost if you are stopped (say in `pN.md` the last chapter done).

| id | chapters |
|---|---|
| p1 | 1–21 |
| p2 | 22–42 |
