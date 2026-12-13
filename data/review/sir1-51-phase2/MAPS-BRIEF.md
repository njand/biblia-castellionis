# Sirach, phase 2: map the Vulgate's, the Septuagint's and the WEB's numbering to 1738's (brief)

Repo: `C:\Users\nathanjamesanderson\Documents\biblia-castellionis` (Windows; Git Bash; Python 3.12, `PYTHONIOENCODING=utf-8`;
scratch files outside the repo). **Model: `data/review/wis1-19-phase2/maps.md`, `data/review/jdt1-16-phase2/maps.md` and
`data/review/tob1-14-phase2/maps.md`, and the `Tob`, `Jdt` and `Wis` rows of `data/versification/vulgate.map.tsv`, `lxx.map.tsv` and
`web.map.tsv`: do the same for `Sir`.** Read `pipeline/parallel.py` (`aligned`, `_parse_ref`) for the row format (single verses and
ranges, `=` header row, `-` unaligned).

- Decision 90: Sirach keeps 1738's own numbering (decision 107: 1,570 verses, the translator's preface as chapter 0, verses 1–9;
  24:0 and 51:0 headings; chapters 1–51 with 38, 23, 34, 35, 18, 38, 37, 22, 24, 34, 36, 19, 32, 27, 22, 29, 31, 33, 28, 32, 29, 33,
  36, 47, 33, 35, 32, 30, 35, 27, 37, 25, 33, 28, 27, 28, 34, 39, 39, 30, 29, 25, 35, 26, 32, 23, 30, 27, 19, 32, 32 verses), so
  1738's ids are the targets. 1738's text: `text/orig/SIR.usfm` (approved, Castellio's Latin as printed, with his *L.* … *G.* marks:
  *L.* passages from the Vulgate). Sources: `sources/parallel/vulgate/Sir.tsv` (Clementine, 1,592 verses; its 1:1 begins with the
  prologue), `sources/parallel/lxx/Sir.tsv` (Brenton's Greek, 1,392; the prologue as several rows with the id `Sir.1.1`) and
  `sources/parallel/web/Sir.tsv` (English, 1,395; no prologue). Expect much more than Wisdom's boundary shifts:
  - **The Greek's chapters 30–36 stand in another order** than the Vulgate's and 1738's (the displaced sections, roughly Greek
    30:25–33:13a and 33:13b–36:16a exchanged): crossings are certain there. Note each.
  - The Vulgate has many verses the Greek lacks (its doublets and additions), some of which Castellio took in under *L.* … *G.*;
    the Greek has a few he lacks.
  - 1738 begins some chapters where the Greek does (its 41:29 = the Vulgate's 42:1a; its 45:1 = the Vulgate's 44:27): check every
    chapter's first and last verses.
  - The prologue: map the Vulgate's and the Greek's prologue rows to `Sir.0.N` where you can (the Greek's `Sir.1.1` rows: decide how
    `aligned` can carry them; say what you did), and their 1:1 proper to 1738's 1:1.
- The phase 1 readers mapped many verses to the Vulgate and the Greek in their notes (`data/review/sir1-51-readers/reader-NN.md`,
  "numbering"; summary in `data/review/sir1-51-transcription.md` item 5): use them as leads, but read every chapter side by side
  yourself.
- Rule (as Tobit's): each source verse goes to **the 1738 verse where its content begins**; where only a few opening words fall at
  the end of the 1738 verse before, to the next. A source verse with no counterpart in Castellio's text is `-` (say so).
- Write: the `Sir` rows (an `=` header row with the date 2026-12-13 and a one-line description, then only the rows where the
  numbering differs, compressed to contiguous runs, each with a note giving the first words of source and target) into
  `data/versification/vulgate.map.tsv`, `lxx.map.tsv` and `web.map.tsv`, placed after the `Wis` rows (book order, `pipeline/books.py`).
  Check with a short script that every source verse resolves through `parallel.aligned` to a 1738 id that exists or is `-`, and that
  the result is monotonic except where you note a crossing. **Save as you go** (a source at a time); the task is long.
- Report: `data/review/sir1-51-phase2/maps.md` (method, judgment calls, crossings, unaligned verses, counts, and a short list "For
  the notes search": passages only Castellio has, places where the Vulgate or the Greek has what he lacks). Edit no other repo file.
  Final message: a few lines.
