# 1 Maccabees, phase 2: the notes reader's brief (2026-12-16)

Repo: `/home/njanders/Documents/code/biblia-castellionis` (Linux; scratch in `/tmp/claude-1000/s/822277085479/scratchpad/notes/`).
**Follow `data/review/sir1-51-phase2/notes-brief.md` and `data/review/2esd1-16-phase2/notes-brief.md` unchanged except as below**
(their model files, decision 88's bar, the Apply-line format, what to read in 1554 and 1573, the `docs/editions.md` rule; Windows
paths there are this repo's paths here), and read the results `data/review/2esd1-16-phase2/notes.md` and
`data/review/1esd1-9-phase2/notes.md` as models.

- Book: 1 Maccabees (`1Macc`, 1738's *MACHABAEORVM LIBER I.*, 1–16, 928 verses in 1738's own numbering; decisions 90, 133). Apply
  lines against `text/draft/1MA.preview.usfm` (check them there: `python -m pipeline review check FILE --to
  text/draft/1MA.preview.usfm`). Date notes 2026-12-16.
- Leads: `data/review/1macc-notes-candidates.md` (`pipeline notes 1Macc`, if Claude has run it; else run it yourself into your
  scratch folder, not the repo), `data/review/1macc1-16-phase2/maps.md` ("For the notes search"), the phase 1 readers' notes
  (`data/review/1macc1-16-readers/reader-NN.md`) and `data/review/1macc1-16-transcription.md`.
- **The 11 footnotes** (rows of `data/witnesses/read-1738/1Macc1-16.tsv` whose text begins with `%` and a letter: 1:20 *l)*, 3:50
  *a)*, 7:1 *b)*, 7:8 *c)*, 8:5 *d)*, 8:8 *e)*, 9:15 *f)*, 9:37 *g)*, 10:30 *a)*, 12:50 *b)*, 13:54 *c)*): are they Castellio's own
  margins (look in 1573 and 1554 at the same places) or 1738's editor's? Propose as notes those that are his and pass the bar; list
  the rest with where each is found. **8:8** first: Castellio's text has *Lycaoniam, Myliada, Lydiam* for the Vulgate's and the
  Greek's India and Media, and *e)* explains it from Livy: is the reading and the note in 1554 and 1573, and is it a note for the
  edition? **10:30** *a) Hoc verbum ex Iosepho adiecimus*: which word, and is it in 1554/1573?
- **A head note** at 1:1 only if the bar is met (what 1 Maccabees is in Castellio's Bible; where 1554 and 1573 print it, under what
  title, and whether 1554's Josephus supplement, *Ezra to the Maccabees*, `docs/editions.md` line ~13, stands beside it).
- **The edited title**: propose `\mt` lines in the settled style (4 Esdras is `\mt1 Esdræ` / `\mt2 Liber Quārtus`; Samuel
  `\mt1 Samuēlis` / `\mt2 Liber Prior`), with macrons from `python -m pipeline latin macron`, and `\h`/`\toc` to match.
- Write only `data/review/1macc1-16-phase2/notes.md` and `docs/editions.md` (extend the section "1 Maccabees in 1738 (phase 1
  transcription, 2026-12-16)" with what you find in 1554 and 1573, or add one beside it). Fixes to the text are not notes: list them
  in their own section for Claude. Final message: a few lines.
