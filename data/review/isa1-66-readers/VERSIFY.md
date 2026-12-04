# Isaiah: versification edits (brief for each versifier)

Repo: `C:\Users\nathanjamesanderson\Documents\biblia-castellionis`. Read the docstring of `pipeline/versify.py`
(the ops `split`, `merge`, `opens`, `chapter`, `absent`) and `data/versification/Song1-8.draft.edits.tsv` and
`Eccl1-12.draft.edits.tsv` as models of the rows and notes wanted.

`text/draft/ISA.usfm` is Isaiah drafted from 1738's lines read on the page (`data/witnesses/read-1738/Isa1-66.tsv`),
**numbered as 1738's margin numbers it** (or, where the gutter or the scan's edge hides the margin, as the readers
placed them by sense). The edition takes the **KJV's numbering**: your job is the list of edits that moves only verse
and chapter markers, never a word, so that every chapter of your block has the KJV's verses with the KJV's starts.

## What you have

- `text/draft/ISA.usfm` (do not edit it); the KJV `sources/parallel/kjv/Isa.tsv` (`id text`), and the BSB
  `sources/parallel/bsb/Isa.tsv` and Vulgate `sources/parallel/vulgate/Isa.tsv` to see where a verse begins in the
  sense; `data/versification/kjv.tsv` (verses per chapter).
- The readers' notes `data/review/isa1-66-readers/reader-NN.md`: each lists where 1738's verses differ from the KJV's
  and which verse starts were placed by sense (margin lost). `STATUS.md` has a one-line summary per reader with the
  leaves and chapters.
- Draft counts that differ from the KJV (draft/KJV): 2 20/22, 3 25/26, 7 24/25, 9 20/21, 14 33/32, 17 15/14, 19 24/25,
  22 22/25, 23 19/18, 26 22/21, 27 12/13, 28 27/29, 33 25/24, 41 27/29. **Equal counts do not mean equal boundaries**:
  compare every verse of every chapter in your block with the KJV's start (the readers found shifts inside 1:25,
  8:2–3, 10:25–27, 13, 16, 18, 20–24, 32, 35, 37, 42, 44, 46, 48, 51, 56, 58, 59, 62, 63, 65, 66, among others).

## The rule

Each draft verse must begin where the KJV's verse of that number begins, judged by the sense (Castellio paraphrases;
match clauses, not words). Where 1738 begins a verse a clause earlier or later than the KJV, move it (`split` at the
KJV's start + `merge` of 1738's). Where a KJV boundary falls mid-sentence in Castellio, place it at the nearest word
that begins the KJV's clause, and say so. Where 1738 has no text for a KJV verse (its sense folded into a neighbour),
`absent`. Chapter breaks that differ: `opens` or `chapter` (1738's 3:1 is the KJV's 2:22, its 3:24–25 the KJV's 4:1,
per reader 01: check).

**Rows** (append to `data/versification/Isa.draft.edits.tsv`; create it with the header `op	at	anchor	status	note`
if it does not exist; keep the rows of earlier blocks; tab-separated, UTF-8): `at` is the verse id **in the draft's
current numbering** (`Isa.14.12`), whatever other edits do; several rows may share an `at`. `anchor` is the first
word(s) of the new verse exactly as the draft spells them (unique inside that verse; give enough words). `status`
`approved` (decision 30's standing rule). `note`: the draft's words and the KJV's, quoted briefly, why, and whether
the margin number was seen or placed by sense, ending `(Claude, 2026-12-04, decision 30's standing rule)`.

**Row order matters** (versifier 1, chapters 1–16): where a verse has several splits, the later anchor comes first; a
split comes before a merge at the same `at`; a split of a verse after a `chapter` row at it is written
`Isa.3.2+chapter`. Where 1738 spells the anchor differently from the draft (u/v, i/j, æ), give both, `draft|printed`,
the printed form from `data/witnesses/read-1738/Isa1-66.tsv`. Keep the earlier blocks' rows untouched and add yours in
chapter order after them. Versifier 1's notes, `versify-01.md`, show how doubts were written.

**Check** your block: `python -m pipeline versify Isa --draft --to SCRATCH\ISA.usfm` (a copy in your scratch folder,
never the repo's draft); it refuses on a word change or an anchor not found. Then count the copy's verses per chapter
against `data/versification/kjv.tsv` (every chapter of your block must match) and read each moved boundary in the
copy beside the KJV. Do not run `--apply`. Do not edit any repo file except `Isa.draft.edits.tsv` and your notes file.

Write `data/review/isa1-66-readers/versify-NN.md`: per chapter, the edits and the places you were unsure of (KJV
boundaries mid-sentence, margins placed by sense). Final message: rows added, chapters checked, doubts.
