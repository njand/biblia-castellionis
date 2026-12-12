# Wisdom, phase 2: map the Vulgate's, the Septuagint's and the WEB's numbering to 1738's (brief)

Repo: `C:\Users\nathanjamesanderson\Documents\biblia-castellionis` (Windows; Git Bash; Python 3.12, `PYTHONIOENCODING=utf-8`;
scratch files outside the repo). **Model: `data/review/tob1-14-phase2/maps.md` and `data/review/1esd1-9-phase2/maps.md`, and the
`Tob` and `Jdt` rows of `data/versification/vulgate.map.tsv`, `lxx.map.tsv` and `web.map.tsv`, with `data/review/jdt1-16-phase2/maps.md`: do the same for `Wis`.** Read
`pipeline/parallel.py` (`aligned`, `_parse_ref`) for the row format (single verses and ranges, `=` header row, `-` unaligned).

- Decision 90: Wisdom keeps 1738's own numbering (434 verses: 16, 23, 18, 20, 24, 26, 30, 21, 19, 21, 26, 27, 18, 30, 19, 29, 21,
  25, 21; Wikisource's the same), so 1738's ids are the targets. 1738's text: `text/orig/WIS.usfm` (approved, Castellio's Latin as
  printed, with his *L.* … *G.* marks: *L.* passages from the Vulgate). Sources: `sources/parallel/vulgate/Wis.tsv` (Clementine, 439
  verses: 16, 25, 19, 20, 24, 27, 30, 21, 19, 21, 27, 27, 19, 31, 19, 29, 20, 25, 20), `sources/parallel/lxx/Wis.tsv` (Brenton's
  Greek) and `sources/parallel/web/Wis.tsv` (English), 436 verses (16, 24, 19, 20, 23, 25, 30, 21, 18, 21, 26, 27, 19, 31, 19, 29,
  21, 25, 22). Unlike Judith the recensions agree closely: expect mostly verse-boundary shifts within chapters 2, 3, 5, 6, 9, 11,
  13, 14, 17 and 19 (chapter boundaries may differ too: check each chapter's first and last verses).
- The phase 1 readers noted where 1738's verse starts differ from the Greek and the Vulgate (`data/review/wis1-19-readers/reader-NN.md`;
  summary in `data/review/wis1-19-transcription.md`): use them as leads, but read every chapter side by side yourself.
- Rule (as Tobit's): each source verse goes to **the 1738 verse where its content begins**; where only a few opening words fall at the
  end of the 1738 verse before, to the next. A source verse with no counterpart in Castellio's text is `-` (say so).
- Write: the `Wis` rows (an `=` header row with the date 2026-12-12 and a one-line description, then only the rows where the numbering
  differs, compressed to contiguous runs, each with a note giving the first words of source and target) into
  `data/versification/vulgate.map.tsv`, `lxx.map.tsv` and `web.map.tsv`, placed after the `Jdt` rows (book order, `pipeline/books.py`).
  Check with a short script that every source verse resolves through `parallel.aligned` to a 1738 id that exists or is `-`, and that the
  result is monotonic except where you note a crossing.
- Report: `data/review/wis1-19-phase2/maps.md` (method, judgment calls, crossings, unaligned verses, counts, and a short list "For the
  notes search": passages only Castellio has, places where the Vulgate or the Greek has what he lacks). Edit no other repo file.
  Final message: a few lines.
