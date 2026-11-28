# 2 Chronicles 1–36, phase 2: the proofreaders' brief (2026-11-26)

As 2 Kings' four proofreaders (`../2kgs1-25-phase2/p1.md`–`p4.md`, `PROOF.md` there): read **every verse of your
chapters in the preview** `text/draft/2CH.preview.usfm` (built by `propose` from the draft, the approved spelling rules,
and the merged calls in `data/decisions/2Chr.layout.tsv` and `2Chr.forms.tsv`) as a reader of the finished edition
would, against the BSB (`sources/parallel/bsb/2Chr.tsv`, with its layout), the Vulgate, the Hebrew (wlc), the settled
1–2 Kings where Chronicles retells them (`text/1KI.usfm`, `text/2KI.usfm`), and 1738's printed text
(`text/orig/draft/2CH.usfm`, in review: never edit it). Read `BRIEF.md` beside this file for the rules, and `CLAUDE.md`,
`brief.md`.

Check:
- **Words**: compare the preview's words with 1738's word by word (a script that prints each verse's preview and printed
  text with the differences marked, a chapter at a time). Every difference must be an approved spelling rule
  (`data/rules/orthography.tsv`) or a listed draft fix (`../2chr1-36-draft-fixes.md`, and the names reader's proposed
  fixes in `names.md` here, not yet applied). Report any omission, misreading or unexplained change, and any u/v or i/j
  the draft got wrong (*deservissent* for 1738's *deseruissent* was one).
- **Macrons**: every word's quantities in context (case, tense, *hīc*/*hic*, *vēnit*/*venit* …), with
  `python -m pipeline latin macron WORD`; names as decided in `names.md` and `names-forms.tsv` here (merged into the
  decision files before you start). `propose`'s 133 words unknown to every source (in `../2chr1-36-chNN.md`, flag
  *unknown*) need a look each.
- **Layout**: quotation marks (balanced, reported speech unmarked, *X: words, inquit* with a comma; `propose` lists 13
  to look at, 18:16–21 among them), paragraphs (at Castellio's sentence starts, 1738's indents, split near 250 words),
  poetry, capitals, punctuation.

Write ONLY `data/review/2chr1-36-phase2/pN-layout.tsv`, `pN-forms.tsv` (the columns of the decision files; a layout row
replaces the merged row for its verse, so copy the merged row's text and change only what you correct; notes start
`proofread:` and end `(proofreader pN, 2026-11-26)`) and `pN.md` (a short report: what you corrected, spelling gaps that
need a rule, what you left and why, and anything for Nathan). Never edit the decision files, the rules, the draft, the
preview or `text/`; never run `propose` (it rewrites shared files). Write as you go.

2 Chronicles specifics: the draft fixes took out 1738's slips and Castellio's marks (25:28 *L. G. … H.*, 33:13 the
Prayer of Manasses' *L. … H.*); the verse readers' reports `r1.md`–`r11.md` and `names.md` say what was decided and what
was left open. 1738's chapter breaks at 10:1, 13:1, 19:1, 23:1, 25:1, 27:1, 28:1 and 29:1 differ from the KJV's
(`BRIEF.md`). The Prayer of Manasses is all inside 33:13, set by reader r10 as Manasseh's quoted speech in three
paragraphs: read it as carefully as the rest (its place in the Bible is Nathan's question). Spelling as 2 Kings
settled it (decision 37's *ad-*: *adsistō*, *adsector*, *adstruō*, *adsignō*, *adsequor* keep *ad-*; rows added
2026-11-26 for this book's *adplic-*, *adgred-* and the rest). Open questions to leave as they are and mention: *platea*
(29:4 *plateā* by Gaffiot, 32:6 *platēam* as the settled Gospels), the name *Obedi* (15:1, 15:8, 23:1; the
*obedi → oboedi* rule), 20:33 *nec dum*.

| id | chapters |
|---|---|
| p1 | 1–9 |
| p2 | 10–18 |
| p3 | 19–27 |
| p4 | 28–36 |
