# 1 Maccabees, phase 2: the proofreaders' brief (2026-12-17)

**Read `../2esd1-16-phase2/PROOF.md` and `../sir1-51-phase2/PROOF.md` and what they point to first: everything there applies**, with
`1Macc`/`1MA`, `text/draft/1MA.preview.usfm`, `text/orig/1MA.usfm`, `data/decisions/1Macc.*`, `data/orig/1Macc.pages.tsv`,
`../1macc1-16-chNN.md`, `../1macc1-16-transcription.md`, `../1macc1-16-draft-fixes.md` (its fixes applied to `text/draft/1MA.usfm`)
in their places, and your own files `pK-layout.tsv`, `pK-forms.tsv`, `pK.md` beside this file (K your number; dates 2026-12-17).
Repo: `/home/njanders/Documents/code/biblia-castellionis` (Linux); scratch in `/tmp/claude-1000/s/822277085479/scratchpad/pK/`.
Check your rows with `python data/review/1macc1-16-phase2/merge.py --partial` (never `--write`). **Write as you go, a chapter at a
time: your quota may run out at any moment.**

| Proofreader | Chapters |
|---|---|
| p1 | 1–8 |
| p2 | 9–16 |

Specifics:
- Prose, 1738's own numbering (928 verses). Parallels: the Vulgate, Brenton and the WEB through `pipeline.parallel.aligned(key,
  '1Macc')` (`maps.md`). 1750 `sources/archive/1750/text.txt` (1 Maccabees about lines 143360–147900), line for line with 1738.
- The readers' calls are in `BRIEF.md`, `r1.md`–`r5.md` and `STATUS.md` (the letters' rule there: a letter of more than three or four
  verses its own paragraph after the frame). Check them in your chapters, recommend on each one they flag, and make the names one
  form per person across the whole book (the readers' names tables differ in places: list each clash with your recommendation).
- `claude-layout.tsv` holds rows with the draft fixes' words. If you change one of those verses, start from that row.
- Macrons, u/v, i/j, drop capitals (each chapter's first word), misprints the fixes missed, style rules (`docs/style-rules.md`):
  every verse. Page images: `sources/archive/crops/1738-page-1096.jpg`–`1129.jpg`. Never edit the draft: list any misprint for
  Claude with an Apply line, checked against 1750.
- Notes are decided separately (`notes.md`); the title is Claude's. Edit nothing but your three files.

Final message: rows written, the main corrections by kind, the calls for Claude (with your recommendation), in a few lines.
