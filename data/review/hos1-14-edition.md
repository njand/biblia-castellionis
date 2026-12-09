# Hosea 1–14, phase 2: the edition and its notes

*2026-12-09. Decision 85's phase 2 (PLAN.md §4), after phase 1's approval 2026-12-09 (`hos1-14-transcription.md`). Gate 2: the book settled with its notes → `text/HOS.usfm`. Modelled on Daniel
(`dan1-14-edition.md`). The work: `hos1-14-phase2/` (briefs, verse readers' `r1.md`–`r3.md`, `notes.md`, proofreaders' `p1.md`–`p3.md`, `merge.py`, `final-forms.tsv`, `HOS.versified.usfm` the draft as settled),
`hos-orig-fixes.md`, `hos-draft-fixes.md`. **Settled for now 2026-12-09 by Claude** under Nathan's standing order of that day ("adopting your best recommendation whenever there is a decision to be made"): every call below is
Claude's, recorded for Nathan's later reading. Nothing is committed.*

## State

- **The edition** (`text/HOS.usfm`, 197 verses; `data/decisions/Hos.layout.tsv` 197 rows, `Hos.forms.tsv` 105): chapters 1 and 3 prose (narrative), the oracles verse on the BSB's lines; stanza breaks at 1738's chapter
  openings (KJV 5:15, 11:12, 13:16). Title `\mt1 Ōsēās` (Rom 9:25's *Ōsēā*, 2 Kgs' *Ōsēæ*). Gold rebuilt (`data/gold/Hos.tsv`), ledger `settled`, the draft and preview removed. Tests pass (233).
- **Versification** (`data/versification/Hos.draft.edits.tsv`, 16 rows): 1738 follows the Hebrew at 11:12/12:1 and 13:16/14:1, and has 6:1 = KJV 5:15; clause shifts at 4:8/9, 4:13/14, 6:1/2, 8:4/5, 8:5/6, 8:13/14, 12:7/8.
  The Vulgate's map checked (`vulgate.map.tsv`: 2:24 → 2:23, 14:1 → 13:16, 14:2–10 → 14:1–9), the Septuagint's (`lxx.map.tsv`: the Hebrew's 2:1–2, 12:1, 14:1 seams).
- **Quotation conventions**: the Lord's words to Hosea quoted in the narrative (1:2–11, 3:1, 3:3); the oracle unquoted, *inquit Jōva* inside it the book's voice; words given as speech inside it quoted (2:5, 2:7, 4:18,
  6:1–3, 8:2, 10:3, 10:8, 13:2, the prayer 14:2–3); reported speech and predicates unquoted (7:2, 9:7, 12:8, 13:10, 14:3 *deōs nostrōs*). 17 “, balanced.

## Calls made (for Nathan's later reading)

1. **Printed text** (`hos-orig-fixes.md`, applied to `text/orig/HOS.usfm`, each seen on the page by Claude): 4:1's stray `\p` removed (the drop capital beside three lines, no indent); 6:2 (1738's numbering) *fauciauit* →
   *sauciauit* (long *ſ*, as *ſanabit* beside it).
2. **The edited text's words** (`hos-draft-fixes.md`): 1738's misprints read as the word meant, with 1573: 2:4 *na os* → *natos*, 4:8 *eorumqueculpa* → *eorumque culpa*, 4:15 *commitat* → *committat*, 5:1 *aussa* →
   *caussa* (→ *causa*), 5:5 *etIsraelita etEphraimita*, 5:9 *inIsraelitarum* split, 9:11 *concePtu* → *conceptu*. Kept: 7:1 *disspoliant* (1573 *dispoliant*; no rule), 10:14 *Salmam* (1738 clear; 1573's OCR *Salman*, page not
   seen), 8:10 *fato*.
3. **Spelling rule added** (`data/rules/orthography.tsv`, decision 30's standing rule): *comta* → *compta* (1573 *compta*; Gaffiot *cōmō*). Gaps left: *disspoliant*; the settled books' mixed *īdemque*/*idemque* (masculine)
   and *rugient-*/*rūgient-* (p3).
4. **Notes** (`hos1-14-phase2/notes.md`, applied): **13:14** the versions' *ubi … ō mors?* that Paul follows (1 Cor 15:55); **14:2** the versions' *frūctum labrōrum* (Heb 13:15) with Castellio's own sense from his annotation;
   **12:4** who weeps at Bethel (the angel in Castellio, Jacob in the moderns). **Left out**: 4:7 (one clause), 7:14 (the NRSVue marks no departure); near the bar 5:13/10:6 *Jarebus*, 6:5, 6:7, the Christian margins (1:10–11,
   6:2), 12:14's *1. edit.* footnote (for `docs/editions.md`). New citation forms *Cor. I* and *Hebr.*, as the settled *Rēg. I*, *Paral. I*.
5. **Macrons by the proofreaders** (forms rows): 5:3 *nōvī*, 6:3 *ēnītēmur*, 7:11 *fatuī*, 10:8 *tribulī*, 10:13 *Arātis*, 11:10 *rūgientem*, 12:14 *Ephrāimīta*, 1:2 *Jōvā*, 2:2 *intermammiō*; 10:14 *Bētharbēl* (a doubt,
   by analogy with *Bēth-* and *Bēthēl*); and Claude's 4:8 *culpā*, 5:1 *causa*, 5:5 *Ephrāimīta*. Names with no settled form left as Castellio's: *Gomeram*, *Diblami*, *Jezrælem*, *Jarebum*/*Jarebo*, *Baale*, *Salmam*.
6. **Asterisks**: 1738's nineteen asterisks are Castellio's annotations *IN OSEAM* (1554 canvas 862), as Daniel's; not in the edition or `text/orig`.
7. **Found in passing**: Ezekiel 48:22 *Beniamiticos* → *Benjamīticōs* (`ezek-48-22-beniamiticos.md`, applied; gold rebuilt).
