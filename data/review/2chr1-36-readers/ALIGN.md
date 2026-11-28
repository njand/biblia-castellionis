# 2 Chronicles, phase 1: moving 1738's verses to the KJV's numbering (brief for each aligner)

Repo: `/home/njanders/Documents/code/biblia-castellionis`. Aligners run one after another, each on a range of
chapters, adding to one edits file. Read first: `pipeline/versify.py`'s docstring (the ops: `split`, `merge`,
`chapter`, `opens`, `range`, `absent`), and `data/versification/2Kgs1-25.draft.edits.tsv` (2 Kings' 207 edits, done
the same way: copy the style of their notes exactly).

## What you have

- `text/draft/2CH.usfm`: the draft, in **1738's own numbering** (its margin numbers), modern spelling (*Jovam*,
  *ejus*). Do not edit it.
- `text/orig/draft/2CH.usfm`: the printed text, same numbering, 1738's spelling (*Iouam*, *eius*; misprints kept,
  e.g. *Hierosololymis*, *iuuenes*). Do not edit it.
- KJV `sources/parallel/kjv/2Chr.tsv`, BSB `sources/parallel/bsb/2Chr.tsv`, Hebrew `sources/parallel/wlc/2Chr.tsv`,
  Vulgate `sources/parallel/vulgate/2Chr.tsv`; KJV verse counts `data/versification/kjv.tsv`.
- The readers' notes `data/review/2chr1-36-readers/reader-NN.md` (each has a section on its verse numbers, and most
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
follow-on uses `+split` as in 1 Samuel's and 2 Kings' files.

Each row: `op	at	anchor	status	note`, the note quoting the KJV words that place it and the Latin (*italic*),
ending `(Claude, 2026-11-26, decision 30's standing rule)`. Status is `approved` (decision 30).

**Append** your rows, in book order, to `data/versification/2Chr.draft.edits.tsv` (create it with the header
`op	at	anchor	status	note` if it does not exist; keep the rows already there from earlier aligners). Test:

    python -m pipeline versify 2Chr --draft --to <your scratch copy of text/draft/2CH.usfm>
    python -m pipeline versify 2Chr --draft --to <your scratch copy of text/orig/draft/2CH.usfm>

(copy each file to your scratch folder under /tmp/claude-1000/ first; `--to` rewrites the copy). Both must report
the same words; the KJV verse-count problems must be gone for every chapter in your range (later chapters will still
fail: ignore them). Then read your range in the renumbered copy against the KJV verse by verse: every verse's Latin
must say what its KJV verse says. Do not run `--apply`; do not edit any other repo file. Be economical: read the
chapters as text with a script (verse by verse beside the KJV), not one tool call per verse.

Final message: the number of edits by op, the chapters that now match, and the judgment calls (sentence split
across verses left as Castellio divides, any `absent`, any `opens`).

## 2 Chronicles: what the readers found (verify, don't trust)

Verse counts against the KJV: ch. 9 has 30 (KJV 31: KJV 9:31 is 1738's 10:1, so ch. 10 runs one ahead), 18 has 37
(KJV 34; 1738's 18:37 is KJV 19:1), 19 has 12 (KJV 11), 21 has 22 (KJV 20), 25 has 27 (KJV 28), 26 has 22 (KJV 23:
KJV 26:23 is 1738's 27:1), 27 has 8 (KJV 9: KJV 27:9 is 1738's 28:1), 33 has 35 (KJV 25), 35 has 26 (KJV 27: its 26
holds KJV 26–27). Also: KJV 12:16 is 1738's 13:1; KJV 22:12 is 1738's 23:1; KJV 28:27 is 1738's 29:1. Equal counts
hide different divisions in many chapters (6:35–41, 13, 15, 16, 17, 23, 24, 25, 28, 29, 30, 34, 36: see the readers).

**The Prayer of Manasses (ch. 33).** 1738 inserts it after 33:12's *et eum supplicauit in hunc modum: L.* (leaf 523
col. 1 line 73) and numbers it 33:13–25, ending *gloria præditum sempiterna. Amen. H.*; its 33:26 *Itaque pacatus est
ei Ioua* is KJV 33:13b, and 26–35 go on as KJV 13b–25. The KJV has no verses for the prayer. Treat it so (Claude's
call for now, to be put to Nathan): KJV 33:13 ("And prayed unto him: and he was intreated of him") begins at the
words of the praying (*et eum sup-plicauit*, split inside 1738's 12 if KJV 12 ends before it), and the prayer's
verses 13–25 and 1738's 26 are **merged** into it, so KJV 33:13 holds the lead-in, the whole prayer with its *L.* …
*H.* marks, and *Itaque pacatus est … reduxit*. Say in your notes where each of the prayer's 1738 verses began
(the words), so that phase 2 can set the prayer apart within 33:13.

## Ranges

| Aligner | Chapters |
|---|---|
| 1 | 1–9 |
| 2 | 10–18 |
| 3 | 19–27 |
| 4 | 28–36 |
