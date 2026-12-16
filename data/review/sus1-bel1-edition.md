# Susanna and Bel and the Dragon: the edition (phase 2 summary)

*2026-12-14. Decision 85's phase 2 (PLAN.md §4). The printed text was approved with Daniel (2026-12-08, `dan1-14-transcription.md`);
on Nathan's answer of 2026-12-14 the two stories are books of their own (decision 116), moved out of Daniel unchanged
(`sus-bel-split.md`). Nothing is committed.*

## What was done

- **Split** (`sus-bel-split.md`): `text/orig/SUS.usfm` (1–64, with 1738's *G. L.* above verse 1 as `\mt2`) and `BEL.usfm` (1–39);
  drafts `text/draft/SUS.usfm`, `BEL.usfm`; pages and decision rows re-keyed; `books.py` and `parallel.py` taught the two books.
  Every printed verse checked the same before and after (527 of Daniel 1–14).
- **Maps** (`sus-bel-phase2/maps.md`): the Vulgate's Daniel 13–14, Brenton's and the WEB's Susanna and Bel (both Theodotion's
  text) mapped to 1738's ids; every 1738 verse has text in all three (Claude, through `parallel.aligned`). Susanna is numbered
  as all three; Bel's 39 against 42 is verse division only, except the Vulgate's 14:42 (*Paveant omnes*), which Castellio's
  Greek lacks. The Vulgate's 13:65 (Bel's opening, read with Susanna) is left unaligned.
- **Layout and forms**: Daniel's reader r4's rows (2026-12-09) and a proofreader's (`sus-bel-phase2/p1.md`: 60 layout rows,
  28 forms rows): prose; a paragraph at each turn of the story and change of speaker, some inside a verse (Susanna 54, 58; Bel
  8, 16, 25); the speeches quoted (the elders, Susanna's cry, Daniel's questioning; the king, the priests and Daniel in Bel);
  punctuation to the style rules. Corrections: *Susannā* → *Susanna* five times (nominative; 27 and 63 ablative kept); case
  macrons (*vēlāta*, *habitā*, *frameā*, *mēnsā*, *spīritūs* …); Bel 5 *edat*, 9 and 38 *vēnit*, 37 *Habacūcum*; ligatures
  (*Isrāēlītidibus*, *pœnā*, *æreus*, *introeundō*, *Jūdæā*: the rule that writes æ/œ where no vowel is marked fails on a name
  no source knows and on *intro-eundo*, and the macronizer took *āereus* "airy" for *æreus* "bronze"; forms rows settle each).
- **Draft fixes** (`sus-bel-draft-fixes.md`, applied): Susanna 5 *injustitiam Babylone* and 28 *mortem Susannae* (printed as one
  word, kept in the printed text); Susanna 20 *sumus* and Bel 12 *fecerant* (misreadings, items 1–2 below).
- **Page links**: `data/orig/Sus.pages.tsv` had leaf 1017 for Susanna 1–32 (on 1018) and `Dan.pages.tsv` 1005 for Daniel 4:1–21
  (on 1006): the leaf mark rode on a line between the chapter heading and verse 1 that the verses leave out (*G. L.*, *CHALD.*).
  Fixed in `pipeline/orig.py` (`from_read_lines`) and in both files; no other read lines have such a line (Claude, all of
  `read-1738/`). The printed words are unchanged by the fix (Daniel 1–14 rebuilt: the same 527 verses).
- **Notes search** (`sus-bel-phase2/notes.md`) and `docs/editions.md` ("Susanna and Bel in 1554, 1573 and 1738").

## Questions

1. **Three notes** (`sus-bel-phase2/notes.md`, all Apply lines ok against the previews):
   - Susanna 1:1, the head note: Castellio's *G. L.* (Greek and Latin, not Hebrew), in 1554, 1573 and 1738 above Susanna and running
     in 1554 and 1573 to an *H.* at Hosea 1:1, so covering both stories; his *admonitio* on what he took from the Greek; and that
     1738 prints them as Daniel 13–14.
   - Bel 1:1, the lighter head note: the same mark reaches over Bel, which 1738 makes Daniel 14.
   - Susanna 45: *animum* where the Greek and the Vulgate have "the holy spirit" (near the bar).
   **Recommended: all three.**
2. **The printed text** (`sus-bel-orig-fixes.md`): items 1–2 Susanna 20 *sumus* (long ſ read as f) and Bel 12 *fecerant* (f read
   as long ſ), both seen by Claude on the page; item 3 Susanna 3 to begin at *bonisque ortam parentibus* (the page's numeral
   stands on that line and fits either start; 1573 prints *3 bonisq;*; the Vulgate's and the Greek's 3 begin with the parents),
   a hand edit of the verse division in the printed text, the draft and the read lines, with new layout rows for 2–3.
   **Recommended: all three.**
3. **Titles**: no edition titles them (they are *CAPVT XIII.* and *XIIII.* under *DANIEL*); Castellio's margins say *De Susanna
   narratio*, *De Belo narratio*, *De dracone Babylonico*. **Recommended: `\mt1 Susanna` and `\mt1 Bēlus et Dracō`** (with `\h`,
   `\toc1`, `\toc2`). The printed text keeps no title for Bel, Susanna's *G. L.*.
4. **The Vulgate's Bel 14:42** (the king's decree), which Castellio lacks with the Greek: **recommended: no note** (a clause in Bel's
   head note if you prefer).
5. **Settle both** (notes applied, titles set, gold rebuilt, drafts and previews removed, ledger `settled`, a site build), placed
   after Baruch in the Apocrypha section, as Castellio prints them after Baruch's place (by Daniel)? **Recommended.**

For your later reading (not questions): the proofreader's edge calls, Susanna 56 ending in a full stop and Bel 29 *Daniēlem; quem
illī*; 1554's Bel has *genius* where 1573 and 1738 have *angelus* (`docs/editions.md`).

**Decision:** approved as recommended, items 1–5 (Nathan, 2026-12-14, "Yes, as recommended"; decision 117): the three notes, the three printed-text fixes, the titles *Susanna* and *Bēlus et Dracō*, no note for the Vulgate's Bel 14:42; both books settled.
