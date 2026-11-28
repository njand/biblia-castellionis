# Nehemiah, phase 1: moving 1738's verses to the KJV's numbering (brief for each aligner)

Repo: `/home/njanders/Documents/code/biblia-castellionis`. One aligner, chapters 1–13, writing one edits file. Read first: `pipeline/versify.py`'s docstring (the ops: `split`, `merge`,
`chapter`, `opens`, `range`, `absent`), and `data/versification/Ezra1-10.draft.edits.tsv` (Ezra's 62 edits, and 2 Chronicles' 244 in `2Chr1-36.draft.edits.tsv`, done
the same way: copy the style of their notes exactly).

## What you have

- `text/draft/NEH.usfm`: the draft, in **1738's own numbering** (its margin numbers), modern spelling (*Jovam*,
  *ejus*). Do not edit it.
- `text/orig/draft/NEH.usfm`: the printed text, same numbering, 1738's spelling (*Iouam*, *eius*; misprints kept,
  e.g. *hostibns*, *homi minum*). Do not edit it.
- KJV `sources/parallel/kjv/Neh.tsv`, BSB `sources/parallel/bsb/Neh.tsv`, Hebrew `sources/parallel/wlc/Neh.tsv`,
  Vulgate `sources/parallel/vulgate/Neh.tsv`; KJV verse counts `data/versification/kjv.tsv`.
- The readers' notes `data/review/neh1-13-readers/reader-NN.md` (each has a section on its verse numbers, and most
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

Write your rows, in book order, to `data/versification/Neh.draft.edits.tsv` (header `op	at	anchor	status	note`). Test:

    python -m pipeline versify Neh --draft --to <your scratch copy of text/draft/NEH.usfm>
    python -m pipeline versify Neh --draft --to <your scratch copy of text/orig/draft/NEH.usfm>

(copy each file to your scratch folder under /tmp/claude-1000/ first; `--to` rewrites the copy). Both must report
the same words; the KJV verse-count problems must be gone for every chapter. Then read your range in the renumbered copy against the KJV verse by verse: every verse's Latin
must say what its KJV verse says. Do not run `--apply`; do not edit any other repo file. Be economical: read the
chapters as text with a script (verse by verse beside the KJV), not one tool call per verse.

Final message: the number of edits by op, the chapters that now match, and the judgment calls (sentence split
across verses left as Castellio divides, any `absent`, any `opens`).

## Nehemiah: what the readers found (verify, don't trust)

From `reader-01.md` … `reader-05.md`: 1738's ch. 2 begins with KJV 1:11b (*Eram autem regis prægustator.*); 2:12 and
2:18 placed a clause off the KJV's starts; 5:8, 5:9 at wide spaces a clause away; 1738's ch. 7 ends at KJV 7:73a, its
8:1 holding KJV 7:73b + 8:1; 1738's 9:6 begins at KJV 9:5b (*et tuum, o Ioua, gloriosum nomen*) and ch. 9 runs one
ahead from there; see readers 04 and 05 for chs. 10–13 (the KJV's 9:38 is the Hebrew's 10:1: check where 1738 puts
it). The lists (3, 7, 10, 11, 12) must land each name on its KJV verse.
