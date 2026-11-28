# 1 Chronicles, phase 1: moving 1738's verses to the KJV's numbering (brief for each aligner)

Repo: `C:\Users\nathanjamesanderson\Documents\biblia-castellionis`. Aligners run one after another, each on a
range of chapters, adding to one edits file. Read first: `pipeline/versify.py`'s docstring (the ops: `split`,
`merge`, `chapter`, `opens`, `range`, `absent`), and `data/versification/2Kgs1-25.draft.edits.tsv` (2 Kings'
207 edits, done the same way: copy the style of their notes exactly).

## What you have

- `text/draft/1CH.usfm`: the draft, in **1738's own numbering** (its margin numbers), modern spelling (*Jovam*,
  *ejus*). Do not edit it.
- `text/orig/draft/1CH.usfm`: the printed text, same numbering, 1738's spelling (*Iouam*, *eius*; misprints kept, e.g. *Chanaæam*, *Cim*). Do not edit it.
- KJV `sources/parallel/kjv/1Chr.tsv`, BSB `sources/parallel/bsb/1Chr.tsv`, Hebrew `sources/parallel/wlc/1Chr.tsv`,
  Vulgate `sources/parallel/vulgate/1Chr.tsv`; KJV verse counts `data/versification/kjv.tsv`.
- The readers' notes (`data/review/1chr1-29-transcription-readers.md`, by reader; Claude's settlements at its head) say where 1738 divides differently.

## The task

Make every chapter of your range carry the KJV's verses, by moving only verse markers (never a word):
**split** where a KJV verse begins inside one of 1738's verses (anchor: the first words of the KJV verse, as
`draft form|printed form` whenever the two spellings differ, each unique within that verse); **merge** where
1738 begins a verse the KJV does not; `opens`/`chapter` for chapter breaks; `absent` only where a KJV verse has no
Latin at all (its sense folded into a neighbour). Where one Latin sentence runs across two KJV verses, split where
the second's words begin if they stand clear; otherwise leave Castellio's division and say so. Lead-in clauses
stay with the verse before (as 1 Sam 17:40). `at` is always the verse id in **1738's numbering** (the draft as it
stands); a split's follow-on uses `+split` as in 1 Samuel's file.

Each row: `op	at	anchor	approved	note`, the note quoting the KJV words that place it and the Latin
(*italic*), ending `(Claude, 2026-11-25, decision 30's standing rule)`. Status is `approved` (decision 30).

**Append** your rows, in book order, to `data/versification/1Chr.draft.edits.tsv` (create it with the header
`op	at	anchor	status	note` if it does not exist; keep the rows already there from earlier aligners). Test:

    python -m pipeline versify 1Chr --draft --to <your scratch copy of text/draft/1CH.usfm>
    python -m pipeline versify 1Chr --draft --to <your scratch copy of text/orig/draft/1CH.usfm>

(copy each file to your scratch folder first; `--to` rewrites the copy). Both must report the same words; the KJV
verse-count problems must be gone for every chapter in your range (later chapters will still fail: ignore them).
Then read your range in the renumbered copy against the KJV verse by verse: every verse's Latin must say what its
KJV verse says. Do not run `--apply`; do not edit any other repo file.

Final message: the number of edits by op, the chapters that now match, and the judgment calls (sentence split
across verses left as Castellio divides, any `absent`, any `opens`).

## 1 Chronicles: what the readers found (verify, don't trust)

Three aligners, one after another: **1** chapters 1–9, **2** chapters 10–19, **3** chapters 20–29.

1738 has 27 verses in ch. 5 (KJV 26: 1738's 5:27 is KJV 5:26), 45 in ch. 9 (KJV 44: 1738's 43 begins inside KJV 42
at *Zamris Mosam*), and 46 in ch. 27 (KJV 34; 1750 numbers it the same; reader 09's notes give the correspondence;
1738's 27:47, row 2632, is KJV 27:34). Ch. 12 ends at 1738's 38: **1738's ch. 13 opens with KJV 12:39–40** (*Illic
postquam triduum*), so 1738's 13:n is KJV 13:n−2 (an `opens`/`chapter` case). Ch. 16: 1738's 37 begins in the second
half of KJV 36 (*Tum vniuersus*), 38 at *Igitur statuit* (KJV 37); KJV 38 has no numeral. Ch. 21: 1738's 27–29 are
KJV 28–30 (*angeloque iussit*, KJV 27, has no numeral). Ch. 22: 10–18 shifted, both 19 verses. Ch. 23: from 18 on
1738 is one ahead; its 28 covers KJV 27–28; in step again from 29. Starts placed off the KJV's (the printer's, kept):
1:10–16 (margins lost, placed from Wikisource and 1750), 2:21 at *quam*, 5:6, 6:10, 6:37, 6:59 at *Dabir* (KJV at
*Asan*), 10:9, 11:14, 12:2, 14:11, 14:12, 14:16, 14:17, 15:5, 17:4, 17:10, 17:17, 17:19, 18:11, 21:11, 24:31,
27:34, 27:40, 29:4 at *et septem* (KJV at *tria millia*). Claude's settlements at the head of the readers' notes say
which placements were looked at on the page.
