# Tobit 1–14, phase 2: the verse readers' brief (2026-12-09)

Phase 2 of decision 85 (PLAN.md §4) for Tobit, the first book of the Apocrypha, done as Daniel's and Esther's were. Repo (Windows):
`C:\Users\nathanjamesanderson\Documents\biblia-castellionis`. **Read first**: `CLAUDE.md`, `brief.md`, `data/review/dan1-12-phase2/BRIEF.md`
and the Ezekiel brief it points to (with its "Conventions after rN" sections), `data/review/esth1-10-edition.md` (a narrative book with
additions, settled), and **`docs/style-rules.md`** (decision 91, 2026-12-09: punctuation, capitals and paragraphs to modern Latin
editions' standards — apply them to every verse you read, in this same pass). Row formats: `data/decisions/Dan.layout.tsv`,
`Dan.forms.tsv`, `Esth.layout.tsv`. Settled narrative models: `text/EST.usfm`, `text/DAN.usfm` 1–6, `text/NEH.usfm` (a first-person
narrative, as Tobit 1–3 is). Date every note 2026-12-09.

**Save as you go**: write your files a chapter at a time.

## What is different about Tobit

- **Numbering**: 1738's own (decision 90): 329 verses and a verse 0 (the opening paragraph, *Tobæi liber …*, a heading: set it as `\d`
  in your layout row for `Tob.1.0`). There is no KJV and **no BSB** for Tobit. Layout row ids are `Tob.C.V` in 1738's numbering, the
  draft's. The Vulgate (`sources/parallel/vulgate/Tob.tsv`) and the Greek (`lxx`, Brenton; `web`, the WEB's English) are numbered
  otherwise: match by content (`data/review/tob1-14-phase2/maps.md`, when written, gives the seams).
- **No BSB, so the layout is yours**: prose throughout, with paragraphs by the sense (decision 91: the Latin, Castellio's own breaks —
  1738's indents at 1:24, 3:19, 4:4, 6:3, 7:11, 8:22, 9:8, 11:12 and the chapter openings —, then a modern English Bible's, the WEB's
  if you need one). **Verse** only for Tobit's hymn in chapter 13 (from 13:1 to the hymn's end; set its lines `q1`/`q2` by the sense
  and the Latin's clauses, as the settled Psalms and prophets) and, if the Latin is plainly a song, nowhere else; the prayers (3:2–6,
  3:11–15, 8:5–8, 8:15–17, 11:14–15) stay prose inside their quotation marks.
- **Quotation marks**: a narrative with much dialogue, quoted as Esther and Daniel 1–6 (decision on speech: words spoken are quoted,
  *inquit* outside, nested ‘…’ for speech inside speech; reported speech unquoted). Chapters 1–3:6 are Tobit's own first-person account:
  the narrator's voice is not quoted, only the speeches inside it. Raphael's long speeches (5, 12) and Tobit's charge to his son (4) are
  quoted, paragraphed by the sense.
- **Castellio's marks are already gone** (decision 92; `data/review/tob1-14-draft-fixes.md` applied), and his remark at 13:6 too: do
  not restore them. The notes reader writes the note about them.
- **Names**: the settled forms with their macrons (search `text/*.usfm`): *Tōbīās* (the son, decision on *-īās*, HUMAN.md
  "-ias names"), *Tobæus* (the father, Castellio's own name for Tobit; propose its macrons), *Anna*, *Sara*, *Raguēl*, *Raphaēl*,
  *Azarīās*, *Asmodæus*, *Gabēl*/*Gabael*, *Senacheribus*, *Salmanasar*, *Esarhaddon*, *Nīnivē*, *Ecbatana*, *Rages*, *Mēdia*,
  *Nephthālī*, *Jōva*: check each against the settled books and Gaffiot (`python -m pipeline latin macron WORD`); list those with no
  answer and your proposal with its evidence (Greek/Hebrew form). One form per name through the book (decision 88).
- **1738's forms to judge** (transcription, "For your later pass"): 5 *redite alui* (other witnesses *salui*), *Mathanem* (*Nathanem*),
  *venirent* (*venerint*), *si salveo*: decide each from the sense and the witnesses (`data/witnesses/wikisource/Tob.tsv`,
  `sources/archive/1750/text.txt`), and list the misprints for Claude to add to `tob1-14-draft-fixes.md` (§4); do not edit the draft.

## Inputs

- `text/draft/TOB.usfm` (the draft, marks out), `text/draft/TOB.preview.usfm` (macrons and spelling by the approved rules),
  `data/review/tob1-14-chNN.md` (propose's flags: 21 unknown words in chapter 1 alone, mostly names), `text/orig/TOB.usfm` (the printed
  text, approved, never edit), `data/review/tob1-14-transcription.md`.

## Output (in `data/review/tob1-14-phase2/`)

Only your own files: `rN-layout.tsv`, `rN-forms.tsv`, `rN.md` (columns as Daniel's), written a chapter at a time. In `rN.md`: the
conventions you applied (speech, verse in 13, paragraphs), the names table, the misprints, the style-rules calls worth Claude's eye.
Be economical: one script that prints each verse beside the Vulgate, the WEB and the preview. Do not run `propose`; edit nothing else.
Scratch outside the repo. Final message: rows written and the judgment calls for Claude to see, in a few lines.

| id | chapters |
|---|---|
| r1 | 1–5 (with verse 0) |
| r2 | 6–10 |
| r3 | 11–14 |
