# Ezra, phase 1: moving 1738's verses to the KJV's numbering (brief for each aligner)

Repo: `/home/njanders/Documents/code/biblia-castellionis`. One aligner, chapters 1–10, writing one edits file. Read first: `pipeline/versify.py`'s docstring (the ops: `split`, `merge`,
`chapter`, `opens`, `range`, `absent`), and `data/versification/2Chr1-36.draft.edits.tsv` (2 Chronicles' 244 edits, done
the same way: copy the style of their notes exactly).

## What you have

- `text/draft/EZR.usfm`: the draft, in **1738's own numbering** (its margin numbers), modern spelling (*Jovam*,
  *ejus*). Do not edit it.
- `text/orig/draft/EZR.usfm`: the printed text, same numbering, 1738's spelling (*Iouam*, *eius*; misprints kept,
  e.g. *prætora*). Do not edit it.
- KJV `sources/parallel/kjv/Ezra.tsv`, BSB `sources/parallel/bsb/Ezra.tsv`, Hebrew `sources/parallel/wlc/Ezra.tsv`,
  Vulgate `sources/parallel/vulgate/Ezra.tsv`; KJV verse counts `data/versification/kjv.tsv`.
- The readers' notes `data/review/ezra1-10-readers/reader-NN.md` (each has a section on its verse numbers, and most
  a mapping for `versify`) say where 1738 divides differently. Several readers placed a verse start by the sense a
  line above or below the margin numeral; the KJV's starts decide here, not the readers' placements.

## The task

Make every chapter of your range carry the KJV's verses, by moving only verse markers (never a word):
**split** where a KJV verse begins inside one of 1738's verses (anchor: the first words of the KJV verse, as
`draft form|printed form` whenever the two spellings differ, each unique within that verse); **merge** where
1738 begins a verse the KJV does not; `opens`/`chapter` for chapter breaks; `absent` only where a KJV verse has no
Latin at all (its sense folded into a neighbour). Where one Latin sentence runs across two KJV verses, split where
the second's words begin if they stand clear; otherwise leave Castellio's division and say so. Lead-in clauses
stay with the verse before. `at` is always the verse id in **1738's numbering** (the draft as it stands); a split's
follow-on uses `+split` as in 2 Kings' and 2 Chronicles' files.

Each row: `op	at	anchor	status	note`, the note quoting the KJV words that place it and the Latin (*italic*),
ending `(Claude, 2026-11-26, decision 30's standing rule)`. Status is `approved` (decision 30).

Write your rows, in book order, to `data/versification/Ezra.draft.edits.tsv` (header `op	at	anchor	status	note`). Test:

    python -m pipeline versify Ezra --draft --to <your scratch copy of text/draft/EZR.usfm>
    python -m pipeline versify Ezra --draft --to <your scratch copy of text/orig/draft/EZR.usfm>

(copy each file to your scratch folder under /tmp/claude-1000/ first; `--to` rewrites the copy). Both must report
the same words; the KJV verse-count problems must be gone for every chapter. Then read your range in the renumbered copy against the KJV verse by verse: every verse's Latin
must say what its KJV verse says. Do not run `--apply`; do not edit any other repo file. Be economical: read the
chapters as text with a script (verse by verse beside the KJV), not one tool call per verse.

Final message: the number of edits by op, the chapters that now match, and the judgment calls (sentence split
across verses left as Castellio divides, any `absent`, any `opens`).

## Ezra: what the readers found (verify, don't trust)

From `reader-01.md` … `reader-04.md`: ch. 2 runs one or two behind the KJV in the middle (1738's 17 holds Bezai and
Jorah, 25 Ramah and Michmas; it catches up at 58 *non potuere* and 61 *qui, ducta*), 1:8/9 divided otherwise, 3:13
holds KJV 12b–13; 1738 has no numeral at KJV 4:16 (*Igitur hoc tibi*), so 4:15–23 run one behind and rejoin at 4:24;
1738's 7:1–7 = KJV 7:1–10; in ch. 10 KJV 10:1's last clause opens 1738's 10:2, KJV 10:5's "And they sware" opens 1738's
10:6, and 1738's 10:15 runs through KJV 16a (*paruerunt exsules*). Chapter 8's division: see `reader-03.md`. Ezra's name
lists (2, 8, 10) must land each name on its KJV verse.
