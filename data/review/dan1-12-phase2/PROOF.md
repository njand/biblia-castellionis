# Daniel 1–12, phase 2: the proofreaders' brief (2026-12-09)

As the Song's proofreader (`../song1-8-phase2/PROOF.md`, `p1.md`) and Ecclesiastes' (`../eccl1-12-phase2/PROOF.md`,
`p1.md`); Nehemiah's and 2 Chronicles' found preview forms copied from slips in settled books, so don't trust a settled
form blindly. Repo (Windows; Git Bash or PowerShell; set `PYTHONIOENCODING=utf-8`):
`C:\Users\nathanjamesanderson\Documents\biblia-castellionis`. Read **every verse of your chapters in the preview**
`text/draft/DAN.preview.usfm` (built by `propose` from the draft, the approved spelling rules, and the merged calls in
`data/decisions/Dan.layout.tsv` and `Dan.forms.tsv`) as a reader of the finished edition would, against the BSB
(`sources/parallel/bsb/Dan.tsv`, with its layout), the Vulgate, the Hebrew (wlc) and 1738's printed text
(`text/orig/DAN.usfm`, approved: never edit it). Read first `BRIEF.md` beside this file (its conventions, and those
after r1), `STATUS.md` (the merge, the fixes), `../dan1-14-transcription.md` (every change from 1738's words the edition
makes: if it exists; otherwise `../dan1-14-transcription.md`'s fixes), the verse readers' reports for your chapters
(`r1.md`–`r9.md`), and `CLAUDE.md`, `brief.md`.

Check:
- **Words**: compare the preview's words with 1738's word by word (a script printing each verse's preview and printed
  text with the differences marked, a chapter at a time). Every difference must be an approved spelling rule
  (`data/rules/orthography.tsv`; eight -mpt-/-mps- rows were added 2026-12-06) or a fix in `../dan1-14-transcription.md`.
  Report any omission, misreading or unexplained change, any u/v or i/j the draft got wrong (as *Esajas* for 1738's
  *Esaias*, fixed: look for others like it, a *j* between vowels in a Greek or Hebrew name), and any word where 1738 may
  have been misread in phase 1: check a doubtful *f*/*ſ*, *c*/*e*, *u*/*n* word against the page image
  `sources/archive/crops/1738-page-0LLL.jpg` (leaf per verse in `data/orig/Dan.pages.tsv`), zooming with ffmpeg into
  your scratchpad (`data/witnesses/read-1738/partial/crop.py LEAF x0 y0 x1 y1 SCALE OUT.png` and `lines.py LEAF FIRST
  LAST` help). 1573 (MDZ bsb10141277, Daniel's canvases (found by the notes reader: see `notes.md` and `docs/editions.md`), hOCR cached: `python -c "from pipeline import mdz;
  print(mdz.page_text(mdz.page_words(N)))"`) is the second witness.
- **Names**: every proper name and adjective from a name in the form the settled books give it (search `text/*.usfm`;
  2 Kings 18–20 for chapters 36–39, 2 Chronicles, Daniel's names in Kings). List any name the preview spells
  otherwise, with the settled form and its count; correct macrons by a forms row, and report a spelling difference
  (not changed by you) for Claude.
- **Macrons**: every word's quantities in context (case, tense, *hīc*/*hic*, *vēnit*/*venit*, *pōpulus*/*populus*,
  *lēvis*/*levis*, *occīdo*/*occĭdo*, ablatives in *-ā* …), with `python -m pipeline latin macron WORD`. `propose`'s words
  unknown to every source (flag *unknown* in `../dan1-12-chNN.md`) need a look each. Known already: *facro* at 28:14 and *fortiemini* at 45:1 are long ſ read as f (report them, Claude corrects them in the draft and `text/orig/`); 46:22 *fūmōsa* is uncertain.
- **Layout**: prose and verse as the BSB's, verse broken only at Castellio's clause ends, stanza breaks, the headings
  (`m`, then `\q1` without `\b` in the same row); quotation marks only by the conventions in `BRIEF.md` (God's words in
  the oracles unquoted; narrative scenes and words after a verb of saying quoted), *inquit* outside the marks; capitals
  and punctuation. **Consistency across the nine readers' ranges matters most**: the same formula, refrain or kind of
  speech set the same way throughout your chapters and against the chapters before them.

Write ONLY your own files: `data/review/dan1-12-phase2/pN-layout.tsv`, `pN-forms.tsv` (the columns of the decision
files, with a header row; a layout row replaces the merged row for its verse, so copy the merged row's text from
`data/decisions/Dan.layout.tsv` and change only what you correct — the text keeps the draft's words without macrons,
with `\\q1`-style breaks as there; a forms row is `id form note`; notes start `proofread:` and end `(proofreader pN,
2026-12-09)`) and `pN.md` (a short report: what you corrected, spelling gaps that need a rule, names, what you left and
why, and anything for Nathan). Never edit the decision files, the rules, the draft, the preview or `text/`; never run
`propose`. Write as you go, a chapter or two at a time, so nothing is lost if you are stopped (say in `pN.md` the last
chapter done). Scratchpad: `C:/Users/NATHAN~1/AppData/Local/Temp/claude/s/431851955918/scratchpad/pN/`.

Three proofreaders **in parallel** (so you cannot read each other's reports; read the verse readers' `r1.md`–`r3.md`): consistency across ranges
is for Claude to check afterwards, so say what convention you applied. Daniel's specifics: 3:23 is Castellio's whole Greek insertion in one four-part row
(prose, the prayer as verse, narrative prose, the song as verse), proofread it as a whole; chapters 10–11 were renumbered to the KJV after r3 wrote
(`versify-1011.md`; r3's rows re-keyed: check each moved verse's marks, quotation marks and the reopened quotation at 11:1); the angel's speech runs 10:11–12:4
across chapter breaks; 5:13 and 5:16 are flagged by `propose` (speech closing); 7:5, 7:17, 7:23 and 10:21 / 11:45 are flagged too. Settled books to compare names
with: Ezekiel, Isaiah, Jeremiah, Ezra, Nehemiah, Esther, 2 Kings, 2 Chronicles. Dates on notes: 2026-12-09. The preview's `\mt1 Daniel` title and the
`\mt` handling are Claude's (leave them). Scratchpad as in your prompt.

| id | chapters |
|---|---|
| p1 | 1–4 |
| p2 | 5–8 |
| p3 | 9–12 |
