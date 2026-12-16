# The Letter of Jeremiah and Baruch, phase 2: the verse readers' brief (2026-12-14)

Phase 2 of decision 85 (PLAN.md §4), done as Sirach's was. Repo (Windows):
`C:\Users\nathanjamesanderson\Documents\biblia-castellionis`. **Read first**: `CLAUDE.md`, `brief.md`,
**`data/review/sir1-51-phase2/BRIEF.md`** and the briefs it points to (their rules apply unchanged except as below), the calls
made for Sirach (`data/review/sir1-51-phase2/STATUS.md`, `data/review/sir1-51-edition.md`), and **`docs/style-rules.md`**
(decision 91: punctuation, capitals and paragraphs to modern Latin editions' standards; apply them to every verse you read, in
this same pass). For prose, read how the settled books set theirs: `text/JDT.usfm`, `text/1ES.usfm`, `text/JER.usfm` (Jeremiah's
prose chapters, the closest in subject). Row formats: `data/decisions/Sir.layout.tsv`, `Sir.forms.tsv`. Date every note
2026-12-14. **Save as you go**: write your files a chapter at a time (the Letter in two halves).

## What is different here

- **Two books** (decision 112): the Letter of Jeremiah, OSIS **`EpJer`**, one chapter, 1738's verses 1–58 (ids `EpJer.1.N`),
  and **Baruch** (`Bar.C.V`, chapters of 20, 35, 36, 36, 9 verses). 1738's own numbering (decision 90). No KJV, no BSB.
  The Vulgate, the Greek and the WEB through `pipeline.parallel.aligned(key, 'EpJer')` / `(key, 'Bar')` (key `vulgate`, `lxx`,
  `web`), already moved to 1738's ids (`data/review/epjer-bar-phase2/maps.md`; verse 6 of the Letter and Baruch 2:5 get no
  source text of their own there, by the rule: look at the verse before).
- **Prose, both books**, as 1738 prints them and as the WEB sets them (its `layout` column holds no verse lines here): Baruch
  3:9–5:9 is set as verse by some modern Bibles, but no line model is at hand; keep it prose, and say in your notes if you
  think a passage reads as verse (Claude will put it to Nathan). **Paragraphs** by sense: the WEB's `\p` (in
  `sources/parallel/web/files/47-BAReng-web.usfm`, its Baruch 1–6, the Letter as its 6) are a lead; 1738 prints each chapter as
  one paragraph. The Letter is a sermon against idols in short sections, each ending in a refrain (*quare non esse deos
  intelligite / ne eos timete* and the like): a paragraph per section, its refrain closing it.
- **Quotation marks**: words spoken are quoted, nested ‘…’; a new paragraph inside a speech reopens with “. Baruch 1:15–3:8 is
  the prayer the exiles are told to say (*atque ita dicetis:* 1:15): quote it, opening at 1:15 and closing at its end (3:8),
  reopening at each paragraph; Jerusalem's speech to her children (4:9b–29) and the voice to Jerusalem (4:30–5:9) as the sense
  and the Latin's frames decide (*dicebat*, *dicite*); the Lord's words quoted inside the prayer (2:21–23, 2:29–35) nested ‘…’.
  The Letter's own words are Jeremiah's letter, not quoted; quote what it puts in the exiles' mouths (6 *te conuenit adorare,
  Domine*). The WEB's marks are a lead.
- **The Letter's title and heading**: the draft's `\mt1` is a placeholder, not yours. The Letter's 1738 *G. L.* above the title
  and its one *L.* … *G.* pair (33) are for the notes; the pair is already dropped (`data/review/epjer-bar-draft-fixes.md`).
- **Names**: give **the settled books' forms and macrons** (`text/*.usfm`: e.g. *Nabuchodonosor*, *Jechonias*, *Sedecias*,
  *Joacimus*, *Helcias*, *Baruchus*, *Neria*, *Mōsēs*, *Isrāēl*, *Hierosolyma*, *Babylōn*, *Chaldæī*, the kings' forms of 2
  Kings, Jeremiah and 2 Chronicles; Baruch 3:22–23 *Chanaan*, *Theman*, *Agar*, *Merrha*), Gaffiot's (`python -m pipeline latin
  macron WORD`) otherwise, and list them in a names table. Lower-case names and adjectives as printed are capitalised.
- **Misprints and readings kept as printed** (`data/review/epjer1-bar1-5-transcription.md` item 7 and the phase 1 readers' notes,
  `data/review/bar-epjer-readers/reader-0N.md`): Baruch 1:4 *audientibns* is a misprint (*audientibus*); decide each other with
  evidence (1750 `sources/archive/1750/text.txt`, the Vulgate, the Greek; 4:18 *berabit Vadite*, 4:30 *Bono es animo*, 5:5
  *Hierosolyma.*) and list it for Claude to add to the draft fixes; do not edit the draft. Spelling is the orthography rules'
  business, not a misprint.
- **Footnotes** are in the read lines only, not the edition; ignore them unless one shows a word of the text is wrong.

## Inputs

- `text/draft/LJE.usfm`, `text/draft/BAR.usfm` (the drafts), `text/draft/LJE.preview.usfm`, `BAR.preview.usfm` (macrons and
  spelling by the approved rules), `data/review/epjer1-1-ch01.md`, `data/review/bar1-5-chNN.md` (propose's flags),
  `text/orig/LJE.usfm`, `BAR.usfm` (the printed texts, approved, never edit).

## Output (in `data/review/epjer-bar-phase2/`)

Only your own files: `rN-layout.tsv`, `rN-forms.tsv`, `rN.md` (columns as Sirach's), written as you go. Every verse of your
book gets a layout row (its words exactly the draft's: `python data/review/epjer-bar-phase2/merge.py --partial` checks this; run
it before you finish). In `rN.md`: the conventions you applied (paragraphs, speech), the names table, the misprints and
readings, the style-rules calls worth Claude's eye. Be economical: one script that prints each verse beside the Vulgate, the
Greek, the WEB and the preview. Do not run `propose`; edit nothing else. Scratch outside the repo. Final message: rows written
and the judgment calls for Claude to see, in a few lines.

| id | book | verses |
|---|---|---|
| r1 | the Letter (EpJer 1:1–58) | 58 |
| r2 | Baruch 1–5 | 136 |
