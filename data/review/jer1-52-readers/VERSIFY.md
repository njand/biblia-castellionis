# Jeremiah: versification edits (brief for each versifier)

Repo: `/home/njanders/Documents/code/biblia-castellionis` (Linux). Read the docstring of `pipeline/versify.py` (the
ops `split`, `merge`, `opens`, `chapter`, `absent`), `data/versification/Isa1-66.draft.edits.tsv` (the latest
book's rows) and `data/review/isa1-66-readers/versify-01.md` as models of the rows and notes wanted.

`text/draft/JER.usfm` is Jeremiah drafted from 1738's lines read on the page (`data/witnesses/read-1738/Jer1-52.tsv`),
**numbered as 1738's margin numbers it** (or, where the gutter or the scan's edge hides the margin, as the readers
placed them by sense). The edition takes the **KJV's numbering**: your job is the list of edits that moves only verse
and chapter markers, never a word, so that every chapter of your block has the KJV's verses with the KJV's starts.

## What you have

- `text/draft/JER.usfm` (do not edit it); the KJV `sources/parallel/kjv/Jer.tsv` (`id text`), and the BSB
  `sources/parallel/bsb/Jer.tsv` and Vulgate `sources/parallel/vulgate/Jer.tsv` to see where a verse begins in the
  sense; `data/versification/kjv.tsv` (verses per chapter).
- The readers' notes `data/review/jer1-52-readers/reader-NN.md`: each lists where 1738's verses differ from the KJV's
  and which verse starts were placed by sense (margin lost). `STATUS.md` has a one-line summary per reader with the
  leaves and chapters.
- Draft counts that differ from the KJV (draft/KJV): 1 16/19, 11 22/23, 15 22/21, 28 18/17, 41 17/18, 48 48/47,
  49 40/39. **Equal counts do not mean equal boundaries**: compare every verse of every chapter in your block with the
  KJV's start. The readers found shifts in 3:9–13, 4:12–13, 4:25–29, 6:12, 7:28, 9:26, 12:1–2, 13:8–12, 17:15–26,
  19:4–5, 22:15–16, 23:2–3, 25:3–5, 25:25–26, 26:4–5, 26:9–10, 27:16, 28:11, 28:15–17, 29:12–14, 29:21–23, 32:8–18,
  34:5, 34:16, 35:13, 36:12, 36:15, 36:27, 36:29, 37:8, 37:16, 38:13, 38:28/39:1, 39:1–2 (Castellio swaps the
  dates), 40:3, 40:14–15, 41:5, 41:13–18, 42:9, 42:15, 42:21, 43:7–13, 44:8–23, 45:5, 47:4–7, 48:3–5, 48:32–47,
  49:28–39, 51:62, 52:9, among others.
- **Headings**: 1738 numbers some heading lines as verses (1:1 is the heading *Verba Ieremiæ … mense quinto.*, the KJV's
  1:1–3; 30:1, 46:1 heading lines; 48:1 *De Moabitis.*; 49:1 *De Ammonitis.*, 49:7, 49:23, 49:28 *De Cedare …*). Match
  them to the KJV by sense: a heading the KJV makes part of a verse goes with that verse.

## The rule

Each draft verse must begin where the KJV's verse of that number begins, judged by the sense (Castellio paraphrases;
match clauses, not words). Where 1738 begins a verse a clause earlier or later than the KJV, move it (`split` at the
KJV's start + `merge` of 1738's). Where a KJV boundary falls mid-sentence in Castellio, place it at the nearest word
that begins the KJV's clause, and say so; where a split would cut a clause from its verb, keep 1738's boundary and say
why (Isaiah kept seven such). Where 1738 has no text for a KJV verse (its sense folded into a neighbour), `absent`.
Chapter breaks that differ: `opens` or `chapter` (the KJV's 38:28b *And it came to pass when Jerusalem was taken* may
open 1738's 39:1, *Quæ quidem capta*: check).

**Rows** (append to `data/versification/Jer.draft.edits.tsv`; create it with the header `op	at	anchor	status	note`
if it does not exist; keep the rows of earlier blocks; tab-separated, UTF-8): `at` is the verse id **in the draft's
current numbering** (`Jer.14.12`), whatever other edits do; several rows may share an `at`. `anchor` is the first
word(s) of the new verse exactly as the draft spells them (unique inside that verse; give enough words). `status`
`approved` (decision 30's standing rule). `note`: the draft's words and the KJV's, quoted briefly, why, and whether
the margin number was seen or placed by sense, ending `(Claude, 2026-12-05, decision 30's standing rule)`.

**Row order matters**: where a verse has several splits, the later anchor comes first; a split comes before a merge at
the same `at`; a split of a verse after a `chapter` row at it is written `Jer.39.2+chapter` (see Isaiah's rows). Where
1738 spells the anchor differently from the draft (u/v, i/j, æ), give both, `draft|printed`, the printed form from
`data/witnesses/read-1738/Jer1-52.tsv`. Keep the earlier blocks' rows untouched and add yours in chapter order after
them.

**Check** your block: `python -m pipeline versify Jer --draft --to SCRATCH/JER.usfm` (a copy of `text/draft/JER.usfm`
in your scratch folder, never the repo's draft); it refuses on a word change or an anchor not found. Then count the
copy's verses per chapter against `data/versification/kjv.tsv` (every chapter of your block must match; problems in
later chapters belong to later blocks) and read each moved boundary in the copy beside the KJV. Do not run `--apply`.
Do not edit any repo file except `Jer.draft.edits.tsv` and your notes file.

Write `data/review/jer1-52-readers/versify-NN.md`: per chapter, the edits and the places you were unsure of (KJV
boundaries mid-sentence, margins placed by sense, boundaries kept against the KJV). Final message: rows added,
chapters checked, doubts.
