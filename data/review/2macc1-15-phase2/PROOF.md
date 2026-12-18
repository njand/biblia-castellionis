# 2 Maccabees, phase 2: the proofreaders' brief (2026-12-18)

**Read `../2esd1-16-phase2/PROOF.md` and `../sir1-51-phase2/PROOF.md` and what they point to first: everything there applies**, with
`2Macc`/`2MA`, `text/draft/2MA.preview.usfm`, `text/orig/2MA.usfm`, `data/decisions/2Macc.*`, `data/orig/2Macc.pages.tsv`,
`../2macc1-15-chNN.md`, `../2macc1-15-transcription.md`, `../2macc1-15-draft-fixes.md` (its fixes applied to `text/draft/2MA.usfm`)
in their places, and your own files `pK-layout.tsv`, `pK-forms.tsv`, `pK.md` beside this file (K your number; dates 2026-12-18).
Repo: `C:\Users\nathanjamesanderson\Documents\biblia-castellionis` (Windows; Git Bash, `export PYTHONIOENCODING=utf-8`); scratch in
your session's scratchpad. Check your rows with `python data/review/2macc1-15-phase2/merge.py --partial` (never `--write`). **Write as
you go, a chapter at a time: your quota may run out at any moment.**

| Proofreader | Chapters |
|---|---|
| p1 | 1–8 |
| p2 | 9–15 |

Specifics:
- Prose, 1738's own numbering (decisions 90, 142; 557 verses, 7:7 numbered at *Hoc pacto*; 13:2 begins *et cum eo*, 14:14 *Tum
  extranei*, as moved by draft fixes 29–30). Parallels: the Vulgate, Brenton and the WEB through `pipeline.parallel.aligned(key,
  '2Macc')` (`maps.md`). 1750 `sources/archive/1750/text.txt` (2 Maccabees about lines 147500–151300), line for line with 1738.
- The readers' calls are in `BRIEF.md`, `r1.md`–`r4.md` and `STATUS.md`. Check them in your chapters and recommend on each one they
  flag. The two letters of 1:1–2:19 are unquoted, each salutation opening its letter (r1); the Roman and royal letters of chapter 11 as
  r3 set them. Make the names one form per person across the whole book: `names-forms.tsv` holds Claude's calls (Castellio's spelling
  kept per book: *Cælē-*/*Cœlēsyria*, *Chasleu*/*Casleu*, *Sennacherib-*, *Berrœam*, 12:24 *Sōsitheō*; *Nīcānor*, *Nīcānoris*;
  *Eupator*, *Eupatoris*; *Māchabæus*). List any clash with your recommendation.
- Decision 141 (`brief.md`, Macrons): final -i short in *mihi, tibi, sibi, ubi, ibi, nisi, quasi, cui, sīcuti* and *utinam,
  utique …*; long in *utī, velutī, ibīdem, ibīque, ubīque*. And the audit's second pass (`docs/audit-plan.md` §6): check every *hoc*
  / *hōc*, *hic* / *hīc*, *venit* / *vēnit* (and *fugit, legit, emit, comedit, occidit, cecidit* with their compounds), fourth
  declension *-us* / *-ūs*, *solum* / *sōlum*, *latus* / *lātus*, *malum* / *mālum*, *liber* / *līber* by the sentence.
- Macrons, u/v, i/j, drop capitals (each chapter's first word), misprints the fixes missed, style rules (`docs/style-rules.md`):
  every verse. Page images: `sources/archive/crops/1738-page-1129.jpg`–`1154.jpg`. Never edit the draft: list any misprint for
  Claude with an Apply line, checked against 1750.
- Notes are decided separately (`notes.md`); the title is Claude's; 14:9's start is Claude's (`notes.md` §G 3). Edit nothing but
  your three files.

Final message: rows written, the main corrections by kind, the calls for Claude (with your recommendation), in a few lines.
