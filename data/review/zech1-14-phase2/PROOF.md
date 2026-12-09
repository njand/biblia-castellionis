# Zechariah 1–14, phase 2: the proofreaders' brief (2026-12-09)

As the Song's proofreader (`../song1-8-phase2/PROOF.md`, `p1.md`) and Ecclesiastes' (`../eccl1-12-phase2/PROOF.md`,
`p1.md`); Nehemiah's and 2 Chronicles' found preview forms copied from slips in settled books, so don't trust a settled
form blindly. Repo (Windows; Git Bash or PowerShell; set `PYTHONIOENCODING=utf-8`):
`C:\Users\nathanjamesanderson\Documents\biblia-castellionis`. Read **every verse of your chapters in the preview**
`text/draft/ZEC.preview.usfm` (built by `propose` from the draft, the approved spelling rules, and the merged calls in
`data/decisions/Zech.layout.tsv` and `Zech.forms.tsv`) as a reader of the finished edition would, against the BSB
(`sources/parallel/bsb/Zech.tsv`, with its layout), the Vulgate, the Hebrew (wlc) and 1738's printed text
(`text/orig/ZEC.usfm`, approved: never edit it). Read first `BRIEF.md` beside this file (its conventions, and those
after r1), `../zech1-14-transcription.md` (every change from 1738's words the edition
makes: if it exists; otherwise `../zech1-14-transcription.md`'s fixes), the verse readers' reports for your chapters
(`r1.md` and the others beside this file), and `CLAUDE.md`, `brief.md`.

Check:
- **Words**: compare the preview's words with 1738's word by word (a script printing each verse's preview and printed
  text with the differences marked, a chapter at a time). Every difference must be an approved spelling rule
  (`data/rules/orthography.tsv`; eight -mpt-/-mps- rows were added 2026-12-06) or a fix in `../zech1-14-transcription.md`.
  Report any omission, misreading or unexplained change, any u/v or i/j the draft got wrong (as *Esajas* for 1738's
  *Esaias*, fixed: look for others like it, a *j* between vowels in a Greek or Hebrew name), and any word where 1738 may
  have been misread in phase 1: check a doubtful *f*/*ſ*, *c*/*e*, *u*/*n* word against the page image
  `sources/archive/crops/1738-page-0LLL.jpg` (leaf per verse in `data/orig/Zech.pages.tsv`), zooming with ffmpeg into
  your scratchpad (`data/witnesses/read-1738/partial/crop.py LEAF x0 y0 x1 y1 SCALE OUT.png` and `lines.py LEAF FIRST
  LAST` help). 1573 (MDZ bsb10141277, Zechariah's canvases (the notes reader's `notes.md` and `docs/editions.md` give the canvases), hOCR cached: `python -c "from pipeline import mdz;
  print(mdz.page_text(mdz.page_words(N)))"`) is the second witness.
- **Names**: every proper name and adjective from a name in the form the settled books give it (search `text/*.usfm`;
  Hosea, Isaiah, 2 Kings, 2 Chronicles). List any name the preview spells
  otherwise, with the settled form and its count; correct macrons by a forms row, and report a spelling difference
  (not changed by you) for Claude.
- **Macrons**: every word's quantities in context (case, tense, *hīc*/*hic*, *vēnit*/*venit*, *pōpulus*/*populus*,
  *lēvis*/*levis*, *occīdo*/*occĭdo*, ablatives in *-ā* …), with `python -m pipeline latin macron WORD`. `propose`'s words
  unknown to every source (flag *unknown* in `../zech1-14-chNN.md`) need a look each. Report any f/ſ misreading (Claude corrects them in the draft and `text/orig/`) and any 1738 misprint (Claude reads the word meant in the edited text, as Hosea's `../hos-draft-fixes.md`).
- **Layout**: prose and verse as the BSB's, verse broken only at Castellio's clause ends, stanza breaks, the headings
  (`m`, then `\q1` without `\b` in the same row); quotation marks only by the conventions in `BRIEF.md` (God's words in
  the oracles unquoted; narrative scenes and words after a verb of saying quoted), *inquit* outside the marks; capitals
  and punctuation. **Consistency across the three readers' ranges matters most**: the same formula, refrain or kind of
  speech set the same way throughout your chapters and against the chapters before them.

Write ONLY your own files: `data/review/zech1-14-phase2/pN-layout.tsv`, `pN-forms.tsv` (the columns of the decision
files, with a header row; a layout row replaces the merged row for its verse, so copy the merged row's text from
`data/decisions/Zech.layout.tsv` and change only what you correct — the text keeps the draft's words without macrons,
with `\\q1`-style breaks as there; a forms row is `id form note`; notes start `proofread:` and end `(proofreader pN,
2026-12-09)`) and `pN.md` (a short report: what you corrected, spelling gaps that need a rule, names, what you left and
why, and anything for Nathan). Never edit the decision files, the rules, the draft, the preview or `text/`; never run
`propose`. Write as you go, a chapter or two at a time, so nothing is lost if you are stopped (say in `pN.md` the last
chapter done). Scratchpad: `C:/Users/NATHAN~1/AppData/Local/Temp/claude/s/448361234641/scratchpad/pN/`.

One proofreader (read the verse readers' reports; consistency across ranges is for Claude to check afterwards, so say what convention you applied). Zechariah's specifics: the draft is versified (`data/versification/Zech.draft.edits.tsv`: chapter 13, from 1738's eleven verses to the KJV's nine); `../zech-draft-fixes.md` items 1–7 are applied (9:1 the parenthesis, 9:13 *natos*, 13:4 *induent*, 13:7 *dispergentur*, 14:16 *quicumque*, 1:15 *adjuvere*, 3:1 *Ostendit*); 2:8 *dispoliārunt* comes from the rule *disspoli* → *dispoli* (`../dispolio-spelling.md`). Wikisource has no Zechariah: 1738's words rest on the readers and 1750; read doubtful words on the page. Three verse readers (r1 1–6, r2 7–11, r3 12–14): **check that their conventions agree** across the ranges (r1.md–r3.md state them): the visions' dialogue quoted with *inquit* outside, oracles to be proclaimed nested ‘…’, 7–8 as Haggai, 9–11 and 13:7–9 verse, 12, 14 and 13:1–6 prose (the BSB's), headings 9:1 and 12:1 `m`. Every ablative *Jōvā* after *ā/ab* marked (the preview missed several; `final-forms.tsv` added four); forms ids `#N` only for a word repeated in the verse. Look for more draft slips from the u/v and i/j step (*adivvere*) and split drop capitals (*O stendit*) at each chapter's start. Notes are decided separately (`notes.md`); leave them. The preview's `\mt1` title is Claude's (leave it). Dates on notes: 2026-12-10 if past midnight, else 2026-12-09.

| id | chapters |
|---|---|
| p1 | all |
