# Wisdom 1–19, phase 2: status and calls (2026-12-12)

Printed text approved by Nathan 2026-12-12 ("Approve, phase 2"), `text/orig/WIS.usfm`.

## Done

- **Draft fixes** (`../wis1-19-draft-fixes.md`, applied): §1 Castellio's 22 *L.*/*G.* marks dropped, their words kept (decision 92 as
  for Tobit and Judith; to confirm in the edition summary); §2 two misprints, 2:12 *peccata*, 7:7 *nihili facio*.
- **propose** → `data/review/wis1-19-chNN.md`, `text/draft/WIS.preview.usfm` (434 verses; no BSB, so no quotation marks or
  paragraphs from it). **notes** → `data/review/wis-notes-candidates.md` (warns until the maps are checked).

- **Maps** (`maps.md`): the Vulgate's 47 rows, the Greek's and the WEB's 43 each (the WEB's KJV placeholder replaced), in
  `data/versification/*.map.tsv`; no crossings; Vulgate 6:23 unaligned; 8:1 of both sources = 1738's 7:30. `notes Wis` re-run: the
  warnings gone.
- **Verse readers** r1 (1–5), r2 (6–10), r3 (11–15), r4 (16–19) (`BRIEF.md`; `rN.md`): verse throughout on the WEB's lines, its
  stanza breaks kept but for 11:2 and 19:13 (its numbering), one added at 5:14; speech quoted at 2:1–19, 5:4–13, 9:1–19 (8:21's stop a
  colon); 12:12 not a speech in Castellio. Merged (`merge.py --write`): `data/decisions/Wis.layout.tsv` 434 rows, `Wis.forms.tsv` 148.
  `propose` re-run: 419 `\q1`, 675 `\q2`, 41 `\b`; two “ reopenings at 2:6, 5:10 (the convention).
- **Claude's calls** (`claude-layout.tsv`): a false god lower case, *deus*/*deum*, at 14:8, 14:15, 15:8, 15:16 (the settled books write
  *deus*, *deōs* for idols: Judges, Isaiah, Daniel, Judith); r2's and r4's rows re-keyed after the draft fixes below.
- **`../wis-orig-fixes.md`**: 9:17–18 *dederis* split at the page turn's verse number; 19:12 *fontes* → *sontes* (long ſ, seen on
  sheet 107); 19:15 *ve ro* → *vero* (line break, no hyphen). Applied to the draft (items 2, 5); to `text/orig/` (items 1, 3, 4) on
  Nathan's word, in the edition summary.
- Readers' calls kept: 1:15 a semicolon where the *L.* stood (*immortalis est; injustitia*); 7:23 *mentium* kept (1750, Wikisource
  *mentis*); 15:16 a full stop after *fingere* (1750, Wikisource; 1738's own *Sed*); 15:17 *sunt* kept; 16:22–23 one sentence.

- **Notes** (`notes.md`): 1:1 head note, 17:6 his *non* (the Vulgate quoted exactly by Claude); left out 1:15, the 7/8 seam, Vulgate
  6:23, 16:22's margin. `docs/editions.md` "Wisdom in 1554 and 1573" written.
- **Proofread** (`p1.md`): 42 forms rows, no layout rows; eight spelling rules added by Claude (`appet-`, `aspec-`, `appel-`,
  `allēctum`, `intellegamque`; `assimilation-classical.md`'s keys); merged (190 forms rows) and `propose` re-run.
- **Title** `\mt1`/`\toc1` *Solomōnis Sapientia*, `\h`/`\toc2` *Sapientia*. The preview parses (19 chapters, 434 verses).

## Next

- Nathan: `../wis1-19-edition.md`. On his word: the notes applied, `wis-orig-fixes.md` items 1, 3, 4 to `text/orig/`, the book settled,
  a site build.

## Settled

2026-12-12: Nathan "Yes, as recommended" (decision 103). notes.md applied to the preview (2 ok), wis-orig-fixes.md items 1, 3, 4 applied to `text/orig/WIS.usfm` (4 ok); preview → `text/WIS.usfm`; draft and preview removed; gold rebuilt (434 verses); ledger settled; tests 245 OK; site built (sapientia/, Vulgate, Greek and WEB offered).
