# Proverbs, phase 1: moving 1738's verses to the KJV's numbering (brief for each aligner)

Repo: `/home/njanders/Documents/code/biblia-castellionis`. Aligners run one after another, each on
a range of chapters, adding to one edits file. Read first: `pipeline/versify.py`'s docstring (the ops: `split`,
`merge`, `chapter`, `opens`, `range`, `absent`), and the first 40 rows of `data/versification/2Chr1-36.draft.edits.tsv`
(done the same way: copy the style of their notes exactly; skim further for `chapter` and `opens` rows).

## What you have

- `text/draft/PRO.usfm`: the draft, in **1738's own numbering** (its margin numbers), modern spelling (*Jovam*,
  *ejus*). Do not edit it.
- `text/orig/draft/PRO.usfm`: the printed text, same numbering, 1738's spelling (*Iouam*, *eius*, u for v; misprints
  kept). Do not edit it.
- KJV `sources/parallel/kjv/Prov.tsv`, BSB `sources/parallel/bsb/Prov.tsv`, Hebrew `sources/parallel/wlc/Prov.tsv`,
  Vulgate `sources/parallel/vulgate/Prov.tsv`; KJV verse counts `data/versification/kjv.tsv`; Brenton's Greek
  Septuagint `sources/parallel/lxx/Prov.tsv` (for the additions). No Wikisource for Proverbs.
- The readers' notes `data/review/prov1-31-readers/reader-NN.md` (each has a section on its verse numbers, most a
  table against the KJV) say where 1738 divides differently. Some readers placed a verse start by the sense a line
  away from the margin numeral; the KJV's starts decide here, not the readers' placements.

## The task

Make every chapter of your range carry the KJV's verses, by moving only verse markers (never a word): **split** where
a KJV verse begins inside one of 1738's verses (anchor: the first words of the KJV verse, as `draft form|printed form`
whenever the two spellings differ, each unique within that verse); **merge** where 1738 begins a verse the KJV does
not; `opens`/`chapter` for chapter breaks; `absent` only where a KJV verse has no Latin at all (its sense folded into a
neighbour). Where one Latin sentence runs across two KJV verses, split where the second's words begin if they stand
clear; otherwise leave Castellio's division and say so. Lead-in clauses (*inquit*, *respondit*) stay with the verse
before. `at` is always the verse id in **1738's numbering** (the draft as it stands); a split's follow-on uses
`+split` as in 2 Chronicles' file. Proverbs is poetry, but each proverb is mostly one verse; find each KJV verse's first words in the Latin by the sense
(the BSB and the Hebrew help).

Each row: `op	at	anchor	status	note`, the note quoting the KJV words that place it and the Latin (*italic*), ending
`(Claude, 2026-12-02, decision 30's standing rule)`. Status is `approved` (decision 30).

**Append** your rows, in book order, to `data/versification/Prov.draft.edits.tsv` (the file `versify --draft` reads;
it is renamed `Prov1-31.draft.edits.tsv` once applied, as 2 Chronicles' was). Create it with the header
`op	at	anchor	status	note` if it does not exist; keep the rows already there from earlier aligners. Test:

    python -m pipeline versify Prov --draft --to <your scratch copy of text/draft/PRO.usfm>
    python -m pipeline versify Prov --draft --to <your scratch copy of text/orig/draft/PRO.usfm>

(copy each file to your scratch folder `/tmp/claude-1000/prov-align-N/` first; `--to`
rewrites the copy). Both must report the same words; the KJV verse-count problems must be gone for every chapter in
your range (later chapters will still fail: ignore them). Then read your range in the renumbered copy against the KJV
verse by verse: every verse's Latin must say what its KJV verse says. Do not run `--apply`; do not edit any other repo
file. Be economical: read the chapters as text with a script (verse by verse beside the KJV), not one tool call per
verse.

Write your report to `data/review/prov1-31-readers/align-N.md` (the edits by op, the chapters that now match, the
judgment calls: sentences split across verses or left as Castellio divides, any `absent`, `chapter` or `opens`).
Save the edits file after each chapter you finish, so nothing is lost if the session stops. Final message: the same,
in a few lines.

## Proverbs: what the readers found (verify, don't trust)

1738's verse counts against the KJV's (chapter: 1738/KJV): 1: 32/33; 4: 29/27; 6: 40/35; 7: 26/27; 9: 20/18; 17:
29/28; 23: 36/35; 24: 37/34; 25: 30/28; 26: 27/28; 27: 29/27; 30: 31/33; 31: 30/31. Equal counts may hide different
divisions (22 has an addition numbered in, so something else is joined): check **every** chapter, not only these.
The readers' notes `reader-01.md` … `reader-08.md` give tables; some readers placed a verse start by the sense a line
away from the margin numeral.

**Castellio's Greek additions.** Castellio translated the Septuagint's (and the Vulgate's) additions to Proverbs and
set them in the text, often between his marks *G.* or *G. L.* … *H.* (kept in the printed text), and 1738 numbers
them as verses of their own: the readers found 4:28–29 (after KJV 4:27), 6:9–12 and 16 (as 1738 numbers them), 9's
two extra verses, 17:17, 22:10, 23:31, 24:23–26 (LXX 24:22a–e), 25's, 27's. Nathan's rule for Esther (2026-11-28,
option (a)): **each addition stays where Castellio set it, inside the KJV verse it follows** (a `merge` into the
verse before; never `absent`, never a new verse number). Where an addition stands before the first KJV words of a
verse rather than after the last of the one before, say so and keep it with the verse it follows. List every
addition in your report (1738's verse, its first and last words, its marks, the KJV verse it now sits in, and the
Septuagint verse it renders where you can tell from Brenton's Greek `sources/parallel/lxx/Prov.tsv`).

**Headings inside the text.** 25:1 (the Hezekiah collection's title, its own paragraph), 30:1 (*Dicta Aguris …*), 31:1 (*Dicta
Lamuelis …*) are set as lines of their own; they are the KJV's verse 1 of each chapter. 24:23 *Hæc quoque sunt
sapientum.* is an indented unnumbered line ending 1738's 24:26: it is the KJV's 24:23a, so the KJV's 24:23 begins at
it.

## Ranges (one after another, appending to the same edits file)

| Aligner | Chapters (KJV) |
|---|---|
| 1 | 1–15 |
| 2 | 16–31 |
