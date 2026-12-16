# 4 Esdras, phase 2: the proofreaders' brief (2026-12-16)

**Read `../sir1-51-phase2/PROOF.md` and what it points to first: everything there applies**, with `2Esd`/`2ES`,
`text/draft/2ES.preview.usfm`, `text/orig/2ES.usfm`, `data/decisions/2Esd.*`, `data/orig/2Esd.pages.tsv`, `../2esd1-16-chNN.md`,
`../2esd1-16-transcription.md`, `../2esd1-16-draft-fixes.md` (fixes 1–32, all applied to `text/draft/2ES.usfm`) in their places,
and your own files `pK-layout.tsv`, `pK-forms.tsv`, `pK.md` beside this file (K your number; dates 2026-12-16). Check your rows with
`python data/review/2esd1-16-phase2/merge.py --partial` (never `--write`). Repo:
`C:\Users\nathanjamesanderson\Documents\biblia-castellionis`; `PYTHONIOENCODING=utf-8`. Write as you go.

| Proofreader | Chapters |
|---|---|
| p1 | 1–8 |
| p2 | 9–16 |

Specifics:
- Prose, 1738's own numbering (872 verses; chapter 7 without the WEB's 7:36–105; 8:3–4 skipped by 1738's margin). Parallel: the WEB
  only, through `pipeline.parallel.aligned('web', '2Esd')` (`maps.md`). No Wikisource, no 1726; 1750 `sources/archive/1750/text.txt`
  (4 Esdras about lines 139400–143300), line for line with 1738.
- The readers' calls are in `BRIEF.md`, `r1.md`–`r5.md` and `STATUS.md`. Check them in your chapters and recommend on each one they
  flag, among them: the oracles of 1–2 and 15–16 unquoted, 2:34–41 quoted; 4:52 left open (5:1 reopens); 3:4 *Dominator* against 4:38
  *dominator* (and 12:7, 13:51); 7:40 *Sennacheribi* against the settled *Senacheribus*; 8:20's heading outside the prayer; the
  paragraphs added inside long speeches (r2, r3, r4, r5: 8:6, 8:26, 10:50, 12:22, 12:31, 13:25, 13:39, many in 16); the lion's speech
  11:38–46 one quotation; reported speech left unquoted (9:30–31, 10:14); 14:22 *sancto spiritu*; 16:42–45 and 16:58–63 kept prose.
- `claude-layout.tsv` holds 27 rows: the readers' rows with the draft fixes' words. If you change one of those verses, start from that row.
- Macrons, u/v, long ſ, drop capitals (check every chapter's first word), misprints the fixes missed, style rules: every verse.
  Page images: `sources/archive/crops/1738-page-1068.jpg`–`1096.jpg`. Never edit the draft: list any misprint for Claude with an
  Apply line, checked against 1750.
- Notes are decided separately (`notes.md`); the title is Claude's. Edit nothing but your three files.

Final message: rows written, the main corrections by kind, the calls for Claude (with your recommendation), in a few lines.
