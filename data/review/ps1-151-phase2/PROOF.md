# Psalms 1–151, phase 2: the proofreaders' brief (2026-12-03)

As Job's (`../job1-42-phase2/PROOF.md`, `p1.md`, `p2.md`; read them first) and Nehemiah's and 2 Chronicles' before
it (they found preview forms copied from slips in settled books, so don't trust a settled form blindly). Read **every
verse of your psalms in the preview** `text/draft/PSA.preview.usfm` (built by `propose` 2026-12-03 from the draft, the
approved spelling rules, and the merged calls in `data/decisions/Ps.layout.tsv` and `Ps.forms.tsv`) as a reader of the
finished edition would, against the BSB (`sources/parallel/bsb/Ps.tsv`, with its layout), the Vulgate, the Hebrew (wlc)
and 1738's printed text (`text/orig/PSA.usfm`, approved: never edit it; `../ps-orig-fixes.md` lists eleven readings
to be corrected in it). Read `BRIEF.md` beside this file, `STATUS.md` (every reader's calls, the ſ/f paragraph, the
merge), the verse readers' reports for your range (`rN.md`), `names.md`, `CLAUDE.md` and `brief.md`.

What the merge did (`merge.py`): the draft fixes of `../ps1-151-draft-fixes.md` §1, §3, §6 and §4 items 1–3, 5 are in
the draft and the rows; §2 (the *G. … H.* marks), §4 items 4, 6–12 (names) and §5 (1738's words against 1573) wait on
Nathan and are **not** applied: don't report them as errors, but say if you see a reason for or against. The names
reader's capital rule is applied (names and name-adjectives capitalized; *orcus*, *tartara*, *eurus*, *auster*,
*phrygiis*, *cherub-* lower; *Satan* 109:6). Titles (verse 0) stay prose; they become `\d` on settling.

Check:
- **Words**: compare the preview's words with 1738's word by word (a script printing each verse's preview and printed
  text with the differences marked, a psalm at a time). Every difference must be an approved spelling rule
  (`data/rules/orthography.tsv`, `data/rules/exceptions.tsv`) or an applied draft fix. Report any omission, misreading
  or unexplained change, any u/v or i/j the draft got wrong, and any doubtful *f*/*ſ*, *c*/*e*, *u*/*n* word (look at
  the page image `sources/archive/crops/1738-page-0LLL.jpg`, leaf per verse in `data/orig/Ps.pages.tsv`, zooming into
  your own scratch folder). Every *f*-word has been swept already (`fsweep-*.md`): don't redo that.
- **Spelling rules the readers flagged** (STATUS.md): the *-emt-*/*-umt-* forms (*interemti*, *exemti*, *absumta*,
  *contemtus*), 119:63 *me cum* (the approved `me cum → mecum` rule is wrong there: a row in `exceptions.tsv` is
  Claude's to add, as Job 6:4), 69:34 *marīa*, 66:18 *exaudīsset*, 145:15 and 146:6 *iīs*. List each place you meet
  in your range with the form the preview gives and what it should be; don't edit the rules.
- **Macrons**: every word's quantities in context (case, tense, *hīc*/*hic*, *vēnit*/*venit*, *īdem*/*idem* …), with
  `python -m pipeline latin macron WORD`; names as decided in `names.md`. `propose`'s words unknown to every source
  (in `../ps1-151-chNN.md`, flag *unknown*) need a look each.
- **Layout**: quotation marks (only Castellio's direct words quoted; *inquit* inside the marks as Job's brief shows;
  inner ‘…’ only for direct words; never across psalms; `propose` asks to look at 75:4 and 89:4's ‘…’), poetry on the
  BSB's lines broken only at Castellio's clause ends, stanza breaks, Sela at its line's end, capitals, punctuation.
  Consistency across the 22 readers' ranges matters most: the same construction set the same way throughout (the same
  refrain, the same parallel psalm: 14 and 53, 40:13–17 and 70, 57:7–11 and 60:5–12 with 108, 18 with 2 Sam 22, 96,
  105 and 106 with 1 Chr 16).

Write ONLY `pN-layout.tsv`, `pN-forms.tsv` here (the columns of the decision files; a layout row replaces the merged
row for its verse, so copy the merged row's text from `data/decisions/Ps.layout.tsv` and change only what you correct;
notes start `proofread:` and end `(proofreader pN, 2026-12-03)`) and `pN.md` (a short report: what you corrected,
spelling gaps that need a rule, what you left and why, anything for Nathan). Never edit the decision files, the rules,
the draft, the preview, `text/` or another reader's file; never run `propose` (it rewrites shared files). Write as
you go, a few psalms at a time, so nothing is lost if you are stopped (say in `pN.md` the last psalm done). Scripts go
in your own scratchpad folder as files (no heredocs or `python -c`: they collapse backslashes).

| id | psalms | |
|---|---|---|
| p1 | 1–41 | Book I |
| p2 | 42–72 | Book II |
| p3 | 73–106 | Books III–IV |
| p4 | 107–151 | Book V and Psalm 151 |
