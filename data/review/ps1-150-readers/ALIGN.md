# Psalms, phase 1: moving 1738's verses to the KJV's numbering (brief for each aligner)

Repo (Windows): `C:\Users\nathanjamesanderson\Documents\biblia-castellionis`. Aligners run one after another, each on
a range of psalms, adding to one edits file. Read first: `pipeline/versify.py`'s docstring (the ops: `split`,
`merge`, `title`, `chapter`, `opens`, `range`, `absent`), and the first 40 rows of
`data/versification/Job1-42.draft.edits.tsv` (done the same way: copy the style of their notes exactly).

## What you have

- `text/draft/PSA.usfm`: the draft, in **1738's own numbering** (its margin numbers), modern spelling (*Jovam*,
  *ejus*). Do not edit it.
- `text/orig/draft/PSA.usfm`: the printed text, same numbering, 1738's spelling (*Iouam*, *eius*, u for v; misprints
  kept). Do not edit it.
- KJV `sources/parallel/kjv/Ps.tsv`, BSB `sources/parallel/bsb/Ps.tsv`, Hebrew `sources/parallel/wlc/Ps.tsv`
  (numbered as the Hebrew: its titles are verses), Vulgate `sources/parallel/vulgate/Ps.tsv`; KJV verse counts
  `data/versification/kjv.tsv` (the KJV gives a psalm's title no number).
- The readers' notes `data/review/ps1-150-readers/reader-NN.md` (each has a table of its psalms' verse numbers
  against the KJV) and `STATUS.md` (a line per reader with the same in short). Some readers placed a verse start by
  the sense a line away from the margin numeral; the KJV's starts decide here, not the readers' placements.

## The task

Make every psalm of your range carry the KJV's verses, **with its title as verse 0**, by moving only verse markers
(never a word).

- **Titles.** 1738 sets them three ways (the readers say which for each psalm):
  1. unnumbered: the draft has it as `\v 0` already. Nothing to do for the title.
  2. numbered 1 alone (the Hebrew's numbering: 1738's verse 2 opens with the drop capital and is the KJV's verse
     1): a `title` row at `Ps.N.1`. Its later verses are renumbered from 1 by the tool.
  3. numbered 1 together with the psalm's opening (*Dauidis cantio. Ioua me pascit …* = KJV 23:1): a `split` at the
     opening's first words (the drop-capital word), **then** a `title` row at the same `at` (the split row first:
     the `title` row changes the verse's id, so it is the last row for that verse).
  Where 1738 gives a long title two numbers (the Hebrew's 1–2, as in 51, 52, 54, 60), `merge` its verse 2 and then
  `title` its verse 1. Anything the Hebrew counts in the title that 1738 sets in the psalm (or the reverse): follow the
  KJV's verse 1 and say so.
- Inside a psalm: **split** where a KJV verse begins inside one of 1738's verses (anchor: the first words of the KJV
  verse, as `draft form|printed form` whenever the two spellings differ, each unique within that verse); **merge**
  where 1738 begins a verse the KJV does not; `absent` only where a KJV verse has no Latin at all (its sense folded
  into a neighbour). Where one Latin sentence runs across two KJV verses, split where the second's words begin if
  they stand clear; otherwise leave Castellio's division and say so. *Sela* stays with the verse it ends (as the
  KJV's *Selah*). The psalms are poetry: Castellio's sentences are often longer or shorter than the Hebrew line
  pairs; find each KJV verse's first words in the Latin by the sense (the BSB and the Hebrew help).
- **Psalm 150:6** holds, after *Halleluia*, 1738's italic notice and the Greek Psalm 151 (*Hactenus ex hebræo …
  Israelitarum ignominiam aboleui*). Leave them where they are: how to carry them is Nathan's decision.

`at` is always the verse id in **1738's numbering** (the draft as it stands); a split's follow-on uses `+split` as in
Job's file. Each row: `op	at	anchor	status	note`, the note quoting the KJV words that place it and the Latin
(*italic*), ending `(Claude, 2026-12-02, decision 30's standing rule)`. Status is `approved` (decision 30). A
psalm needing only its title moved takes one `title` row, its note short (`title numbered 1 (Hebrew); KJV 3:1 *O
Iova, quam multi*`).

**Append** your rows, in book order, to `data/versification/Ps.draft.edits.tsv` (the file `versify --draft` reads;
the header is there; keep the rows already there from earlier aligners). Test:

    python -m pipeline versify Ps --draft --to <your scratch copy of text/draft/PSA.usfm>
    python -m pipeline versify Ps --draft --to <your scratch copy of text/orig/draft/PSA.usfm>

(copy each file fresh to your scratch folder `C:\Users\NATHAN~1\AppData\Local\Temp\claude\ps-align-N\` before each
run; `--to` rewrites the copy). Both must report the same words; the KJV verse-count problems must be gone for every
psalm in your range (later psalms will still fail: ignore them). The count check cannot see a title left inside verse
1 when a later verse is merged, so check every psalm's verse 0 and verse 1 in the renumbered copy: verse 0 the title
alone, verse 1 the KJV's verse 1. Then read your range in the renumbered copy against the KJV verse by verse: every
verse's Latin must say what its KJV verse says. Do not run `--apply`; do not edit any other repo file. Be economical:
read the psalms as text with a script (verse by verse beside the KJV), not one tool call per verse.

Write your report to `data/review/ps1-150-readers/align-N.md` (the edits by op; the psalms that now match; the
judgment calls: sentences split across verses or left as Castellio divides, any `absent`). Save the edits file after
each psalm you finish, so nothing is lost if the session stops. Final message: the same, in a few lines.

## Where 1738's count differs from the KJV's (1738's verses, titles numbered 1 included / KJV's)

52 psalms are one over (mostly a title numbered 1 alone). The others: 7: 16/17; 18: 52/50; 19: 16/14; 22: 30/31 (reader
04: 1738's 22:12 = KJV 12–13, its 13–30 = KJV 14–31); 29: 10/11; 31: 27/24; 40: 19/17; 42: 15/11; 59: 19/17; 60:
11/12; 68: 37/35; 77: 22/20; 86: 16/17; 98: 8/9 (title unnumbered); 104: 33/35 (unnumbered); 105: 44/45; 106: 45/48
(unnumbered); 107: 42/43 (unnumbered); 115: 17/18; 144: 14/15. Equal counts may hide a title numbered 1 with a verse
merged elsewhere: check every psalm.
