# Ezra 1–10, phase 2: the proofreaders' brief (2026-11-27)

As 2 Chronicles' four proofreaders (`../2chr1-36-phase2/p1.md`–`p4.md`, `PROOF.md` there; read p2.md and p4.md first:
they found preview forms copied from slips in settled books, so don't trust a settled form blindly): read **every verse of your
chapters in the preview** `text/draft/EZR.preview.usfm` (built by `propose` from the draft, the approved spelling rules,
and the merged calls in `data/decisions/Ezra.layout.tsv` and `Ezra.forms.tsv`) as a reader of the finished edition
would, against the BSB (`sources/parallel/bsb/Ezra.tsv`, with its layout), the Vulgate, the Hebrew (wlc), 2 Chronicles' preview
for 1:1–3 (`text/draft/2CH.preview.usfm` 36:22–23), and 1738's printed text
(`text/orig/draft/EZR.usfm`, in review: never edit it). Read `BRIEF.md` beside this file for the rules, and `CLAUDE.md`,
`brief.md`.

Check:
- **Words**: compare the preview's words with 1738's word by word (a script that prints each verse's preview and printed
  text with the differences marked, a chapter at a time). Every difference must be an approved spelling rule
  (`data/rules/orthography.tsv`) or a listed draft fix (`../ezra1-10-draft-fixes.md` §1–3; §4's two names are
  Nathan's, not applied). Report any omission, misreading or unexplained change, and any u/v or i/j
  the draft got wrong (*beniamiticarum*, *adiutoribus*, *Vel* for Uel were three).
- **Macrons**: every word's quantities in context (case, tense, *hīc*/*hic*, *vēnit*/*venit* …), with
  `python -m pipeline latin macron WORD`; names as decided in `names.md` and `names-forms.tsv` here (merged into the
  decision files before you start). `propose`'s 50 words unknown to every source (in `../ezra1-10-chNN.md`, flag
  *unknown*) need a look each.
- **Layout**: quotation marks (balanced, reported speech unmarked, *X: words, inquit* with a comma; 13 “ and 2 ‘ in the preview, balanced), paragraphs (at Castellio's sentence starts, 1738's indents, split near 250 words),
  poetry, capitals, punctuation.

Write ONLY `data/review/ezra1-10-phase2/pN-layout.tsv`, `pN-forms.tsv` (the columns of the decision files; a layout row
replaces the merged row for its verse, so copy the merged row's text and change only what you correct; notes start
`proofread:` and end `(proofreader pN, 2026-11-27)`) and `pN.md` (a short report: what you corrected, spelling gaps that
need a rule, what you left and why, and anything for Nathan). Never edit the decision files, the rules, the draft, the
preview or `text/`; never run `propose` (it rewrites shared files). Write as you go.

Ezra specifics: the lists (2:1–70, 8:1–20, 10:18–44) are prose paragraphs with the names reader's forms (the ablative
*-ā* on every first-declension name); the letters and decrees are quoted (r2.md); Ezra's prayer 9:6–15 is quoted (r3.md).
1738's 8:1–2 are the KJV's 7:27–28. Open questions to leave and mention: §4's *Bebai*, *Elioenais*; *dēditīti-*
(Gaffiot *dēditīcius*); 2:62 *hī, inquam,*.

| id | chapters |
|---|---|
| p1 | 1–5 |
| p2 | 6–10 |
