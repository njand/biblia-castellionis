# Susanna and Bel out of Daniel (2026-12-14)

*Done on Nathan's answer of 2026-12-14 ("Two books (Recommended)"; decision 116).* 1738 prints Susanna and Bel and the Dragon
as Daniel 13 and 14 (leaves 1018–1021), approved with Daniel's printed text (`dan1-14-transcription.md`). The edition holds
them as books of their own in the Apocrypha section (OSIS `Sus`, `Bel`; USFM `SUS`, `BEL`; one chapter each, 1738's verse
numbers unchanged: Susanna 1–64, Bel 1–39). Moved by Claude with a script, no word changed:

- `text/orig/DAN.usfm` chapters 13–14 → `text/orig/SUS.usfm` and `text/orig/BEL.usfm` as `\c 1`, with new header lines
  (`\id`, `\h`, `\toc1`, `\toc2`); Susanna's head `\mt2 G. L.`, as 1738 prints it above 13:1 (read lines, leaf 1018, line 10),
  in the form of the Letter's (`text/orig/LJE.usfm`); Bel has no title, as 1738 prints none. Checked: the 527 `\v` lines of
  Daniel 1–14 before are the same, in order, as those of DAN, SUS and BEL after.
- `text/draft/DAN.usfm` (only chapters 13–14 were left in it) → `text/draft/SUS.usfm` and `BEL.usfm`; removed.
- `data/orig/Dan.pages.tsv`, `data/decisions/Dan.layout.tsv` and `Dan.forms.tsv`: the `Dan.13.N`/`Dan.14.N` rows → `Sus.1.N`
  and `Bel.1.N` in `Sus.*`/`Bel.*` files (64 + 39 pages and layout rows, 16 + 12 forms rows).
- `pipeline/books.py`: `Sus` and `Bel` after `Bar`. `pipeline/parallel.py`: `CHAPTER_OF` takes the Vulgate's Daniel 13–14
  for them; `CHAPTERS_AS_BOOKS` takes the WEB's Greek Daniel (DAG) chapters 13–14 as `Sus.tsv`/`Bel.tsv`; Brenton has its own
  SUS and BEL files. Brenton and the WEB re-parsed.

The read lines (`data/witnesses/read-1738/Dan1-14.*`) stay as read, under Daniel's name.
