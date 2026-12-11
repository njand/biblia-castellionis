# Tobit 1–14, phase 2: the proofreaders' brief (2026-12-10)

As the Song's proofreader (`../song1-8-phase2/PROOF.md`, `p1.md`) and Ecclesiastes' (`../eccl1-12-phase2/PROOF.md`,
`p1.md`); Nehemiah's and 2 Chronicles' found preview forms copied from slips in settled books, so don't trust a settled
form blindly. Repo (Windows; Git Bash or PowerShell; set `PYTHONIOENCODING=utf-8`):
`C:\Users\nathanjamesanderson\Documents\biblia-castellionis`. Read **every verse of your chapters in the preview**
`text/draft/TOB.preview.usfm` (built by `propose` from the draft, the approved spelling rules, and the merged calls in
`data/decisions/Tob.layout.tsv` and `Tob.forms.tsv`) as a reader of the finished edition would, against the Vulgate and the Greek
(`sources/parallel/<vulgate|lxx|web>/Tob.tsv`, under 1738's ids by `pipeline.parallel.aligned(key, 'Tob')`) and 1738's printed text
(`text/orig/TOB.usfm`, approved: never edit it). Read first `BRIEF.md` beside this file (its conventions, and those
after r1), `../tob1-14-transcription.md` (every change from 1738's words the edition
makes: if it exists; otherwise `../tob1-14-transcription.md`'s fixes), the verse readers' reports for your chapters
(`r1.md` and the others beside this file), and `CLAUDE.md`, `brief.md`.

Check:
- **Words**: compare the preview's words with 1738's word by word (a script printing each verse's preview and printed
  text with the differences marked, a chapter at a time). Every difference must be an approved spelling rule
  (`data/rules/orthography.tsv`; eight -mpt-/-mps- rows were added 2026-12-06) or a fix in `../tob1-14-transcription.md`.
  Report any omission, misreading or unexplained change, any u/v or i/j the draft got wrong (as *Esajas* for 1738's
  *Esaias*, fixed: look for others like it, a *j* between vowels in a Greek or Hebrew name), and any word where 1738 may
  have been misread in phase 1: check a doubtful *f*/*ſ*, *c*/*e*, *u*/*n* word against the page image
  `sources/archive/crops/1738-page-0LLL.jpg` (leaf per verse in `data/orig/Tob.pages.tsv`), zooming with ffmpeg into
  your scratchpad (`data/witnesses/read-1738/partial/crop.py LEAF x0 y0 x1 y1 SCALE OUT.png` and `lines.py LEAF FIRST
  LAST` help). 1573 (MDZ bsb10141277, Tobit's canvases (the notes reader's `notes.md` and `docs/editions.md` give the canvases), hOCR cached: `python -c "from pipeline import mdz;
  print(mdz.page_text(mdz.page_words(N)))"`) is the second witness.
- **Names**: every proper name and adjective from a name in the form the settled books give it (search `text/*.usfm`;
  Hosea, Isaiah, 2 Kings, 2 Chronicles). List any name the preview spells
  otherwise, with the settled form and its count; correct macrons by a forms row, and report a spelling difference
  (not changed by you) for Claude.
- **Macrons**: every word's quantities in context (case, tense, *hīc*/*hic*, *vēnit*/*venit*, *pōpulus*/*populus*,
  *lēvis*/*levis*, *occīdo*/*occĭdo*, ablatives in *-ā* …), with `python -m pipeline latin macron WORD`. `propose`'s words
  unknown to every source (flag *unknown* in `../tob1-14-chNN.md`) need a look each. Report any f/ſ misreading (Claude corrects them in the draft and `text/orig/`) and any 1738 misprint (Claude reads the word meant in the edited text, as Hosea's `../hos-draft-fixes.md`).
- **Layout**: prose with paragraphs by the sense and Castellio's own breaks (1738's indents; decision 91), verse only for
  Tobit's hymn in chapter 13 (13:2–23), 1:0 a `\d` heading; quotation marks only by the conventions in `BRIEF.md` and
  `STATUS.md` (Tobit's narration unquoted; speech after a verb of saying quoted; prayers prose inside their marks), *inquit* outside the marks; capitals
  and punctuation. **Consistency across the three readers' ranges matters most**: the same formula, refrain or kind of
  speech set the same way throughout your chapters and against the chapters before them.

Write ONLY your own files: `data/review/tob1-14-phase2/pN-layout.tsv`, `pN-forms.tsv` (the columns of the decision
files, with a header row; a layout row replaces the merged row for its verse, so copy the merged row's text from
`data/decisions/Tob.layout.tsv` and change only what you correct — the text keeps the draft's words without macrons,
with `\\q1`-style breaks as there; a forms row is `id form note`; notes start `proofread:` and end `(proofreader pN,
2026-12-09)`) and `pN.md` (a short report: what you corrected, spelling gaps that need a rule, names, what you left and
why, and anything for Nathan). Never edit the decision files, the rules, the draft, the preview or `text/`; never run
`propose`. Write as you go, a chapter or two at a time, so nothing is lost if you are stopped (say in `pN.md` the last
chapter done). Scratchpad: `C:/Users/NATHAN~1/AppData/Local/Temp/claude/s/822898874937/scratchpad/pN/`.

One proofreader (read the verse readers' reports; consistency across ranges is for Claude to check afterwards, so say what convention you applied). Tobit's specifics: **1738's own numbering** (decision 90; no KJV, no BSB, no Hebrew); `STATUS.md` beside this file holds every decision and Claude's calls on the readers' questions (read it first). `../tob1-14-draft-fixes.md` §1–6 are applied: Castellio's *G.*/*L.*/*H.* marks dropped (decision 92; check none is left, and that no word went with them), the 13:6 remark taken out (a note gives it), and the slips *fuisset*, *pacatiores*, *cujusdam*, *Nathanem*, *salvi*, *Ēsaraddōn*, *beneficentia*, *inductus*. His long parentheses stay (decision 93). Wikisource and 1750 both have Tobit (Wikisource omits 1:0, 7:3's phrase and the 13:6 remark). Three verse readers (r1 1–5 with 1:0 as `\d`, r2 6–10, r3 11–14 with chapter 13's hymn as verse): **check that their conventions agree** (speech quoted with *inquit* outside, Tobit's first-person narration 1:1–3:6 unquoted, `\qt` for scripture quoted by formula, no comma after a sentence-opening connective, decision 91's style rules), and the names' one form (*Tōbæus*, *Tōbīās*, *Ragūēl*, *Raphaēl*, *Gabēl*, *Edna*, *Ēsaraddōn*, *Sara* unmarked with *Sarā* ablative); the *mē cum* exceptions at 1:23 and 3:13 (`data/rules/exceptions.tsv`). Notes are decided separately (`notes.md`, accepted); leave them. The preview's `\mt1` title is Claude's (leave it). Dates on notes: 2026-12-10.

| id | chapters |
|---|---|
| p1 | all |
