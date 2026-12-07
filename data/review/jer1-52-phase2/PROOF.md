# Jeremiah 1–52, phase 2: the proofreaders' brief (2026-12-07)

As the Song's proofreader (`../song1-8-phase2/PROOF.md`, `p1.md`) and Ecclesiastes' (`../eccl1-12-phase2/PROOF.md`,
`p1.md`); Nehemiah's and 2 Chronicles' found preview forms copied from slips in settled books, so don't trust a settled
form blindly. Repo (Windows; Git Bash or PowerShell; set `PYTHONIOENCODING=utf-8`):
`C:\Users\nathanjamesanderson\Documents\biblia-castellionis`. Read **every verse of your chapters in the preview**
`text/draft/JER.preview.usfm` (built by `propose` from the draft, the approved spelling rules, and the merged calls in
`data/decisions/Jer.layout.tsv` and `Jer.forms.tsv`) as a reader of the finished edition would, against the BSB
(`sources/parallel/bsb/Jer.tsv`, with its layout), the Vulgate, the Hebrew (wlc) and 1738's printed text
(`text/orig/JER.usfm`, approved: never edit it). Read first `BRIEF.md` beside this file (its conventions, and those
after r1), `STATUS.md` (the merge, the fixes), `../jer1-52-draft-fixes.md` (every change from 1738's words the edition
makes: §1 slips, §5 1573's readings, §6 58:4 *cædendum*, §7 *Ēsaraddōn*), the verse readers' reports for your chapters
(`r1.md`–`r9.md`), and `CLAUDE.md`, `brief.md`.

Check:
- **Words**: compare the preview's words with 1738's word by word (a script printing each verse's preview and printed
  text with the differences marked, a chapter at a time). Every difference must be an approved spelling rule
  (`data/rules/orthography.tsv`; eight -mpt-/-mps- rows were added 2026-12-06) or a fix in `../jer1-52-draft-fixes.md`.
  Report any omission, misreading or unexplained change, any u/v or i/j the draft got wrong (as *Esajas* for 1738's
  *Esaias*, fixed: look for others like it, a *j* between vowels in a Greek or Hebrew name), and any word where 1738 may
  have been misread in phase 1: check a doubtful *f*/*ſ*, *c*/*e*, *u*/*n* word against the page image
  `sources/archive/crops/1738-page-0LLL.jpg` (leaf per verse in `data/orig/Jer.pages.tsv`), zooming with ffmpeg into
  your scratchpad (`data/witnesses/read-1738/partial/crop.py LEAF x0 y0 x1 y1 SCALE OUT.png` and `lines.py LEAF FIRST
  LAST` help). 1573 (MDZ bsb10141277, Jeremiah on canvases 519–553, hOCR cached: `python -c "from pipeline import mdz;
  print(mdz.page_text(mdz.page_words(N)))"`) is the second witness.
- **Names**: every proper name and adjective from a name in the form the settled books give it (search `text/*.usfm`;
  2 Kings 18–20 for chapters 36–39, 2 Chronicles, Jeremiah's names in Kings). List any name the preview spells
  otherwise, with the settled form and its count; correct macrons by a forms row, and report a spelling difference
  (not changed by you) for Claude.
- **Macrons**: every word's quantities in context (case, tense, *hīc*/*hic*, *vēnit*/*venit*, *pōpulus*/*populus*,
  *lēvis*/*levis*, *occīdo*/*occĭdo*, ablatives in *-ā* …), with `python -m pipeline latin macron WORD`. `propose`'s words
  unknown to every source (flag *unknown* in `../jer1-52-chNN.md`) need a look each. Known already: 29:14
  *prudentumque* beside *prūdentia*, 15:9 *Dimonis* without macrons.
- **Layout**: prose and verse as the BSB's, verse broken only at Castellio's clause ends, stanza breaks, the headings
  (`m`, then `\q1` without `\b` in the same row); quotation marks only by the conventions in `BRIEF.md` (God's words in
  the oracles unquoted; narrative scenes and words after a verb of saying quoted), *inquit* outside the marks; capitals
  and punctuation. **Consistency across the nine readers' ranges matters most**: the same formula, refrain or kind of
  speech set the same way throughout your chapters and against the chapters before them.

Write ONLY your own files: `data/review/jer1-52-phase2/pN-layout.tsv`, `pN-forms.tsv` (the columns of the decision
files, with a header row; a layout row replaces the merged row for its verse, so copy the merged row's text from
`data/decisions/Jer.layout.tsv` and change only what you correct — the text keeps the draft's words without macrons,
with `\\q1`-style breaks as there; a forms row is `id form note`; notes start `proofread:` and end `(proofreader pN,
2026-12-07)`) and `pN.md` (a short report: what you corrected, spelling gaps that need a rule, names, what you left and
why, and anything for Nathan). Never edit the decision files, the rules, the draft, the preview or `text/`; never run
`propose`. Write as you go, a chapter or two at a time, so nothing is lost if you are stopped (say in `pN.md` the last
chapter done). Scratchpad: `C:/Users/NATHAN~1/AppData/Local/Temp/claude/s/806811022658/scratchpad/pN/`.

Four proofreaders, one at a time; each reads the reports of those before it. Jeremiah is long (1,362 verses): the
settled books to compare names with are 2 Kings 24–25 and 2 Chronicles 36 (chapter 52 and the narrative of 37–44), and
Isaiah (the parallel oracles); 39:1-2 and 41:13-14 are ranges. Also read `STATUS.md`'s last paragraph (the merge) and
`notes.md` for the notes proposed (do not apply them: they go in at settling).

| id | chapters |
|---|---|
| p1 | 1–14 |
| p2 | 15–28 |
| p3 | 29–42 |
| p4 | 43–52 |

Final message: rows written, and the calls you want Claude to see (in a few lines).
