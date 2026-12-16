# Susanna and Bel, phase 2: status

- **2026-12-14** Books of their own, 4 Esdras in scope (Nathan; decision 116). Split out of Daniel unchanged (`../sus-bel-split.md`).
  `propose Sus 1`, `propose Bel 1` on r4's rows from Daniel's phase 2 (copied here as `r1-*`, `r2-*`; `merge.py`).
- **Draft fix** (`../sus-bel-draft-fixes.md`): Susanna 5 *injustitiam Babylone* (the page prints them joined, leaf 1018).
- **Maps** (`maps.md`): the Vulgate's Daniel 13–14, Brenton's and the WEB's Susanna and Bel (Theodotion) mapped to 1738's ids;
  every 1738 verse has text in all three (checked by Claude through `parallel.aligned`). The Vulgate's 13:65 (Bel's opening,
  read with Susanna) and 14:42 (not in Castellio) unaligned.
- **Notes** (`notes.md`): three proposed (Susanna 1:1 head note on *G. L.*, which in 1554 and 1573 runs to an *H.* at Hosea
  1:1; Bel 1:1 head note; Susanna 45 *animum* against "the holy spirit"). Titles: `\mt1 Susanna`, `\mt1 Bēlus et Dracō`
  recommended (no edition titles them; Castellio's margins *De Susanna narratio*, *De Belo narratio*). `docs/editions.md`
  section added.
- **For Nathan, from the notes reader**: Susanna 3 might begin at *bonisque ortam parentibus* (1573 numbers it there, the
  Vulgate's 3 begins with the same words; 1738's margin 3 stands on that line); the read lines put it at *et ab iisdem*.
  A change to the approved printed text and to the draft's verse division: to propose in the summary.
- **Proofreader p1** (after the reset): 60 layout, 28 forms rows, merged (`merge.py --write`), previews rebuilt; Susanna 20 *sumus*,
  Bel 12 *fecerant* (read lines corrected; `../sus-bel-orig-fixes.md`; drafts by `../sus-bel-draft-fixes.md` items 2–4 with 28
  *mortem Susannae*); the page-link bug fixed in `pipeline/orig.py` (Daniel 4:1–21, Susanna 1–32).
- Summary `../sus1-bel1-edition.md`.

## Settled (2026-12-14, decision 117)

Nathan: "Yes, as recommended". `sus-bel-orig-fixes.md` items 1–2 applied, item 3 (Susanna 3 at *bonisque*) edited by hand in
`text/orig/SUS.usfm`, the draft, the read lines (1018/0/16 and its corrections row) and r1's layout rows; notes 1–3 applied;
titles `\mt1 Susanna`, `\mt1 Bēlus et Dracō`; previews → `text/SUS.usfm`, `text/BEL.usfm`; drafts removed; gold (64, 39); ledger settled.
