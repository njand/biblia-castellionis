# Judith, phase 2: map the Vulgate's, the Septuagint's and the WEB's numbering to 1738's (brief)

Repo: `C:\Users\nathanjamesanderson\Documents\biblia-castellionis` (Windows; Git Bash; Python 3.12, `PYTHONIOENCODING=utf-8`;
scratch files outside the repo). **Model: `data/review/tob1-14-phase2/maps.md` and `data/review/1esd1-9-phase2/maps.md`, and the
`Tob` rows of `data/versification/vulgate.map.tsv`, `lxx.map.tsv` and `web.map.tsv`: do the same for `Jdt`.** Read
`pipeline/parallel.py` (`aligned`, `_parse_ref`) for the row format (single verses and ranges, `=` header row, `-` unaligned).

- Decision 90: Judith keeps 1738's own numbering (344 verses: 15, 16, 13, 16, 24, 24, 30, 35, 16, 23, 20, 20, 21, 23, 21, 27;
  Wikisource's the same), so 1738's ids are the targets. 1738's text: `text/orig/JDT.usfm` (approved, Castellio's Latin as printed,
  with his *L.* … *G.* marks: *L.* passages from the Vulgate, the rest from the Greek). Sources: `sources/parallel/vulgate/Jdt.tsv`
  (Clementine, 346 verses: 12, 18, 15, 17, 29, 21, 25, 34, 19, 20, 21, 20, 31, 18, 15, 31), `sources/parallel/lxx/Jdt.tsv`
  (Brenton's Greek) and `sources/parallel/web/Jdt.tsv` (English), 339 verses (16, 28, 10, 15, 24, 21, 32, 36, 14, 23, 23, 20, 20,
  19, 13, 25). The Vulgate and the Greek are different recensions of Judith: many verses of each have no counterpart in the other,
  and Castellio's text mixes them, so expect unaligned source verses (`-`) and some crossings; say which.
- The phase 1 readers noted where 1738's verse starts differ from the Greek and the Vulgate (`data/review/jdt1-16-readers/reader-NN.md`;
  summary in `data/review/jdt1-16-transcription.md`): use them as leads, but read every chapter side by side yourself.
- Rule (as Tobit's): each source verse goes to **the 1738 verse where its content begins**; where only a few opening words fall at the
  end of the 1738 verse before, to the next. A source verse with no counterpart in Castellio's text is `-` (say so).
- Write: the `Jdt` rows (an `=` header row with the date 2026-12-11 and a one-line description, then only the rows where the numbering
  differs, compressed to contiguous runs, each with a note giving the first words of source and target) into
  `data/versification/vulgate.map.tsv`, `lxx.map.tsv` and `web.map.tsv`, placed after the `Tob` rows (book order, `pipeline/books.py`).
  Check with a short script that every source verse resolves through `parallel.aligned` to a 1738 id that exists or is `-`, and that the
  result is monotonic except where you note a crossing.
- Report: `data/review/jdt1-16-phase2/maps.md` (method, judgment calls, crossings, unaligned verses, counts, and a short list "For the
  notes search": passages only Castellio has, places where the Vulgate or the Greek has what he lacks). Edit no other repo file.
  Final message: a few lines.
