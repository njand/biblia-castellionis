# Susanna and Bel, phase 2: map the Vulgate's, the Septuagint's and the WEB's numbering to 1738's (brief)

Repo: `C:\Users\nathanjamesanderson\Documents\biblia-castellionis` (Windows; Git Bash; Python 3.12, `PYTHONIOENCODING=utf-8`;
scratch files outside the repo). **Model: `data/review/epjer-bar-phase2/MAPS-BRIEF.md` and its report `maps.md`, with the
`EpJer` rows of `data/versification/vulgate.map.tsv`, `lxx.map.tsv` and `web.map.tsv`: do the same for `Sus` and `Bel`.**
Read `pipeline/parallel.py` (`aligned`, `realign`, `verse_map`, `CHAPTER_OF`, `CHAPTERS_AS_BOOKS`) for the row format.

- Nathan, 2026-12-14: **Susanna and Bel are books of their own** (OSIS `Sus`, `Bel`, one chapter each), though 1738 prints
  them as Daniel 13 and 14 (leaves 1018–1021). Decision 90: 1738's own numbering, so 1738's ids are the targets:
  `text/orig/SUS.usfm` (1–64) and `text/orig/BEL.usfm` (1–39; the Vulgate and the KJV's Apocrypha have 42), Castellio's
  Latin as printed, approved with Daniel (decision of 2026-12-08; `data/review/dan1-14-transcription.md` and the readers'
  notes in `data/review/dan1-14-readers/` are leads only: read every verse side by side yourself).
- **Sources.**
  - Vulgate `sources/parallel/vulgate/Dan.tsv` chapters 13 (65 verses; its 13:65 *Et rex Astyages* is the start of Bel) and
    14 (42). `aligned("vulgate", "Sus")` reads Dan 13's rows (ids `Dan.13.N`), `aligned("vulgate", "Bel")` Dan 14's
    (`Dan.14.N`), so **every** row needs a map row `Dan.13.N[-M]  Sus.1.K` / `Dan.14.N[-M]  Bel.1.K` (the book differs).
    Vulgate 13:65 cannot reach Bel through `aligned` (it is read with Susanna): map it `-` with a note saying it is Bel's
    opening, and map Dan 14:1 to `Bel.1.1` if that is where its content falls.
  - Brenton's Greek `sources/parallel/lxx/Sus.tsv` (64), `Bel.tsv` (42); the WEB `sources/parallel/web/Sus.tsv` (64),
    `Bel.tsv` (42), taken from its Greek Daniel's chapters 13–14 (`CHAPTERS_AS_BOOKS`). Ids already `Sus.1.N`/`Bel.1.N`: rows
    only where the number differs.
- Rule (as before): each source verse goes to **the 1738 verse where its content begins**; where only a few opening words fall
  at the end of the 1738 verse before, to the next. A source verse with no counterpart in Castellio's text is `-` (say so).
  Brenton's Susanna may be Theodotion's or the Old Greek; say which, and where it and Castellio part company.
- Write the `Sus` and `Bel` rows (an `=` header row each, dated 2026-12-14, then only the rows needed, in contiguous runs, each
  with a note giving the first words of source and target) into the three map files after the `Bar` rows (order Bar, Sus,
  Bel). Check with a short script that every source verse resolves through `parallel.aligned` to a 1738 id that exists or is
  dropped, that no `Dan.*` id is left, and that the result is monotonic except where you note a crossing. **Save as you go.**
- Report: `data/review/sus-bel-phase2/maps.md` (method, judgment calls, crossings, unaligned verses, counts, and "For the notes
  search": passages only Castellio has, places where the Vulgate or the Greek has what he lacks). Edit no other repo file.
  Final message: a few lines.
