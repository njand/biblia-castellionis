# Sirach 0–51, phase 2: the verse readers' brief (2026-12-13)

Phase 2 of decision 85 (PLAN.md §4) for Sirach, done as Wisdom's was. Repo (Windows):
`C:\Users\nathanjamesanderson\Documents\biblia-castellionis`. **Read first**: `CLAUDE.md`, `brief.md`, **`data/review/wis1-19-phase2/BRIEF.md`**
(and the briefs it points to: their rules apply unchanged except as below), the calls made for Wisdom (`data/review/wis1-19-phase2/STATUS.md`,
`data/review/wis1-19-edition.md`), and **`docs/style-rules.md`** (decision 91: punctuation, capitals and paragraphs to modern Latin
editions' standards; apply them to every verse you read, in this same pass). For verse, read how the settled books set theirs:
`text/PRO.usfm` (Solomon's proverbs, the closest model), `text/WIS.usfm`, `text/ECC.usfm`. Row formats: `data/decisions/Wis.layout.tsv`,
`Wis.forms.tsv`, `Tob.layout.tsv` (its 1:0 heading row, marks `d`). Date every note 2026-12-13. **Save as you go**: write your files a
chapter at a time.

## What is different about Sirach

- **Numbering**: 1738's own (decisions 90, 107), 1,570 verses. Layout row ids are `Sir.C.V` in 1738's numbering, **including chapter
  0** (the translator's preface, `Sir.0.1`–`Sir.0.9`) and the two headings **`Sir.24.0`** (*Sapientiæ laudatio.*) and **`Sir.51.0`**
  (*Josuæ Sirachi filii precatio.*), which take the marks `d` (as Tobit's 1:0). No KJV, **no BSB**. The Vulgate
  (`sources/parallel/vulgate/Sir.tsv`), the Greek (`sources/parallel/lxx/Sir.tsv`, Brenton) and the WEB (`sources/parallel/web/Sir.tsv`)
  are numbered otherwise, often by several verses, and the Greek's chapters 30–36 stand in another order: use
  `data/review/sir1-51-phase2/maps.md` and `pipeline.parallel.aligned(key, 'Sir')` once the maps are written; until then, find the
  passage by its words (the phase 1 readers' notes, `data/review/sir1-51-readers/reader-NN.md`, map many verses).
- **The preface (chapter 0) is prose**: 1738's paragraphs, no quotation marks. Its first word is *Cum* in the draft (1738's *QVVM*).
- **Chapters 1–51 as verse, on the WEB's lines.** The WEB sets Sirach as verse (its `layout` column: `\q1`/`\q2` lines, `b` stanza
  breaks); as for Wisdom, it stands in for the BSB. Follow its line and stanza divisions where the Latin's clauses fall the same way,
  the Latin's own sense lines where they don't (say where); where the WEB's verse is numbered otherwise, divide by the Latin. 1738
  prints prose, its chapter openings the paragraphs (and 48:17's indent: `text/orig/SIR.usfm`); stanza breaks (`\b`) where the WEB has
  them and the sense agrees, and where Sirach turns to a new subject (the Greek's section headings in the WEB's source are a lead).
  The praise of the fathers (44–50) and the prayers (23:1–6, 36:1–22, 51) are verse too.
- **Castellio's *L.* … *G.* marks are already dropped** (`data/review/sir1-51-draft-fixes.md` §1, decision 92), 507 of them, and his
  parentheses kept; the printed text keeps the marks; a head note will explain them. Check in your verses that no word went with a
  mark and that no mark is left. Eleven misprints are already corrected (§2).
- **Quotation marks**: words spoken are quoted, nested ‘…’; a new stanza or paragraph inside a speech reopens with “ (Ezekiel 4:9's
  convention). Sirach's own teaching is not quoted. Quote the words he gives to others (*ne dixeris: …*, *dicit …*, the sinner's,
  the rich man's, the fool's, the prayers he puts in his hearers' mouths where the Latin frames them as speech); reported thought
  unquoted. The WEB's quotation marks are a lead.
- **Names**: the praise of the fathers (44–50) names most of Israel's history (Enoch, Noah, Abraham, Isaac, Jacob, Moses, Aaron,
  Phinehas, Joshua, Caleb, the judges, Samuel, Nathan, David, Solomon, Rehoboam, Jeroboam, Elijah, Elisha, Hezekiah, Isaiah, Josiah,
  Jeremiah, Ezekiel, Job, the Twelve, Zerubbabel, Jeshua, Nehemiah, Joseph, Shem, Seth, Adam; Simon son of Onias in 50; Jesus son of
  Sirach): give **the settled books' forms and macrons** (`text/*.usfm`: Castellio's own forms as settled there, e.g. *Jōsua*, the
  kings' forms of 1–2 Kings), Gaffiot's (`python -m pipeline latin macron WORD`) otherwise, and list them in a names table. Lower-case
  names and adjectives as printed are capitalised in the edition.
- **Misprints and readings kept as printed** (`data/review/sir1-51-transcription.md` item 10 and the phase 1 readers' "kept as
  printed" lists): where 1738 and 1750 differ and both make sense (4:22 *permittit*, 10:16 *deturpat*, 12:17 *ibi*, 19:5 *resistit*,
  40:5 *nocturnus*, 41:13 *nominis*, and any you meet), decide each with evidence (1750 `sources/archive/1750/text.txt`, the Vulgate,
  the Greek) and list it for Claude to add to the draft fixes; do not edit the draft. 1:11 *Hac* is right (the ablative). Spelling is
  the orthography rules' business, not a misprint.
- **Footnotes** (144) are in the read lines only, not the edition; ignore them unless one shows a word of the text is wrong.

## Inputs

- `text/draft/SIR.usfm` (the draft, marks dropped), `text/draft/SIR.preview.usfm` (macrons and spelling by the approved rules),
  `data/review/sir0-51-chNN.md` (propose's flags), `text/orig/SIR.usfm` (the printed text, approved, never edit),
  `data/review/sir1-51-transcription.md`.

## Output (in `data/review/sir1-51-phase2/`)

Only your own files: `rN-layout.tsv`, `rN-forms.tsv`, `rN.md` (columns as Wisdom's), written a chapter at a time. Every verse of your
chapters gets a layout row (its words exactly the draft's: `merge.py --partial` checks this; run it before you finish). In `rN.md`: the
conventions you applied (verse lines, stanzas, speech), the names table, the misprints and readings, the style-rules calls worth
Claude's eye. Be economical: one script that prints each verse beside the Vulgate, the Greek, the WEB's layout and the preview. Do not
run `propose`; edit nothing else. Scratch outside the repo. Final message: rows written and the judgment calls for Claude to see, in a
few lines.

| id | chapters | verses |
|---|---|---|
| r1 | 0–6 | 195 |
| r2 | 7–12 | 172 |
| r3 | 13–18 | 174 |
| r4 | 19–24 | 206 |
| r5 | 25–30 | 192 |
| r6 | 31–37 | 212 |
| r7 | 38–43 | 197 |
| r8 | 44–51 | 222 |
