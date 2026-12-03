# Song of Songs 1–8, phase 2: the proofreader's brief (2026-12-03)

As Ecclesiastes' proofreader (`../eccl1-12-phase2/PROOF.md`, `p1.md`) and Nehemiah's and 2 Chronicles' (they found
preview forms copied from slips in settled books, so don't trust a settled form blindly). Repo (Windows; Git Bash or
PowerShell): `C:\Users\nathanjamesanderson\Documents\biblia-castellionis`. Read **every verse of the Song in the
preview** `text/draft/SNG.preview.usfm` (built by `propose` from the draft, the approved spelling rules, and the merged
calls in `data/decisions/Song.layout.tsv` and `Song.forms.tsv`) as a reader of the finished edition would, against the
BSB (`sources/parallel/bsb/Song.tsv`, with its layout), the Vulgate, the Hebrew (wlc) and 1738's printed text
(`text/orig/SNG.usfm`, approved: never edit it). Read `BRIEF.md` beside this file and the verse readers' reports `r1.md`
and `r2.md` (their conventions), and `STATUS.md` (the merge, the rules added); and `CLAUDE.md`, `brief.md`.

Check:
- **Words**: compare the preview's words with 1738's word by word (a script printing each verse's preview and printed
  text with the differences marked, a chapter at a time). Every difference must be an approved spelling rule
  (`data/rules/orthography.tsv`) or a fix listed in `STATUS.md`. Report any omission, misreading or unexplained change,
  any u/v or i/j the draft got wrong (the draft's `vj` slips were fixed: look for any like them), and any word where
  1738 may have been misread in phase 1: check any doubtful *f*/*ſ*, *c*/*e*, *u*/*n* word against the page image
  `sources/archive/crops/1738-page-0LLL.jpg` (leaf per verse in `data/orig/Song.pages.tsv`), zooming with ffmpeg into
  the session scratchpad
  (`C:/Users/NATHAN~1/AppData/Local/Temp/claude/1d97e08c3197217e/8719f7ee-8aa6-4f66-b8ce-84b9ca43cf13/scratchpad/`;
  `data/witnesses/read-1738/partial/crop.py LEAF x0 y0 x1 y1 SCALE OUT.png` and `lines.py LEAF FIRST LAST` help).
- **Macrons**: every word's quantities in context (case, tense, *hīc*/*hic*, *vēnit*/*venit*, *suāviō*/*suāvio* …), with
  `python -m pipeline latin macron WORD`; names and their adjectives as the settled books mark them. `propose`'s words
  unknown to every source (in `../song1-8-chNN.md`, flag *unknown*) need a look each.
- **Layout**: verse on the BSB's lines broken only at Castellio's clause ends, stanza breaks, the heading 1:1;
  quotation marks only where the Latin has a speech verb (2:10's *inquit*, 5:2's knocking voice …; see the readers'
  reports), *inquit* outside the marks; capitals and punctuation. Consistency across the two readers' ranges (1–4, 5–8)
  matters most: the refrains (2:7, 3:5, 8:4; 2:16, 6:3; 2:17, 8:14) and the descriptions (4:1–7, 5:10–16, 6:4–9,
  7:1–9) set the same way throughout.

Write ONLY `data/review/song1-8-phase2/p1-layout.tsv`, `p1-forms.tsv` (the columns of the decision files; a layout row
replaces the merged row for its verse, so copy the merged row's text from `data/decisions/Song.layout.tsv` and change
only what you correct; notes start `proofread:` and end `(proofreader p1, 2026-12-03)`) and `p1.md` (a short report:
what you corrected, spelling gaps that need a rule, what you left and why, and anything for Nathan). Never edit the
decision files, the rules, the draft, the preview or `text/`; never run `propose`. Write as you go, two chapters at a
time, so nothing is lost if you are stopped (say in `p1.md` the last chapter done).

One proofreader, **p1**, all eight chapters.
