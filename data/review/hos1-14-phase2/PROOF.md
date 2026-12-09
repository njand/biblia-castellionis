# Hosea 1–14, phase 2: the proofreaders' brief (2026-12-09)

As the Song's proofreader (`../song1-8-phase2/PROOF.md`, `p1.md`) and Ecclesiastes' (`../eccl1-12-phase2/PROOF.md`,
`p1.md`); Nehemiah's and 2 Chronicles' found preview forms copied from slips in settled books, so don't trust a settled
form blindly. Repo (Windows; Git Bash or PowerShell; set `PYTHONIOENCODING=utf-8`):
`C:\Users\nathanjamesanderson\Documents\biblia-castellionis`. Read **every verse of your chapters in the preview**
`text/draft/HOS.preview.usfm` (built by `propose` from the draft, the approved spelling rules, and the merged calls in
`data/decisions/Hos.layout.tsv` and `Hos.forms.tsv`) as a reader of the finished edition would, against the BSB
(`sources/parallel/bsb/Hos.tsv`, with its layout), the Vulgate, the Hebrew (wlc) and 1738's printed text
(`text/orig/HOS.usfm`, approved: never edit it). Read first `BRIEF.md` beside this file (its conventions, and those
after r1), `STATUS.md` (the merge, the fixes), `../hos1-14-transcription.md` (every change from 1738's words the edition
makes: if it exists; otherwise `../hos1-14-transcription.md`'s fixes), the verse readers' reports for your chapters
(`r1.md`–`r3.md`), and `CLAUDE.md`, `brief.md`.

Check:
- **Words**: compare the preview's words with 1738's word by word (a script printing each verse's preview and printed
  text with the differences marked, a chapter at a time). Every difference must be an approved spelling rule
  (`data/rules/orthography.tsv`; eight -mpt-/-mps- rows were added 2026-12-06) or a fix in `../hos1-14-transcription.md`.
  Report any omission, misreading or unexplained change, any u/v or i/j the draft got wrong (as *Esajas* for 1738's
  *Esaias*, fixed: look for others like it, a *j* between vowels in a Greek or Hebrew name), and any word where 1738 may
  have been misread in phase 1: check a doubtful *f*/*ſ*, *c*/*e*, *u*/*n* word against the page image
  `sources/archive/crops/1738-page-0LLL.jpg` (leaf per verse in `data/orig/Hos.pages.tsv`), zooming with ffmpeg into
  your scratchpad (`data/witnesses/read-1738/partial/crop.py LEAF x0 y0 x1 y1 SCALE OUT.png` and `lines.py LEAF FIRST
  LAST` help). 1573 (MDZ bsb10141277, Hosea's canvases (r2 found 1573's canvas 615 for 5:1; the notes reader's `notes.md` and `docs/editions.md` give the others), hOCR cached: `python -c "from pipeline import mdz;
  print(mdz.page_text(mdz.page_words(N)))"`) is the second witness.
- **Names**: every proper name and adjective from a name in the form the settled books give it (search `text/*.usfm`;
  2 Kings 14–17 for Hosea's kings, Isaiah, Amos if settled). List any name the preview spells
  otherwise, with the settled form and its count; correct macrons by a forms row, and report a spelling difference
  (not changed by you) for Claude.
- **Macrons**: every word's quantities in context (case, tense, *hīc*/*hic*, *vēnit*/*venit*, *pōpulus*/*populus*,
  *lēvis*/*levis*, *occīdo*/*occĭdo*, ablatives in *-ā* …), with `python -m pipeline latin macron WORD`. `propose`'s words
  unknown to every source (flag *unknown* in `../hos1-14-chNN.md`) need a look each. Known already: 6:1 *fauciavit* (printed *fauciauit*, leaf 1024 col. 1 line 79) is probably *ſauciauit*, long ſ read as f: read it on the page; report any other f/ſ (Claude corrects them in the draft and `text/orig/`).
- **Layout**: prose and verse as the BSB's, verse broken only at Castellio's clause ends, stanza breaks, the headings
  (`m`, then `\q1` without `\b` in the same row); quotation marks only by the conventions in `BRIEF.md` (God's words in
  the oracles unquoted; narrative scenes and words after a verb of saying quoted), *inquit* outside the marks; capitals
  and punctuation. **Consistency across the three readers' ranges matters most**: the same formula, refrain or kind of
  speech set the same way throughout your chapters and against the chapters before them.

Write ONLY your own files: `data/review/hos1-14-phase2/pN-layout.tsv`, `pN-forms.tsv` (the columns of the decision
files, with a header row; a layout row replaces the merged row for its verse, so copy the merged row's text from
`data/decisions/Hos.layout.tsv` and change only what you correct — the text keeps the draft's words without macrons,
with `\\q1`-style breaks as there; a forms row is `id form note`; notes start `proofread:` and end `(proofreader pN,
2026-12-09)`) and `pN.md` (a short report: what you corrected, spelling gaps that need a rule, names, what you left and
why, and anything for Nathan). Never edit the decision files, the rules, the draft, the preview or `text/`; never run
`propose`. Write as you go, a chapter or two at a time, so nothing is lost if you are stopped (say in `pN.md` the last
chapter done). Scratchpad: `C:/Users/NATHAN~1/AppData/Local/Temp/claude/s/448361234641/scratchpad/pN/`.

Three proofreaders **in parallel** (read the verse readers' `r1.md`–`r3.md`; consistency across ranges is for Claude to check
afterwards, so say what convention you applied). Hosea's specifics: the draft is in the KJV's numbering (`data/versification/Hos.draft.edits.tsv`);
1738's chapter openings at the KJV's 5:15, 11:12 and 13:16 carry a stanza break; chapters 1 and 3 are prose with the LORD's words to Hosea quoted,
the oracles (2, 4–14) verse and unquoted except words given as spoken (the people's 6:1–3, 8:2, 10:3, 10:8, 13:2, the prayer 14:2–3; r1 quoted 2:5,
2:7, 4:18; r3 left 12:8, 13:10, 14:3's reported words unquoted): check these are consistent. Reported slips: 2:4 *na os*, 5:1 *aussa*, 4:15 *commitat*
(misprints, kept as printed), 5:5 *etIsraelita etEphraimita*, 5:9 *inIsraelitarum*, 4:8 *eorumqueculpa* (tight settings). Settled books to compare
names with: Isaiah, Jeremiah, Ezekiel, Daniel, 2 Kings, 2 Chronicles. The preview's `\mt1` title is Claude's (leave it). Dates on notes: 2026-12-09.

| id | chapters |
|---|---|
| p1 | 1–4 |
| p2 | 5–9 |
| p3 | 10–14 |
