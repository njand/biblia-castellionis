# 4 Esdras, phase 2: the notes reader's brief (2026-12-15)

Repo: `C:\Users\nathanjamesanderson\Documents\biblia-castellionis`. **Follow `data/review/sir1-51-phase2/notes-brief.md`
unchanged except as below** (its model files, decision 88's bar, the Apply-line format, what to read in 1554 and 1573, the
`docs/editions.md` rule), and read the results `data/review/epjer-bar-phase2/notes.md` and `data/review/1esd1-9-phase2/notes.md`
(3 Esdras, the nearest book) as models.

- Book: 4 Esdras (`2Esd`, 1738's *ESDRAE LIBER IIII.*, 1–16, 872 verses in 1738's own numbering; decisions 116, 119). Apply lines
  against `text/draft/2ES.preview.usfm` (check them there: `python -m pipeline review check FILE --to text/draft/2ES.preview.usfm`).
  Date notes 2026-12-15.
- Leads: `data/review/2esd-notes-candidates.md` (the WEB's 40 notes on the Syriac and Ethiopic: most are not about Castellio's
  text; keep only what passes decision 88's bar), `data/review/2esd1-16-phase2/maps.md` ("For the notes search": chapter 7's missing
  passage, 14:44's 204 books against the WEB's 94, 12:32 *ventus*, and smaller ones), the phase 1 readers' notes
  (`data/review/2esd1-16-readers/reader-NN.md`, `STATUS.md`), and `data/review/2esd1-16-transcription.md`.
- **The 34 footnotes** (rows of `data/witnesses/read-1738/2Esd1-16.tsv` whose text begins with `%`: *c) Addirim…*, *e) Malacbias
  … ad verbum est Iouæ nuntius*, *o) In vetere legitur…*, *c) imperium Romanum*, *d) duodecim Cæsares*, *k) Christus* …): are they
  Castellio's own margins (look in 1573 and 1554 at the same places) or 1738's editor's? Propose as notes those that are his and
  pass the bar, as Sirach's 45:31 margin was; list the rest with where each is found.
- **The head note**: what 4 Esdras is in Castellio's Bible (where 1554 and 1573 print it and under what title; whether he says why he
  translated it; 1738's place for it after Malachi, leaf 1068, and before 1–2 Maccabees), and the missing passage of chapter 7
  (found in 1875; 1738's 7:36–70 = the later 7:106–140). Propose a head note at 1:1 if the bar is met.
- **8:3–4**: 1738's margin skips them (its 8:2 runs on); say what 1554 and 1573 number there, and recommend whether the edited text
  numbers them (Claude puts it to Nathan).
- **The edited title**: propose `\mt` lines in the settled style (3 Esdras is `\mt1 Esdræ` / `\mt2 Liber Tertius`), with macrons from
  `python -m pipeline latin macron`.
- Write only `data/review/2esd1-16-phase2/notes.md` and `docs/editions.md` (a section "4 Esdras in 1554, 1573 and 1738", beside the
  3 Esdras one). Fixes to the text are not notes: list them in their own section for Claude. Final message: a few lines.
