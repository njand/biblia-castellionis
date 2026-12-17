# 2 Maccabees, phase 2: the notes reader's brief (2026-12-17)

Repo: `C:\Users\nathanjamesanderson\Documents\biblia-castellionis`. **Follow `data/review/sir1-51-phase2/notes-brief.md`
unchanged except as below** (its model files, decision 88's bar, the Apply-line format, what to read in 1554 and 1573, the
`docs/editions.md` rule), and read the results `data/review/2esd1-16-phase2/notes.md`, `data/review/1esd1-9-phase2/notes.md` and
`data/review/epjer-bar-phase2/notes.md` as models.

- Book: 2 Maccabees (`2Macc`, USFM `2MA`, 1738's *MACHABAEORVM LIBER II.*, 1–15, 557 verses in 1738's own numbering, 558 in the
  edited draft, which numbers 7:7; decisions 90, 142). Apply lines against `text/draft/2MA.preview.usfm` (check them there:
  `python -m pipeline review check FILE --to text/draft/2MA.preview.usfm`). Date notes 2026-12-17.
- **Do not open or touch any 1 Maccabees file** (`1Macc`, `1MA`, `1macc*`): that book is being worked on elsewhere. For the head
  note you may read 1554's and 1573's pages for 1 Maccabees only to see where the two books stand and how they are titled.
- Leads: `data/review/2macc-notes-candidates.md` (empty: no Hebrew, no BSB, no WEB notes), `data/review/2macc1-15-phase2/maps.md`
  (where 1738's numbering differs from the Vulgate's, Brenton's and the WEB's), the readers' reports `r1.md`–`r4.md` in the same
  folder ("Readings kept as printed" and the open questions), the phase 1 readers' notes (`data/review/2macc1-15-readers/`), and
  `data/review/2macc1-15-transcription.md`.
- **The three footnotes** (rows of `data/witnesses/read-1738/2Macc1-15.tsv` whose text begins with `% a)` / `% b)`): *a) Latinus
  habet Antiochenum.* (leaf 1137, ch. 4), *b) suspicans ex pronuntiatione matris, (nam ipse hebraice nesciebat,) eam sibi
  maledicere.* (leaf 1140, 7:24), *a) Latinus quatuordecim.* (leaf 1149, ch. 13). Are they Castellio's own margins (look in 1573 and
  1554 at the same places) or 1738's editor's? Propose as notes those that are his and pass the bar, as Sirach's 45:31 margin was;
  list the rest with where each is found.
- **7:7**: 1738's margin has no 7 (its 7:6 runs on to 7:8); the edited draft numbers 7:7 at *Hoc pacto quum primus occubuisset*, as
  1750 does (`2macc1-15-draft-fixes.md` item 1). Say what 1554 and 1573 number there; whether a note is wanted (4 Esdras 8:3–4 is
  the precedent: see its notes.md).
- **Readings against the Greek** kept as printed (the readers list them): the day numbers 10:35, 11:33, 12:1 (*vicesima quinta*
  against the Greek's fifteenth), 12:29 *stadia sexaginta* (Greek 600), 12:36 *Gorgianis* (Greek Esdris), 8:8 etc. Decide by
  decision 88's bar which, if any, deserve a note; check 1573 for each before calling it Castellio's.
- **12:24 *Sositheo***: 1738 and 1750 print it for the Dositheus of 12:19 and 12:35 (Greek Δοσίθεον). Read 1573 (and 1554 if
  found): if Castellio printed *Dositheo*, 1738's *S* is a misprint to fix in the edited draft (list it for Claude, not as a note).
- **The date in 12:1** and **11:38 / 12:1** (the Vulgate's 11:38 opens 12:1 in some texts: maps.md).
- **The head note**: what 2 Maccabees is in Castellio's Bible (where 1554 and 1573 print it and under what title; whether he says
  anything about it; 1738's place for it, leaves 1129–1154, the last book of its Old Testament). Propose a head note at 1:1 only if
  the bar is met.
- **The edited title**: propose `\mt` lines in the settled style (3 and 4 Esdras are `\mt1 Esdræ` / `\mt2 Liber Tertius`/`Quārtus`),
  with macrons from `python -m pipeline latin macron`.
- Write only `data/review/2macc1-15-phase2/notes.md` and `docs/editions.md` (a section "2 Maccabees in 1554, 1573 and 1738", beside
  the 4 Esdras one). Fixes to the text are not notes: list them in their own section for Claude. Final message: a few lines.
