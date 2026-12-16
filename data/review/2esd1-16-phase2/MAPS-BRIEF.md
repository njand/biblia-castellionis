# 4 Esdras, phase 2: map the WEB's numbering to 1738's (brief)

Repo: `C:\Users\nathanjamesanderson\Documents\biblia-castellionis` (Windows; Git Bash; Python 3.12, `PYTHONIOENCODING=utf-8`;
scratch files outside the repo). **Model: `data/review/sus-bel-phase2/MAPS-BRIEF.md` and `maps.md`, and the `Bar` rows of
`data/versification/web.map.tsv`: do the same for `2Esd`.** Read `pipeline/parallel.py` (`aligned`, `realign`, `verse_map`).

- Decision 90: 1738's own numbering; targets are 1738's ids in `text/orig/2ES.usfm` (approved, decision 119; 872 verses: 40, 48,
  37, 52, 55, 59, 70, 60, 47, 60, 46, 51, 58, 48, 63, 78; its margin skips 8:3–4, so `2Esd.8.3` and `8.4` do not exist).
- Source: the WEB `sources/parallel/web/2Esd.tsv` only (the Clementine Vulgate here and Brenton lack 4 Esdras). The WEB's chapter 7
  has the passage found in 1875 (its 7:36–105), which no 1738 verse holds: map it `-`; its 7:106–140 are 1738's 7:36–70. The phase 1
  readers' numbering notes (`data/review/2esd1-16-readers/STATUS.md`, `reader-NN.md`) are leads: read every chapter side by side.
- Rule: each WEB verse goes to the 1738 verse where its content begins; where only a few opening words fall at the end of the 1738
  verse before, to the next; a WEB verse with no counterpart is `-` (say so).
- Write the `2Esd` rows (an `=` header row dated 2026-12-15, then only the rows needed, in contiguous runs, each with a note giving the
  first words of source and target) into `web.map.tsv` after the `Bel` rows. Check with a short script that every WEB verse resolves
  through `parallel.aligned("web", "2Esd")` to a 1738 id that exists or is dropped, that every 1738 verse gets text, and that the
  result is monotonic. **Save as you go.**
- Report: `data/review/2esd1-16-phase2/maps.md` (method, calls, unaligned verses, counts, and "For the notes search": what only
  Castellio has, what the WEB has that he lacks). Edit no other repo file. Final message: a few lines.
