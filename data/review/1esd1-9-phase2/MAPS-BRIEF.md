# 3 Esdras, phase 2: map the Septuagint's and the WEB's numbering to 1738's (brief)

Repo: `C:\Users\nathanjamesanderson\Documents\biblia-castellionis` (Windows; Git Bash; Python 3.12, `PYTHONIOENCODING=utf-8`;
scratch files outside the repo). **Model: `data/review/tob1-14-phase2/maps.md` and the `Tob` rows of
`data/versification/lxx.map.tsv` and `web.map.tsv`: do the same for `1Esd`.** Read `pipeline/parallel.py` (`aligned`, `_parse_ref`) for
the row format (single verses and ranges, `=` header row, `-` unaligned).

- Decision 90: 3 Esdras keeps 1738's own numbering (451 verses: 58, 31, 24, 63, 73, 34, 13, 99, 56), so 1738's ids are the targets.
  1738's text: `text/orig/1ES.usfm` (approved, Castellio's Latin as printed). Sources: `sources/parallel/lxx/1Esd.tsv` (Brenton's Greek)
  and `sources/parallel/web/1Esd.tsv` (English), 448 verses (58, 30, 24, 63, 73, 34, 15, 96, 55). The Clementine Vulgate here has no
  3 Esdras: no Vulgate rows.
- The phase 1 readers noted where 1738's verse starts differ from the Greek (`data/review/1esd1-9-readers/reader-0N.md`; summary in
  `data/review/1esd1-9-transcription.md` §4): use them as leads, but read every chapter side by side yourself.
- Rule (as Tobit's): each source verse goes to **the 1738 verse where its content begins**; where only a few opening words fall at the
  end of the 1738 verse before, to the next. Leave nothing unaligned unless a source verse has no counterpart at all (say so).
  Check where the WEB and Brenton differ in their verse ends.
- Write: the `1Esd` rows (an `=` header row with the date 2026-12-10 and a one-line description, then only the rows where the numbering
  differs, compressed to contiguous runs, each with a note giving the first words of source and target) into
  `data/versification/lxx.map.tsv` and `web.map.tsv`, placed after the `Ezra`/`Neh` rows or where the book order (`pipeline/books.py`,
  `1Esd` before `Tob`) puts them. Check with a short script that every source verse resolves through `parallel.aligned` (or the map
  logic) to a 1738 id that exists, and that the result is monotonic except where you note a crossing.
- Report: `data/review/1esd1-9-phase2/maps.md` (method, judgment calls, crossings, counts). Edit no other repo file.
  Final message: a few lines.
