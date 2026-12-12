# Wisdom 1–19, phase 2: the verse readers' brief (2026-12-12)

Phase 2 of decision 85 (PLAN.md §4) for Wisdom, done as Tobit's, 3 Esdras's and Judith's were. Repo (Windows):
`C:\Users\nathanjamesanderson\Documents\biblia-castellionis`. **Read first**: `CLAUDE.md`, `brief.md`, **`data/review/jdt1-16-phase2/BRIEF.md`**
(and the briefs it points to: their rules apply unchanged except as below), the calls made for Judith (`data/review/jdt1-16-phase2/STATUS.md`,
`data/review/jdt1-16-edition.md`), and **`docs/style-rules.md`** (decision 91: punctuation, capitals and paragraphs to modern Latin
editions' standards; apply them to every verse you read, in this same pass). For verse, read how the settled books set theirs:
`text/PRO.usfm` and `text/ECC.usfm` (Solomon's books), `text/TOB.usfm` chapter 13. Row formats: `data/decisions/Jdt.layout.tsv`,
`Jdt.forms.tsv`. Date every note 2026-12-12. **Save as you go**: write your files a chapter at a time.

## What is different about Wisdom

- **Numbering**: 1738's own (decision 90), 434 verses, no verse 0 (Wikisource's the same). No KJV, **no BSB**. Layout row ids are
  `Wis.C.V` in 1738's numbering. The Vulgate (`sources/parallel/vulgate/Wis.tsv`), the Greek (`sources/parallel/lxx/Wis.tsv`, Brenton)
  and the WEB (`sources/parallel/web/Wis.tsv`) are numbered a little otherwise: `data/review/wis1-19-phase2/maps.md` gives the seams,
  and `pipeline.parallel.aligned(key, 'Wis')` reads the maps.
- **Verse, on the WEB's lines.** The WEB sets the whole book as verse (its `layout` column: `\q1`/`\q2` lines, `b` stanza breaks);
  the BSB's lines are what the canonical books followed, and here the WEB stands in for it. Set Wisdom as verse throughout, following
  the WEB's line and stanza divisions where the Latin's clauses fall the same way, the Latin's own sense lines where they don't (say
  where). 1738 prints prose; its chapter openings are the paragraphs (`text/orig/WIS.usfm`); stanza breaks (`\b`) where the WEB has
  them and the sense agrees. If a stretch reads as plain prose in the Latin (the WEB's chapters 11–19 narrate much), say what you did
  and why.
- **Castellio's *L.* … *G.* marks are already dropped** (`data/review/wis1-19-draft-fixes.md` §1, decision 92); the printed text keeps
  them; a head note will explain them. Check that no word went with a mark. Two misprints are already corrected there (§2: 2:12
  *peccata*, 7:7 *nihili facio*).
- **Quotation marks**: words spoken are quoted, nested ‘…’; a new stanza or paragraph inside a speech reopens with “ (Ezekiel 4:9's
  convention). The speeches: the ungodly (2:1–20), the wicked repenting (5:3–13), Solomon's prayer (chapter 9, from 8:21's *dixi*?),
  12:12's questions, and any other the Latin has; reported thought unquoted. Where the speech begins and ends, judge from the Latin;
  the WEB (which quotes 2:1, 2:6, 5:3, 9:1, 12:12) is a lead.
- **Names**: few (Egypt, the Red Sea, Israel's patriarchs unnamed …); give the settled books' forms and macrons where they have them,
  Gaffiot's (`python -m pipeline latin macron WORD`) otherwise, and list them. Lower-case names and adjectives as printed (*ægyptii*
  …) are capitalised in the edition.
- **Misprints and readings kept as printed** (`data/review/wis1-19-transcription.md` item 8): 7:23 *mentium* (others *mentis*), 7:1
  *primigeno*, 15:16 *fingere,*, 17:9 *aerem*, 17:14 *caussæ*, the worn stops. Decide each with evidence (1750
  `sources/archive/1750/text.txt`, Wikisource `data/witnesses/wikisource/Wis.tsv`, the Vulgate, the Greek) and list it for Claude to add
  to the draft fixes; do not edit the draft. Spelling (*caussæ*, *adparet*) is the orthography rules' business, not a misprint.
- **Footnotes** (44, glosses and summaries) are in the printed text's read lines only, not the edition; ignore them unless one shows
  a word of the text is wrong.

## Inputs

- `text/draft/WIS.usfm` (the draft), `text/draft/WIS.preview.usfm` (macrons and spelling by the approved rules),
  `data/review/wis1-19-chNN.md` (propose's flags), `text/orig/WIS.usfm` (the printed text, approved, never edit),
  `data/review/wis1-19-transcription.md`.

## Output (in `data/review/wis1-19-phase2/`)

Only your own files: `rN-layout.tsv`, `rN-forms.tsv`, `rN.md` (columns as Judith's), written a chapter at a time. Every verse of your
chapters gets a layout row (its words exactly the draft's: `merge.py --partial` checks this; run it before you finish). In `rN.md`: the
conventions you applied (verse lines, stanzas, speech), the names table, the misprints, the style-rules calls worth Claude's eye. Be
economical: one script that prints each verse beside the Vulgate, the Greek, the WEB's layout and the preview. Do not run `propose`;
edit nothing else. Scratch outside the repo. Final message: rows written and the judgment calls for Claude to see, in a few lines.

| id | chapters |
|---|---|
| r1 | 1–5 |
| r2 | 6–10 |
| r3 | 11–15 |
| r4 | 16–19 |
