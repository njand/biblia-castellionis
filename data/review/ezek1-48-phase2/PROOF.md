# Ezekiel 1–52, phase 2: the proofreaders' brief (2026-12-08)

As the Song's proofreader (`../song1-8-phase2/PROOF.md`, `p1.md`) and Ecclesiastes' (`../eccl1-12-phase2/PROOF.md`,
`p1.md`); Nehemiah's and 2 Chronicles' found preview forms copied from slips in settled books, so don't trust a settled
form blindly. Repo (Windows; Git Bash or PowerShell; set `PYTHONIOENCODING=utf-8`):
`C:\Users\nathanjamesanderson\Documents\biblia-castellionis`. Read **every verse of your chapters in the preview**
`text/draft/EZK.preview.usfm` (built by `propose` from the draft, the approved spelling rules, and the merged calls in
`data/decisions/Ezek.layout.tsv` and `Ezek.forms.tsv`) as a reader of the finished edition would, against the BSB
(`sources/parallel/bsb/Ezek.tsv`, with its layout), the Vulgate, the Hebrew (wlc) and 1738's printed text
(`text/orig/EZK.usfm`, approved: never edit it). Read first `BRIEF.md` beside this file (its conventions, and those
after r1), `STATUS.md` (the merge, the fixes), `../ezek1-48-draft-fixes.md` (every change from 1738's words the edition
makes: if it exists; otherwise `../ezek1-48-transcription.md`'s fixes), the verse readers' reports for your chapters
(`r1.md`–`r9.md`), and `CLAUDE.md`, `brief.md`.

Check:
- **Words**: compare the preview's words with 1738's word by word (a script printing each verse's preview and printed
  text with the differences marked, a chapter at a time). Every difference must be an approved spelling rule
  (`data/rules/orthography.tsv`; eight -mpt-/-mps- rows were added 2026-12-06) or a fix in `../ezek1-48-draft-fixes.md`.
  Report any omission, misreading or unexplained change, any u/v or i/j the draft got wrong (as *Esajas* for 1738's
  *Esaias*, fixed: look for others like it, a *j* between vowels in a Greek or Hebrew name), and any word where 1738 may
  have been misread in phase 1: check a doubtful *f*/*ſ*, *c*/*e*, *u*/*n* word against the page image
  `sources/archive/crops/1738-page-0LLL.jpg` (leaf per verse in `data/orig/Ezek.pages.tsv`), zooming with ffmpeg into
  your scratchpad (`data/witnesses/read-1738/partial/crop.py LEAF x0 y0 x1 y1 SCALE OUT.png` and `lines.py LEAF FIRST
  LAST` help). 1573 (MDZ bsb10141277, Ezekiel's canvases (found by the notes reader: see `notes.md` and `docs/editions.md`), hOCR cached: `python -c "from pipeline import mdz;
  print(mdz.page_text(mdz.page_words(N)))"`) is the second witness.
- **Names**: every proper name and adjective from a name in the form the settled books give it (search `text/*.usfm`;
  2 Kings 18–20 for chapters 36–39, 2 Chronicles, Ezekiel's names in Kings). List any name the preview spells
  otherwise, with the settled form and its count; correct macrons by a forms row, and report a spelling difference
  (not changed by you) for Claude.
- **Macrons**: every word's quantities in context (case, tense, *hīc*/*hic*, *vēnit*/*venit*, *pōpulus*/*populus*,
  *lēvis*/*levis*, *occīdo*/*occĭdo*, ablatives in *-ā* …), with `python -m pipeline latin macron WORD`. `propose`'s words
  unknown to every source (flag *unknown* in `../ezek1-48-chNN.md`) need a look each. Known already: *facro* at 28:14 and *fortiemini* at 45:1 are long ſ read as f (report them, Claude corrects them in the draft and `text/orig/`); 46:22 *fūmōsa* is uncertain.
- **Layout**: prose and verse as the BSB's, verse broken only at Castellio's clause ends, stanza breaks, the headings
  (`m`, then `\q1` without `\b` in the same row); quotation marks only by the conventions in `BRIEF.md` (God's words in
  the oracles unquoted; narrative scenes and words after a verb of saying quoted), *inquit* outside the marks; capitals
  and punctuation. **Consistency across the nine readers' ranges matters most**: the same formula, refrain or kind of
  speech set the same way throughout your chapters and against the chapters before them.

Write ONLY your own files: `data/review/ezek1-48-phase2/pN-layout.tsv`, `pN-forms.tsv` (the columns of the decision
files, with a header row; a layout row replaces the merged row for its verse, so copy the merged row's text from
`data/decisions/Ezek.layout.tsv` and change only what you correct — the text keeps the draft's words without macrons,
with `\\q1`-style breaks as there; a forms row is `id form note`; notes start `proofread:` and end `(proofreader pN,
2026-12-08)`) and `pN.md` (a short report: what you corrected, spelling gaps that need a rule, names, what you left and
why, and anything for Nathan). Never edit the decision files, the rules, the draft, the preview or `text/`; never run
`propose`. Write as you go, a chapter or two at a time, so nothing is lost if you are stopped (say in `pN.md` the last
chapter done). Scratchpad: `C:/Users/NATHAN~1/AppData/Local/Temp/claude/s/056318836741/scratchpad/pN/`.

Four proofreaders, one at a time; each reads the reports of those before it. Ezekiel is long (1,273 verses): the
settled books to compare names with are Jeremiah and Isaiah (the parallel oracles and names), 1 Kings 6–8 and 2 Chronicles 3–4 (the temple's words); Ezekiel has no ranges. Also read `STATUS.md`'s last paragraph (the merge) and
`notes.md` for the notes proposed (do not apply them: they go in at settling).

| id | chapters |
|---|---|
| p1 | 1–14 |
| p2 | 15–23 |
| p3 | 24–36 |
| p4 | 37–48 |
