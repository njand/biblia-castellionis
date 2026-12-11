# Judith 1–16, phase 2: the verse readers' brief (2026-12-11)

Phase 2 of decision 85 (PLAN.md §4) for Judith, done as Tobit's and 3 Esdras's were. Repo (Windows):
`C:\Users\nathanjamesanderson\Documents\biblia-castellionis`. **Read first**: `CLAUDE.md`, `brief.md`, **`data/review/tob1-14-phase2/BRIEF.md`**
and **`data/review/1esd1-9-phase2/BRIEF.md`** (and the briefs they point to: their rules apply unchanged), the calls made for those books
(`data/review/tob1-14-phase2/STATUS.md`, `data/review/1esd1-9-phase2/STATUS.md`), `data/review/tob1-14-edition.md`,
`data/review/1esd1-9-edition.md`, and **`docs/style-rules.md`** (decision 91: punctuation, capitals and paragraphs to modern Latin
editions' standards; apply them to every verse you read, in this same pass). Row formats: `data/decisions/1Esd.layout.tsv`,
`1Esd.forms.tsv`. Date every note 2026-12-11. **Save as you go**: write your files a chapter at a time.

## What is different about Judith

- **Numbering**: 1738's own (decision 90), 344 verses, no verse 0 (Wikisource's numbering is the same). No KJV, **no BSB**. Layout row
  ids are `Jdt.C.V` in 1738's numbering. The Vulgate (`sources/parallel/vulgate/Jdt.tsv`), the Greek (`sources/parallel/lxx/Jdt.tsv`,
  Brenton) and the WEB's English (`sources/parallel/web/Jdt.tsv`) are numbered otherwise and are different recensions: match by content
  (`data/review/jdt1-16-phase2/maps.md`, when written, gives the seams; `pipeline.parallel.aligned(key, 'Jdt')` once the maps exist;
  the phase 1 readers' notes `data/review/jdt1-16-readers/reader-NN.md` list them too).
- **Castellio's *L.* … *G.* marks are already dropped** from the draft (`data/review/jdt1-16-draft-fixes.md` §1, as Tobit's decision 92);
  the printed text keeps them; a head note will explain them. Check that no word went with a mark.
- **Layout is yours**: prose throughout, paragraphs by the sense (decision 91: Castellio's own breaks, i.e. the chapter openings in
  `text/orig/JDT.usfm` (1738 has no other indents here), then a modern Bible's paragraphs, the WEB's). **Judith's song (16:1–18 or as
  1738 divides it)** is a song: set it as verse (`\q1`/`\q2`), on the sense lines of the Latin, as the settled books set their songs
  (Exodus 15, Judges 5, Tobit 13 in `text/TOB.usfm`), though 1738 prints it as prose; say what you did. Judith's prayers (chapter 9,
  13:4–5 …) and Achior's and Uzziah's speeches are prose inside their marks.
- **Quotation marks**: as Tobit and 3 Esdras: words spoken are quoted, *inquit* outside, nested ‘…’; a paragraph inside a speech reopens
  with “ (Ezekiel 4:9's convention); reported speech unquoted; Nabuchodonosor's commands and messages quoted as the settled books'
  letters and edicts.
- **Names**: one form per person through the book (decision 88). Where a name is also in the settled books (*Nabūchodonosor*, *Ēliacim*
  …), give their form and macrons; names only here (*Olofernes*, *Achior*, *Bagoas*, *Ozias*, *Bethulia* …): propose forms with
  macrons from Gaffiot (`python -m pipeline latin macron WORD`) and the Greek, list them, and keep 1738's spelling (*Olofernes* without
  H as printed, unless the page varies). Lower-case names and adjectives printed in 1738 (*assyriarum*, *israelitici*, *hebrææ*) are
  capitalised in the edition.
- **Misprints**: the phase 1 readers kept several as printed (`data/review/jdt1-16-transcription.md` item 8: *cõuiuia* 1:15, *Surios*
  3:1, *voee* 10:9, *clarissimis* 12:19, *manumifit* 16:23, the accents *vatés* 11:9, *vidèrat* 12:18, *precàndum* 13:9, *cla de* and
  *siti et* 7:23). Decide each with evidence (1750 `sources/archive/1750/text.txt`, Wikisource `data/witnesses/wikisource/Jdt.tsv`, the
  Vulgate, the Greek) and list it for Claude to add to the draft fixes; do not edit the draft.

## Inputs

- `text/draft/JDT.usfm` (the draft), `text/draft/JDT.preview.usfm` (macrons and spelling by the approved rules),
  `data/review/jdt1-16-chNN.md` (propose's flags), `text/orig/JDT.usfm` (the printed text, approved, never edit),
  `data/review/jdt1-16-transcription.md`.

## Output (in `data/review/jdt1-16-phase2/`)

Only your own files: `rN-layout.tsv`, `rN-forms.tsv`, `rN.md` (columns as 3 Esdras's), written a chapter at a time. In `rN.md`: the
conventions you applied (speech, song, paragraphs), the names table (with the settled books' form where one exists), the misprints,
the style-rules calls worth Claude's eye. Be economical: one script that prints each verse beside the Vulgate, the Greek, the WEB and
the preview. Do not run `propose`; edit nothing else. Scratch outside the repo. Final message: rows written and the judgment calls for
Claude to see, in a few lines.

| id | chapters |
|---|---|
| r1 | 1–5 |
| r2 | 6–9 |
| r3 | 10–13 |
| r4 | 14–16 |
