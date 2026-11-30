# Job, phase 1: moving 1738's verses to the KJV's numbering (brief for each aligner)

Repo (Windows): `C:\Users\nathanjamesanderson\Documents\biblia-castellionis`. Aligners run one after another, each on
a range of chapters, adding to one edits file. Read first: `pipeline/versify.py`'s docstring (the ops: `split`,
`merge`, `chapter`, `opens`, `range`, `absent`), and the first 40 rows of `data/versification/2Chr1-36.draft.edits.tsv`
(done the same way: copy the style of their notes exactly; skim further for `chapter` and `opens` rows).

## What you have

- `text/draft/JOB.usfm`: the draft, in **1738's own numbering** (its margin numbers), modern spelling (*Jovam*,
  *ejus*). Do not edit it.
- `text/orig/draft/JOB.usfm`: the printed text, same numbering, 1738's spelling (*Iouam*, *eius*, u for v; misprints
  kept). Do not edit it.
- KJV `sources/parallel/kjv/Job.tsv`, BSB `sources/parallel/bsb/Job.tsv`, Hebrew `sources/parallel/wlc/Job.tsv`,
  Vulgate `sources/parallel/vulgate/Job.tsv`; KJV verse counts `data/versification/kjv.tsv`. Wikisource's Job
  `data/witnesses/wikisource/Job.tsv` numbers as 1738 does (no help for the KJV's starts).
- The readers' notes `data/review/job1-42-readers/reader-NN.md` (each has a section on its verse numbers, most a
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
`+split` as in 2 Chronicles' file. Job is poetry: Castellio's sentences are often longer or shorter than the Hebrew
line pairs; find each KJV verse's first words in the Latin by the sense (the BSB and the Hebrew help).

Each row: `op	at	anchor	status	note`, the note quoting the KJV words that place it and the Latin (*italic*), ending
`(Claude, 2026-11-29, decision 30's standing rule)`. Status is `approved` (decision 30).

**Append** your rows, in book order, to `data/versification/Job.draft.edits.tsv` (the file `versify --draft` reads;
it is renamed `Job1-42.draft.edits.tsv` once applied, as 2 Chronicles' was). Create it with the header
`op	at	anchor	status	note` if it does not exist; keep the rows already there from earlier aligners. Test:

    python -m pipeline versify Job --draft --to <your scratch copy of text/draft/JOB.usfm>
    python -m pipeline versify Job --draft --to <your scratch copy of text/orig/draft/JOB.usfm>

(copy each file to your scratch folder `C:\Users\NATHAN~1\AppData\Local\Temp\claude\job-align-N\` first; `--to`
rewrites the copy). Both must report the same words; the KJV verse-count problems must be gone for every chapter in
your range (later chapters will still fail: ignore them). Then read your range in the renumbered copy against the KJV
verse by verse: every verse's Latin must say what its KJV verse says. Do not run `--apply`; do not edit any other repo
file. Be economical: read the chapters as text with a script (verse by verse beside the KJV), not one tool call per
verse.

Write your report to `data/review/job1-42-readers/align-N.md` (the edits by op, the chapters that now match, the
judgment calls: sentences split across verses or left as Castellio divides, any `absent`, `chapter` or `opens`).
Save the edits file after each chapter you finish, so nothing is lost if the session stops. Final message: the same,
in a few lines.

## Job: what the readers found (verify, don't trust)

1738's verse counts against the KJV's (chapter: 1738/KJV): 3: 25/26; 4: 20/21; 6: 28/30; 7: 19/21; 11: 19/20; 34:
39/37; 36: 32/33; 38: 38/41; 39: 38/30; 40: 28/24; 41: 25/34. Equal counts hide different divisions in 9, 16, 20,
22, 26, 30, 33, 37 (see the readers' tables; reader 01: 1:14, 1:17–18 divided otherwise; reader 04: 1738's 16:1 =
KJV 16:1–2, but 16:18–22 = KJV 18–22).

**Chapters 38–41 (the chapter breaks).** 1738's ch. 39 begins at KJV 38:39 (*NVm tu leænæ*): 1738's 39:1–3 = KJV
38:39–41, 39:4–33 = KJV 39:1–30, 39:34–35 = KJV 40:1–2, 39:36–38 = KJV 40:3–5; 1738's 40:1–19 = KJV 40:6–24,
40:20–28 = KJV 41:1–9 (*An tu balænam*); 1738's 41:1–25 = KJV 41:10–34 (*NEmo tam ferox*). So three breaks move: the
\c 39 to before KJV 39:1, the KJV's \c 40 to before 1738's 39:34 (`opens`), the KJV's \c 41 to before 1738's 40:20
(`opens`); and 1738's \c 41 goes. Work out the ops that do this (test them), within each chapter's KJV starts.

## Ranges

| Aligner | Chapters (KJV) |
|---|---|
| 1 | 1–11 |
| 2 | 12–24 |
| 3 | 25–35 |
| 4 | 36–42 |
