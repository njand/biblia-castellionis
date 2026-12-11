# Judith 1–16, phase 2: status and calls (2026-12-11)

Printed text approved by Nathan 2026-12-11 ("Approve, phase 2"), `text/orig/JDT.usfm`.

## Done

- **propose** → `data/review/jdt1-16-chNN.md`, `text/draft/JDT.preview.usfm` (344 verses; no BSB, so no quotation marks or
  paragraphs from it). **notes** → `data/review/jdt-notes-candidates.md` (Castellio's marks in 94 verses).
- **Draft fixes** (`../jdt1-16-draft-fixes.md` §1, applied): Castellio's 241 *L.*/*G.* marks dropped, their words kept (Tobit's
  decision 92 applied to Judith, under "Approved for now"; to confirm in the edition summary).

- **Maps** (`maps.md`): `Jdt` rows in `vulgate.map.tsv` (112), `lxx.map.tsv` and `web.map.tsv` (92 each); one source verse unaligned
  (Vulgate 8:14); four crossings, all in the Vulgate (3:2–5, 10:17–19, 13:27–14:5, 14:9–12).

- **r1** (1–5: 84 layout, 64 forms; `r1.md`): the king's charge 2:5–8 “…‘…’” as the settled edicts; Achior's speech 5:5–24 in four
  paragraphs reopening “; *Olofernēs*, *Achior* and *Betulia* bare. Draft fix §2 1:15 *convivia* (applied); rule *adparebant →
  apparebant* added (decision 30's standing rule). *Surios* 3:1 kept (1750 the same; the Greek's Sur).
- **r2** (6–9: 105 layout, 73 forms; `r2.md`): r1's conventions; Judith's speech 8:10–27 and prayer 9:2–16 paragraphed, reopening “;
  1738's one indent (6:14) moved a sentence on, to *His dictis*. Draft fixes §3 (7:23 *clade*, 7:28 *siluerunt*, 6:14 *Betuliam*,
  applied); rules *adscensibus*, *adpareret* added. Names *Jūditha*, *Oloferniānī*, *Gothoniēlis* (Castellio's form, not the settled
  *Othonīēl*), *Nathaniēlem* kept as printed. ~35 preview macrons corrected (ablatives; *suā*, *Īdem* for neuter *idem*).
- **r3** (10–13: 84 layout, 77 forms; `r3.md`): draft fixes §4 (10:9 *voce*, 12:19 *clarissimus*, 13:12 *deseruerit*, applied); a
  check of the draft's other *-lv-*/*-rv-* words found no more broken perfects. Judith's silent prayer 13:5–6 quoted (as the WEB);
  10:9 *“Utinam,” … dixerunt* as Neh 8:6; 10:19 `?` after *pugnemus* (the Greek and the Vulgate); *ititābō*, *ititābat* unknown to
  every source, marked by the first conjugation; ~45 preview macrons corrected.
- **r4** (14–16: 71 layout, 42 forms; `r4.md`): the song 16:1–18 as verse, quoted, six stanzas; draft fixes §5 (16:1 *Ordimini*,
  15:5 *juberentque, ut*, 16:23 *manumisit*, applied); 16:1 also corrected in the printed text (`../jdt-orig-fixes.md`, applied):
  `ocrdraft.drop_capital` had split *ORdimini* as the interjection O, now fixed (`_word_start`); rule *contemtorem* added.
- **Merged** (`merge.py`): `data/decisions/Jdt.layout.tsv` 344 rows, `Jdt.forms.tsv` 256; `propose` re-run: 73 “, 2 ‘, balanced.

## Calls (Claude, under "Approved for now")

- r1's conventions accepted for the whole book; *Esdrēlōnis* (1:9) and *Esdraēlōnem* (3:12, 4:5) kept as 1738 spells them.

## In progress

- Done: notes (two proposed), proofread (46 forms; rules added; settled slips → `../settled-slips-jdt-proof.md`); edition summary
  `../jdt1-16-edition.md` for Nathan.
