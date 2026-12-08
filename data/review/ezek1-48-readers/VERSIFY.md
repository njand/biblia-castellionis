# Ezekiel: versification edits (brief for each versifier)

Repo: `C:\Users\nathanjamesanderson\Documents\biblia-castellionis` (Windows; Git Bash/PowerShell; scratch files outside
the repo). **Read `data/review/jer1-52-readers/VERSIFY.md` first: it is the full brief and its rules apply unchanged**
(ops `split`, `merge`, `opens`, `chapter`, `range`, `absent`; the docstring of `pipeline/versify.py`; the models
`data/versification/Jer.draft.edits.tsv` and `Isa1-66.draft.edits.tsv`; row order; `draft|printed` anchors; status
`approved`; note ending `(Claude, 2026-12-08, decision 30's standing rule)`). Ignore its Linux path and the Jeremiah
specifics.

## What differs for Ezekiel

- Draft: `text/draft/EZK.usfm` (1738 read on the page, numbered as 1738's margin numbers it, or as the readers placed
  starts by sense). KJV `sources/parallel/kjv/Ezek.tsv`; BSB `.../bsb/Ezek.tsv`; Vulgate `.../vulgate/Ezek.tsv`;
  `data/versification/kjv.tsv` (rows `Ezek <ch> <n>`). The readers' notes: `data/review/ezek1-48-readers/reader-NN.md`
  (each lists where 1738's verses differ from the KJV's and which starts were placed by sense) and the reading leaves
  by chapter (reader 01: 1–3:21; 02: 3:22–7; 03: 8–11; 04: 11–14; 05: 14–17; 06: 16–19; 07: 19–21; 08: 21–23; 09: 23–26;
  10: 26–28; 11: 28–31; 12: 32–34:2; 13: 34–36; 14: 36–39:?; 15: 38–40; 16: 40–43; 17: 43–46; 18: 46–48:23; 19: 48:24–35).
- Draft counts that differ from the KJV (draft/KJV): 1 27/28, 4 16/17, 6 15/14, 11 20/25, 19 15/14, 20 44/49,
  21 36/32, 28 25/26, 35 14/15, 47 22/23. **Equal counts do not mean equal boundaries**: compare every verse of every
  chapter in your block with the KJV's start (the readers found shifts in many chapters).
- **Blocks** (your chapters are in your prompt). **Do not edit the repo's edits file.** Write your rows to
  `data/review/ezek1-48-readers/versify-NN.tsv` (header `op	at	anchor	status	note`; rows in chapter order, `at` the id in
  the draft's current numbering) and your notes to `versify-NN.md` (per chapter: the edits, the places unsure of, where
  the margin was seen or placed by sense). I concatenate the four blocks into `data/versification/Ezek.draft.edits.tsv`.
- **Check** with `python -W ignore data/review/ezek1-48-readers/vcheck.py versify-NN.tsv SCRATCH/EZK.usfm` (rows file,
  then a scratch output path): it refuses on a word change or an anchor not found, reports the checks, and prints the
  chapters whose verse count differs from the KJV after your edits. Every chapter of your block must match the KJV;
  problems in other blocks' chapters are theirs. Read each moved boundary in the output beside the KJV. Never run
  `--apply`; never edit `text/draft/EZK.usfm`.
- Edits at a block's chapter edge (a `chapter`/`opens` row that moves a boundary between your last chapter and the next
  block's first) belong to the block that owns the chapter the `at` verse is in; say so in the notes.

Final message: a few lines: rows written, chapters done, anything you want Claude to check.
