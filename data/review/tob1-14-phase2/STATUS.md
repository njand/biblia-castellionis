# Tobit phase 2: where it stands

Begun 2026-12-09 on Nathan's "Tobit phase 2", after the printed text was approved (decision 90).

- Decision 92 (Nathan): marks dropped with one note; the 13:6 remark to a note. `../tob1-14-draft-fixes.md` §1–4 applied to
  `text/draft/TOB.usfm` (§4 from r1: *cujusdam*, *Nathanem*, *salvi*).
- Maps: `maps.md` (Vulgate, LXX, WEB → 1738's numbering; tests pass). The brief `MAPS.md` was overwritten by the report
  (`maps.md`: one file on Windows).
- Verse readers (`BRIEF.md`): r1 (1–5, verse 0) done, 137 layout and 115 forms rows; r1's layout rows brought to §4's words.
  r2 (6–10), r3 (11–14) one at a time.

## Claude's calls on r1's questions (2026-12-09)

1. **`\qt` in Tobit**: kept. Castellio quotes scripture by name or formula (*ita dicitur:*, *his verbis:*, *habet scriptum
   illud:*) at 1:29, 2:6, 2:10 and 4:12, the same case the NT's `\qt` marks; the first `\qt` outside the NT. r2/r3: the same
   for any further formula-introduced quotation.
2. **Quoting**: r1's conventions accepted (Tobit's narration unquoted; 4:3 the thought quoted; 1:26's direct turn quoted;
   the charge 4:4–25 one quotation in five paragraphs).
3. **Paragraphs**: accepted, with the `\p` inside 2:17 (as Dan 3:23).
4. **No comma after a sentence-opening connective before a clause** (*Jam vero dum*, *Nam quum*): accepted, as modern
   editions' *nam cum*; for r2/r3 too.
5. **Names**: *Tōbæus* (the father) accepted; *Ragūēl* (settled); *Gabēl*; *Ragēnsis*; **1:30–31 *Ēsaraddōn*, the settled
   form (decision 88, one form per name)**, not *Ēsarhaddōn*: r1's forms rows to be changed at the merge; *Sara* stays
   unmarked as settled (a book-wide question for the audit, not Tobit's).
6. **Misprints**: §4 (above). *si salveo* (5:14) kept, the answer to *Salve*.
7. **Preview**: the phrase rule *me cum → mecum* (approved, Matt 12:30) joins *mē cum* at 1:23 and 3:13, where *mē* belongs to the
   verb; to be kept apart at the merge (settled Num 25:12 *dīc, mē cum eō* is the precedent). 2:11 *innāta* accepted.

## Claude's calls on r2's questions (2026-12-09)

r2 (6–10) done: 98 layout and 80 forms rows.

1. **6:14 and 10:2 *venirent***: kept (good Latin after the historic perfect; 10:2 all witnesses agree). 1750 and Wikisource
   read *venerint* at 6:14; the printed text is the authority.
2. **7:11's indent inside Castellio's parenthesis (7:10–14)**: kept, his own break (decision 91 puts Castellio's breaks first).
3. **8:8 `\qt`** on Genesis 2:18 after *tu dixisti:*: kept, the same case as r1's four (scripture quoted as scripture).
4. **10:5** the lament split at *posteritatis!*, **7:2** `?` → `!`, and the eight added paragraphs: accepted.
5. **7:10 and 9:12 stops** taken out in the layout rows only: accepted (style rules; the printed text keeps them).
6. ***miseritus*** at 7:21 and 8:10 is the approved rule (*misertus → miseritus*, Nathan 2026-11-13), not a fault.
7. **6:22 *eā***: r2's forms row is for the first *ea* only (*cum eā*); the merge must leave *nam ea* alone.
8. For the notes reader: in 10:17–19 Castellio's masculine participles make Raguel speak the farewell the Greek gives Edna.

## Merge so far (2026-12-09)

- `merge.py --partial --write`: r1 and r2 into `data/decisions/Tob.layout.tsv` (235 rows) and `Tob.forms.tsv` (195); `propose`
  rerun: 112 “, 3 ‘, 5 `\qt`, balanced (its three “may be reported speech” flags at 4:12, 5:3, 8:8 are r1/r2's deliberate ‘…’).
- `../tob1-14-draft-fixes.md` §5 applied (1:30–31 *Esaraddon*, decision 88); r1's rows changed to match.
- `data/rules/exceptions.tsv`: Tob.1.23 and Tob.3.13 *me cum* kept apart (as Num 25:12); the preview now has *mē cum* at both.
- Next: r3 (11–14), then the merge without `--partial`, the notes reader (after the 04:00 UTC reset), a proofreader.

## Claude's calls on r3's questions (2026-12-09)

r3 (11–14) done: 95 layout and 57 forms rows; chapter 13 verse from 13:2 to 13:23 (quoted, `b q1` after the prose 13:1).

1. **13:5 `\qt`** on *ut est in illa sententia:* (the saying *Beneficentia a morte vindicat*): kept, as calls 1 and r2's 3.
2. **13:19–20 `!`** with capital *Nam*, 13:6 *Amen, amen.*: accepted (style rules 2.5).
3. **11:10 full stop, 12:13 semicolon** where 1738 has none: accepted.
4. **Misprints**: `../tob1-14-draft-fixes.md` §6 applied (13:5 *beneficentia*, 14:15 *inductus*); r3's rows changed to match.
5. **14:14 *Achiacharus*** beside 1:30–31 *Aquicar*: kept as printed (his Greek part beside his Hebrew part); the notes reader to
   weigh a note saying they are one man (decision 88's "who is who"). *Achior*, *Nabathus*, *Acrim* unmarked: accepted.
6. ***allēlūia***: r3's forms row changed from *allēlūja* to the settled *allēlūia* (Psalms, Revelation); the preview has
   *Allēlūia* at 13:22.

## Merge (2026-12-09)

`merge.py --write` (all three readers): `data/decisions/Tob.layout.tsv` 330 rows (one per verse with 1:0), `Tob.forms.tsv` 252;
no problems. `propose` rerun: 131 “, 6 ‘, 6 `\qt`, balanced; its six "may be reported speech" flags are the readers' deliberate ‘…’.
Next (after the 04:00 UTC reset): the notes reader (with the one note on the marks, the 13:6 remark, 10:17–19, Aquicar/
Achiacharus, and the passages only Castellio has, `maps.md`), then a proofreader, then `tob1-14-edition.md`.

## Notes and proofreading (2026-12-10)

- `notes.md` (notes reader, ~7% of a window): five notes, **accepted by Nathan** (decision 93): 1:0 head note on the marks (from
  Castellio's own preface in 1554/1573), 13:6 his remark, 3:7 *Sara*/*Zara* (his margin), 4:19 his annotation on the graves, 14:14
  *Aquicar* = *Achior* = *Achiacharus*. Apply lines check against the preview (5 ok); applied on settling.
- Decision 93 also: his long parentheses kept; the Apocrypha in Castellio's printed order (3 Esdras before Tobit in 1554, 1573, 1738).
- Still to ask Nathan in the edition summary: whether to print his *In Tobiam praefatio interpretis* (1554, 1573; 1738 omits it).
- Proofreader p1 (`PROOF.md`) launched 2026-12-10.
