# The Letter of Jeremiah and Baruch, phase 2: map the Vulgate's, the Septuagint's and the WEB's numbering to 1738's (brief)

Repo: `C:\Users\nathanjamesanderson\Documents\biblia-castellionis` (Windows; Git Bash; Python 3.12, `PYTHONIOENCODING=utf-8`;
scratch files outside the repo). **Model: `data/review/sir1-51-phase2/MAPS-BRIEF.md` and its report `maps.md`, and
`data/review/wis1-19-phase2/maps.md`, with the `Sir` and `Wis` rows of `data/versification/vulgate.map.tsv`, `lxx.map.tsv`
and `web.map.tsv`: do the same for `EpJer` and `Bar`.** Read `pipeline/parallel.py` (`aligned`, `realign`, `_parse_ref`,
`verse_map`, and the new `CHAPTER_OF`) for the row format.

- Decision 90: both books keep 1738's own numbering, so 1738's ids are the targets. Decision 112: **the Letter is a book of its
  own** (OSIS `EpJer`, one chapter, 1738's margin 1–58, `text/orig/LJE.usfm`); **Baruch** `text/orig/BAR.usfm`, chapters of
  20, 35, 36, 36, 9 verses. Both approved (decision 113), Castellio's Latin as printed (the Letter has one *L.* … *G.* pair, at
  33). Notes on the numbering by the phase 1 readers: `data/review/bar-epjer-readers/reader-01.md` (the Letter),
  `reader-02.md`, `reader-03.md` (Baruch), summary `data/review/epjer1-bar1-5-transcription.md` item 4: leads only; read every
  chapter side by side yourself.
- **Sources.**
  - Vulgate `sources/parallel/vulgate/Bar.tsv`: Baruch 1–5 (22, 35, 38, 37, 9) and **the Letter as Baruch 6 (72 verses)**.
  - WEB `sources/parallel/web/Bar.tsv`: Baruch 1–5 (22, 35, 37, 37, 9) and **the Letter as Baruch 6 (73)**.
  - Brenton's Greek: `sources/parallel/lxx/Bar.tsv` (1–5: 22, 35, 37, 37, 9) and **`sources/parallel/lxx/EpJer.tsv`** (the
    Letter as its own book, ids `EpJer.1.N`; it was parsed only now that `books.py` has `EpJer`).
  - **How the Letter reaches 1738's ids**: `parallel.aligned(key, "EpJer")` reads the text's own `EpJer.tsv` where there is
    one (lxx), and otherwise the rows of its `Bar.tsv` chapter 6 (vulgate, web), ids `Bar.6.N`; `aligned(key, "Bar")` drops
    chapter 6. So the Vulgate's and the WEB's Letter rows must move by map rows `Bar.6.N[-M]  EpJer.1.K` (**every** row of
    Bar 6, even where the number happens to match, since the book differs); the Greek's by `EpJer.1.N  EpJer.1.K` rows only
    where the number differs. The `=` header row is per book (`EpJer`, `Bar`) and names what was checked, as `Sir`'s.
- Rule (as Sirach's): each source verse goes to **the 1738 verse where its content begins**; where only a few opening words fall
  at the end of the 1738 verse before, to the next. A source verse with no counterpart in Castellio's text is `-` (say so).
  The Greek's and the Vulgate's Letter begins with its own heading (the Greek's 1 *Ἀντίγραφον ἐπιστολῆς…*, the Vulgate's
  6:1 *Exemplum epistolæ…*): 1738 prints that heading as the book's title, not a verse (its 1 is *PROPTER peccata*): map those
  heading verses to `EpJer.1.1` if they hold the start of the text, else `-`, and say which.
- Write: the `EpJer` and `Bar` rows (an `=` header row each, dated 2026-12-14, then only the rows needed, compressed to
  contiguous runs, each with a note giving the first words of source and target) into `data/versification/vulgate.map.tsv`,
  `lxx.map.tsv` and `web.map.tsv`, after the `Sir` rows (book order: Sir, EpJer, Bar). Check with a short script that every
  source verse resolves through `parallel.aligned` to a 1738 id that exists or is dropped, that no `Bar.6.*` id is left in
  `aligned(key, "EpJer")`, and that the result is monotonic except where you note a crossing. **Save as you go.**
- Report: `data/review/epjer-bar-phase2/maps.md` (method, judgment calls, crossings, unaligned verses, counts, and a short list
  "For the notes search": passages only Castellio has, places where the Vulgate or the Greek has what he lacks). Edit no other
  repo file. Final message: a few lines.
