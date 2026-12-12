# Wisdom 1–19, phase 2: the edition

*2026-12-12. Decision 85's phase 2 (PLAN.md §4) for the fourth book of the Apocrypha in Castellio's order (decision 93), after phase 1's
approval 2026-12-12 (`wis1-19-transcription.md`, decision 90). Gate 2: the book settled → `text/WIS.usfm`. The work: `wis1-19-phase2/`
(`STATUS.md` every call; `MAPS-BRIEF.md`, `maps.md`; `BRIEF.md` and the verse readers' `r1.md`–`r4.md`; `claude-layout.tsv`;
`notes-brief.md`, `notes.md`; `PROOF.md`, `p1.md`; `merge.py`), `wis1-19-draft-fixes.md` (§1–2), `wis-orig-fixes.md`.*

## State

- **The edition** (`text/draft/WIS.preview.usfm` until settled; `data/decisions/Wis.layout.tsv` 434 rows, `Wis.forms.tsv` 190): 1738's
  own numbering (434 verses; decision 90, not versified), **set as verse throughout on the WEB's lines** (the WEB, which prints the
  whole book as verse, standing in for the BSB the canonical books followed; 419 `\q1`, 675 `\q2`, 41 stanza breaks), the Latin's own
  clauses where they fall otherwise; 1738 prints prose, its paragraphs the chapter openings. Three speeches quoted: the ungodly
  (2:1–19), the wicked repenting (5:4–13), Solomon's prayer (9:1–19, 8:21's stop made a colon before it); “ reopens after a stanza break
  inside a speech (2:6, 5:10). 12:12 is the narrator's own question in Castellio (no speech). Decision 91's punctuation rules applied.
- **Castellio's *L.* … *G.* marks** (22, in 11 passages) dropped, their words kept (draft fixes §1), as Tobit's and Judith's decision
  92; the printed text keeps them; the head note explains them.
- **Numbering maps**: the Vulgate (47 rows; Vulgate 6:23 with no counterpart), Brenton's Septuagint and the WEB (43 each; the WEB's old
  KJV placeholder replaced) mapped to 1738's ids (`maps.md`); no crossings; the others' 8:1 is 1738's 7:30.
- **Proofread** (p1, all nineteen chapters): every word difference from 1738 an approved rule or a listed fix; no mark left; no u/v or
  long-ſ slip left; the four readers' conventions agree across the seams; 42 forms rows (fourth-declension *-ūs* in 14 places, cases,
  *regis*/*rēgis*, *latēre*, *mālō*, *īdem*). About 190 preview macrons corrected in all.
- **Title**: `\mt1 Solomōnis Sapientia`, `\toc1 Solomōnis Sapientia`, `\h`/`\toc2` *Sapientia*, as Proverbs' *Solomōnis Prōverbia*
  (1738: *SOLOMONIS SAPIENTIA.*).

## Calls made (for Nathan's later reading)

1. **The edited text** (`wis1-19-draft-fixes.md` §2, `wis-orig-fixes.md` items 2 and 5, decision 30's standing rule): 2:12 *peccata*
   (1738 *peccatas*; the Greek ἁμαρτήματα); 7:7 *nihili facio* (1738 *nihil*; 1750 and Wikisource *nihili*); 9:17–18 *dederis* whole in
   9:17 (split at the page turn's verse number); 19:12 *sontes* (long ſ read as f; seen on the line sheet); 19:15 *vero* (*ve* / *ro*
   across a line, no hyphen). Kept as printed: 7:1 *primigeno* (1750 the same), 7:23 *mentium* (1750, Wikisource *mentis*; both parse),
   15:17 *sunt* (1750 the same), 17:9 *aerem*.
2. **Rules added** (decision 30; `assimilation-classical.md`'s keys, Nathan 2026-11-30): *appetentiæ*, *appetentiam*, *appetendīs*,
   *aspectābilibus*, *aspectuī*, *appellārent*, *allēctum* (14:19, from *alliciō*; the settled text has *allēctus* 4×), and
   *intellegamque* (decision 37). *adscīscere* (8:10) stays: its key keeps *ad-* (Nathan's rejection of 2026-11-30).
3. **Lower-case false gods** (Claude, `claude-layout.tsv`): *deus*/*deum* for an idol at 14:8, 14:15, 15:8, 15:16, as the settled books
   write *deus*, *deōs* (Judges, Isaiah, Daniel, Judith). God addressed as *pater* (14:3) lower case, as Isaiah 63:16. Personified
   *sapientia* lower case throughout, as 1738, the readers and the settled Proverbs 8–9.
4. **The readers' calls** (`STATUS.md`): 1:15 a semicolon where the *L.* stood (*immortālis est; injūstitia*); 15:16 a full stop after
   *fingere* (1750, Wikisource; 1738's own capital *Sed*); 9:10–12 one sentence; 16:22–23 one sentence; 10:15 Castellio's colon kept.
5. **Edition history** (`docs/editions.md`, "Wisdom in 1554 and 1573"): 1738's 44 footnotes are Castellio's own margins (1573 canvases
   448–457; the first five in 1554); no annotation or preface on Wisdom in 1554 or 1573; 1573 prints an *Argumentum* 1738 omits; 1573's
   errata one entry (17:18). From MDZ's OCR, no page image seen.

## For Nathan

1. **Castellio's marks dropped, one head note** (as Tobit's and Judith's decision 92)? **Recommended.**
2. **Two notes** (`wis1-19-phase2/notes.md`): 1:1 the head note (his *admonitio*: Wisdom not extant in Hebrew, translated from the Greek,
   what the Latin has more marked *L.*; eleven places); 17:6 *quæ nōn cernēbantur*, his *non* (marked *L.*) against the Vulgate's
   *æstimābant dēteriōra esse quæ vidēbantur* and the Greek's the same. **Recommended: accept both.** Left out near the bar: 1:15
   *injūstitia autem mortis est conciliātiō* (marked *L.*, in neither the Clementine nor the Greek; no witness found), the 7/8 seam,
   Vulgate 6:23, the small differences in `maps.md`, the famous places (no departure from either source), 16:22's margin on the manna
   (decision 67). Do you know which Latin text Castellio used for Wisdom (one with 1:15's clause)?
3. **The printed text** (`wis-orig-fixes.md` items 1, 3, 4): 9:17–18 *dederis* (a division, the words as printed), 19:12 *sontes*
   (long ſ misread), 19:15 *vero* (a line break read as a space). **Recommended: accept** (as Isaiah's and Daniel's long-ſ fixes).
4. **1573's *Argumentum in Solomonis Sapientiam***: **recommended: leave it to the front matter for now**, as Tobit's, 3 Esdras's and
   Judith's.
5. **Settle Wisdom** (the notes applied, title as above; gold rebuilt; the draft and preview removed; ledger `settled`; a site build)?
   **Recommended.**

**Decision:** all five items as recommended (Nathan, 2026-12-12: "Yes, as recommended"): the marks dropped with one head note,
the two notes accepted (1:1, 17:6), the three printed-text fixes applied to `text/orig/WIS.usfm` (9:17–18 *dederis*, 19:12
*sontes*, 19:15 *vero*), the *Argumentum* left to the front matter, the book settled → `text/WIS.usfm` (decision 103).
