# Ecclesiastes phase 2: where it stands

Begun 2026-12-03, straight after phase 1's approval (Nathan: "Yes, approve", then "Continue").

Done:
- `../eccl1-12-draft-fixes.md`: §1 applied to `text/draft/ECC.usfm` (6:12 *transigit*, 10:8 *anguis*, both 1573's);
  §5 (5:12 *parum*, 1573 and 1750) waits on Nathan. (`review apply --items 1 2` applied §5's item 1 too, since items
  are numbered by section: undone by hand the same minute.) 1573's hOCR for canvases 440–445 cached in
  `sources/mdz-1573/`.
- `python -m pipeline propose Eccl 1-12` → `../eccl1-12-ch01.md` … `-ch12.md`, `text/draft/ECC.preview.usfm` (222
  items); `python -m pipeline notes Eccl` → `../eccl-notes-candidates.md`.
- `BRIEF.md` for the verse readers; `notes-brief.md` for the notes reader. The quota checked before each reader
  (5-hour 43%, week 93% at the start; the week resets 2026-12-03 07:00 UTC).

| id | chapters | state |
|---|---|---|
| r1 | 1–6 | done (2026-12-03; 114 layout, 38 forms; 1:2 quoted around *inquit concionator*, 2:1 and 2:15 quoted (*Age*, *Quum*, *Atque* capital as 1573), 1:10, 1:16, 2:2, 3:17–18, 4:8, 5:6, 6:3 unquoted (no speech verb or reported); stops from 1573's page images: 1:13 *gratia)* (1738's full stop dropped) and 1:14 *considerandis*, 2:23 *quum*, 6:7 *inexplebilis.* (1573, *Nam* capital as 1738); prose on the BSB's paragraphs where Castellio's sentences begin, verse at 1:2–11, 1:15, 1:18, 2:14, 3:1–8 etc.; forms 1:5 *occidit* (sets), 1:15 *dēfectūs*, 2:4 *Magnifica*, 3:1 *Sua*, 4:6 *vola*, 2:19 *ne*, 5:3 *intervenit*, 6:3 *modo*, ablatives; spelling gaps *adplicuissem, adpellabam, adspectio*; for Nathan maybe 4:8 *et cui laboro ego …?* unquoted; `r1.md`) |
| r2 | 7–12 | done (2026-12-03; 108 layout, 46 forms; 12:8 and 7:27–29 quoted round the parenthesis *(inquit concionator)* as one quotation (Job 1:8, Esth 6:10); 7:10, 7:23, 8:4, 9:16, 12:1 unquoted; 7:19 `q1` lower case running on from 7:18 (1573 *omnia , Sapientem*); 11:2 *in* lowered (1573); 9:1, 11:1 the draft's `\\nb` made `p`/`q1`; forms *cōnsequeris* 9:9, *injūria* 7:7 (subject), *ēditur* 8:11, *catēna, urna, currus* 12:6, *Pigritiā, inertiā* 10:18, *sēminā* 11:6, *inrītābilitās* 7:9; found: 9:11 *interuenire* (the draft's u/v: draft fix §1.3), spelling gaps *tentavi*, *contemta*; `r2.md`) |
| notes | 1–12 | done (2026-12-03; `notes.md`: one note proposed, **2:25** kind A (the moderns' "apart from Him" against the Hebrew's "more than I", which Castellio keeps; 1554 the same); left out near the bar with only-if Apply lines: 10:17 *rēx cānōs habet*, 3:11 *vītam*, 12:6 *Hæc quatuor ego non intelligo* (his 1554 margin); 9:2, 4:13, 8:10 none; 1554 has four annotations on Ecclesiastes (canvas 842: the book, 3:1, 3:11, 8:10, where 1738's three asterisks stand), 1573 prints the three after chapters 3 and 8; 1738's footnotes are 1554's margins; 1554 *parũ* at 5:12 (draft fix §5); `docs/editions.md` section renamed *Ecclesiastes in 1738, 1554 and 1573*. Its preview form remarks were all settled by the merge (checked by Claude); its Apply line `ok` after the merge) |
| p1 | 1–12 (proofreader) | done (2026-12-03; `p1.md`: 2 layout rows (1:11 three lines; 4:8 the man's question quoted, r1's alternative), no forms; every word against 1738 an approved rule or a listed fix; no misreading; found the settled Matt 6:27 *sōlicitūdine* (`../settled-fixes-eccl.md`)) |

**r1 done 2026-12-03** (week 94% → 96%). Spelling gaps: Claude scanned the whole preview against decision 89's keys
(`../assimilation-classical/decisions.tsv`): five words, all assimilated keys, added as word rules to
`data/rules/orthography.tsv` (*adpellabam, adplicuissem, adplicare, adpulissem, adspectio*; "Ecclesiastes (Claude,
2026-12-03)"); `propose` rerun. `merge.py` (from Proverbs') checks r1's rows: no problems.

**Paused 2026-12-03 (UTC ~03:45) at 96% of the week** (resets 07:00 UTC). Next: r2 (7–12) and the notes reader, then
merge, `propose`, the proofreader p1, the names, the edition summary `../eccl1-12-edition.md`.

Resumed 2026-12-03 before the weekly reset (Nathan: use the quota up, nothing lost): r2 and the notes reader launched
together, each saving as it goes. **r2 done**: draft fix §1.3 *intervenire* (9:11) applied by hand to the draft and
carried into r2's row (`merge.py` `CLAUDE`); word rules *tentavi → temptavi*, *contemta → contempta* added. **Merged**
(`merge.py --write`): 222 layout rows, 84 forms rows in `data/decisions/Eccl.layout.tsv`, `Eccl.forms.tsv`; `propose`
rerun: all 222 items `ok`, quotation marks balanced. Proofreader p1 launched (`PROOF.md`).

**p1 done; merged** (222 layout, 84 forms), `propose` rerun: 222 items `ok`, the note `ok`, quotation marks balanced.
Names as settled (*Dāvīdis, Hierosolyma, Isrāēlītārum*). **Edition summary written 2026-12-03**: `../eccl1-12-edition.md`
(8 points for Nathan); `../settled-fixes-eccl.md` (Matt 6:27); ledger Eccl.1–12 `in-review`. Phase 2 waits on Nathan.

**Settled 2026-12-03** (Nathan: "Add 10:17's note too", to "Settle Ecclesiastes with the summary's recommendations?"):
§5 applied (5:12 *parum* in the draft; `merge.py` `SECTION5 = True`), `propose` rerun (222 `ok`); `text/ECC.usfm` built
from the items on a copy of the draft (identical to the preview), then `notes.md`'s two notes (2:25; 10:17 moved to §A
as item 2), titled *Ecclēsiastēs / hoc est, Cōntiōnātor*; `../settled-fixes-eccl.md` applied (Matt 6:27); gold rebuilt
(Eccl, Matt); ledger settled; `text/draft/ECC.usfm` and its preview removed (the scripts here no longer run: they read
the draft). The site builds (`build/site/ecclesiastes/`).
