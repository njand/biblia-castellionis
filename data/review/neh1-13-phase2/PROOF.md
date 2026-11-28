# Nehemiah 1–13, phase 2: the proofreaders' brief (2026-11-27)

As Ezra's two proofreaders (`../ezra1-10-phase2/p1.md`, `p2.md`, `PROOF.md` there) and 2 Chronicles' four (read
`../2chr1-36-phase2/p2.md` and `p4.md`: they found preview forms copied from slips in settled books, so don't trust a
settled form blindly): read **every verse of your
chapters in the preview** `text/draft/NEH.preview.usfm` (built by `propose` from the draft, the approved spelling rules,
and the merged calls in `data/decisions/Neh.layout.tsv` and `Neh.forms.tsv`) as a reader of the finished edition
would, against the BSB (`sources/parallel/bsb/Neh.tsv`, with its layout), the Vulgate, the Hebrew (wlc), Ezra's preview for ch. 7
(`text/draft/EZR.preview.usfm` ch. 2), and 1738's printed text
(`text/orig/draft/NEH.usfm`, in review: never edit it). Read `BRIEF.md` beside this file for the rules, and `CLAUDE.md`,
`brief.md`.

Check:
- **Words**: compare the preview's words with 1738's word by word (a script that prints each verse's preview and printed
  text with the differences marked, a chapter at a time). Every difference must be an approved spelling rule
  (`data/rules/orthography.tsv`) or a listed draft fix (`../neh1-13-draft-fixes.md` §1–3; §4's *Hanun* is
  Nathan's, not applied). Report any omission, misreading or unexplained change, and any u/v or i/j
  the draft got wrong (Ezra had *beniamiticarum*, *adiutoribus*, *Vel* for Uel; Nehemiah *adivvi*).
- **Macrons**: every word's quantities in context (case, tense, *hīc*/*hic*, *vēnit*/*venit* …), with
  `python -m pipeline latin macron WORD`; names as decided in `names.md` and `names-forms.tsv` here (merged into the
  decision files before you start). `propose`'s 92 words unknown to every source (in `../neh1-13-chNN.md`, flag
  *unknown*) need a look each.
- **Layout**: quotation marks (balanced, reported speech unmarked, *X: words, inquit* with a comma; 34 “ in the preview, balanced), paragraphs (at Castellio's sentence starts, 1738's indents, split near 250 words),
  poetry, capitals, punctuation.

Write ONLY `data/review/neh1-13-phase2/pN-layout.tsv`, `pN-forms.tsv` (the columns of the decision files; a layout row
replaces the merged row for its verse, so copy the merged row's text and change only what you correct; notes start
`proofread:` and end `(proofreader pN, 2026-11-27)`) and `pN.md` (a short report: what you corrected, spelling gaps that
need a rule, what you left and why, and anything for Nathan). Never edit the decision files, the rules, the draft, the
preview or `text/`; never run `propose` (it rewrites shared files). Write as you go.

Nehemiah specifics: the lists (3, 7 as Ezra 2, 10:1–27, 11, 12:1–26) are prose paragraphs with the names reader's
forms; Nehemiah's first person unquoted, the speeches quoted (r1–r4.md); the Levites' and Ezra's prayer 9:5b–38 quoted
(9:5b–6 as verse). 1738's chapters 2 and 8 began inside the KJV's 1:11 and 7:73. Open questions to leave and mention:
§4's *Hanun*; the covenant 10:28–39 unquoted; 4:2 and 13:26's parentheses inside their quotations.

| id | chapters |
|---|---|
| p1 | 1–6 |
| p2 | 7–13 |
