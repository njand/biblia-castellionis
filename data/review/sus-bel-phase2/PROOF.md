# Susanna and Bel, phase 2: the proofreader's brief (2026-12-14)

**Read `../epjer-bar-phase2/PROOF.md` and `../sir1-51-phase2/PROOF.md` and what they point to first: everything there applies**,
with `Sus`/`Bel`, `text/draft/SUS.preview.usfm` / `BEL.preview.usfm`, `text/orig/SUS.usfm` / `BEL.usfm`, `data/decisions/Sus.*` /
`Bel.*`, `data/orig/Sus.pages.tsv` / `Bel.pages.tsv`, `../sus1-1-ch01.md`, `../bel1-1-ch01.md`, `../dan1-14-transcription.md`,
`../sus-bel-split.md` and `../sus-bel-draft-fixes.md` (applied) in their places, and your own files `p1-layout.tsv`,
`p1-forms.tsv`, `p1.md` beside this file (scratch outside the repo; dates 2026-12-14). Check your rows with `python
data/review/sus-bel-phase2/merge.py --partial` (never `--write`). Repo: `C:\Users\nathanjamesanderson\Documents\biblia-castellionis`;
`PYTHONIOENCODING=utf-8`. Write as you go.

Specifics:
- Nathan, 2026-12-14: Susanna (1–64) and Bel and the Dragon (1–39) are books of their own, though 1738 prints them as Daniel 13 and
  14 (leaves 1018–1021); 1738's own numbering (decision 90). Prose. Parallels through `pipeline.parallel.aligned(key, 'Sus' | 'Bel')`
  once `maps.md` here exists (the maps reader runs beside you; until then read `sources/parallel/vulgate/Dan.tsv` chapters 13–14,
  `sources/parallel/lxx/Sus.tsv`, `Bel.tsv`, `sources/parallel/web/Sus.tsv`, `Bel.tsv` directly). No Wikisource; 1750 `sources/archive/1750/text.txt`.
- The layout and forms rows are Daniel's reader r4's (2026-12-09; `../dan1-12-phase2/r4.md`), copied as `r1-*.tsv` (Susanna) and
  `r2-*.tsv` (Bel); **no proofreader has read these chapters yet**. Check every call: paragraphs, the quotations (the elders' words,
  Susanna's cry, Daniel's questioning, the king and Daniel in Bel), capitals, punctuation.
- Macrons, u/v, long ſ, drop capitals (each book's first word), misprints, style rules: every verse. **Known already**: the
  preview has *Susannā* seven times; the nominative is *Susanna* (check each case in context: ablative only where it is one).
  Page images `sources/archive/crops/1738-page-1018.jpg`–`1021.jpg` (fetch any missing with `pipeline.archive.page_image('1738', leaf)`).
- Notes are decided separately (`notes.md`); titles are Claude's. Edit nothing but your three files.

Final message: rows written, the main corrections by kind, the calls for Claude (with your recommendation), in a few lines.
