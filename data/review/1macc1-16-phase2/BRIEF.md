# 1 Maccabees, phase 2: the verse readers' brief (2026-12-16)

Phase 2 of decision 85 (PLAN.md §4), done as 4 Esdras's was. Repo (Linux): `/home/njanders/Documents/code/biblia-castellionis`;
scratch files in `/tmp/claude-1000/s/822277085479/scratchpad/<your id>/`, never in the repo. **Read first**: `CLAUDE.md`,
`brief.md`, **`data/review/2esd1-16-phase2/BRIEF.md`** and the briefs it points to (`epjer-bar-phase2/`, `sir1-51-phase2/` and back;
their rules apply unchanged except as below; their Windows paths are this repo's paths here), and **`docs/style-rules.md`**
(decision 91: punctuation, capitals and paragraphs to modern Latin editions' standards; apply them to every verse you read, in this
same pass). For prose, read how the settled books set theirs: **`text/1ES.usfm`** and **`text/2ES.usfm`** (3 and 4 Esdras, the
nearest models, with their calls in `data/review/1esd1-9-edition.md`, `2esd1-16-edition.md` and their phase 2 `STATUS.md`), and the
histories `text/1KI.usfm`, `text/2CH.usfm`, `text/NEH.usfm` (letters and decrees inside a narrative: Ezra 4–7, Nehemiah 6). Row
formats: `data/decisions/2Esd.layout.tsv`, `2Esd.forms.tsv`. Date every note 2026-12-16. **Save as you go**: write your files a
chapter at a time.

## What is different here

- **Book**: 1 Maccabees, 1738's *MACHABAEORVM LIBER I.*, OSIS **`1Macc`** (USFM `1MA`; decision 133 approved its printed text).
  1738's own numbering (decision 90): 928 verses, ids `1Macc.C.V` (64, 70, 60, 61, 69, 63, 50, 32, 73, 89, 75, 54, 54, 49, 41, 24).
  Give layout rows only for the verses the draft has.
- **Parallels**: the Clementine Vulgate, Brenton's Greek and the WEB, through `pipeline.parallel.aligned(key, '1Macc')`, already
  moved to 1738's ids (`data/review/1macc1-16-phase2/maps.md`: which 1738 verses get no text of their own; look at the verse
  before). No BSB and no KJV for the book. Castellio translates the Greek and the Latin freely and divides his verses otherwise in
  places: punctuate by his words.
- **Prose**, as 1738 prints it. Say in your notes where a passage reads as verse (the laments 1:24–28, 1:36–40, 2:7–13, 3:45, 3:50–53;
  the praise of Judas 3:3–9 and of Simon 14:4–15; Mattathias's testament 2:49–68): recommend verse on the WEB's lines or prose, and
  set it as you recommend only if `text/2ES.usfm` and the settled histories would; Claude decides at the edition. **Paragraphs** by
  sense: the WEB's `\p` (`sources/parallel/web/files/52-1MAeng-web.usfm`) are a lead, and so are 1738's own (each chapter's start and
  eleven indents: 1:12, 11:44, 11:52, 11:57, 12:28, 12:35, 13:27, 13:43, 13:49, 14:4, 15:37, in `text/orig/1MA.usfm`): keep 1738's
  and say where you add or drop one.
- **Quotation marks**: words spoken are quoted, nested ‘…’, *inquit* inside as the settled books set it (“…,” inquit, “…”); a new
  paragraph inside a speech reopens with “. **Letters and decrees** (8:23–32, 10:18–20, 10:25–45, 11:30–37, 12:6–23, 13:36–40,
  14:20–23, 14:27–47, 15:2–9, 15:16–21 and others): set them as the settled books set a letter quoted in a narrative (look at Ezra
  4:11–22, 5:7–17, 7:12–26 in `text/EZR.usfm` and 3 Esdras's letters in `text/1ES.usfm`): follow them, and say what you did. Reported
  speech (*dicens, se …*, accusative and infinitive) is not quoted.
- **Names**: give **the settled books' forms and macrons** (`text/*.usfm`: *Isrāēl*, *Hierosolyma*, *Jūdæa*, *Jūdas*, *Simōn*,
  *Jōnathān*, *Jōannēs*, *Antiochus*, *Ptolemæus*, *Dēmētrius*, *Alexander*, *Ægyptus*, *Syria*, *Persæ*, *Mēdī*, *Arabia*, *Sīōn*,
  *Phīneēs*; 3 Esdras's and 4 Esdras's forms where they name the same), Gaffiot's (`python -m pipeline latin macron WORD`)
  otherwise, and list them all in a names table (Mattathias and his sons, the Seleucid kings and generals, *Machabæus*, *Bacchidēs*,
  *Nīcānor*, *Lysiās*, *Gorgiās*, *Tryphōn*, *Cendebæus*, *Arsacēs*, the Romans and Spartans, the towns: *Modīn*, *Emmaūs*,
  *Bethsūra*, *Joppē*, *Gaza*, *Azōtus*, *Ptolemāis*, …). One person, one form across the book (and across your neighbours' chapters:
  read the names tables of the readers before you). Lower-case names and adjectives as printed are capitalised.
- **Misprints kept as printed** (`data/review/1macc1-16-transcription.md` "Kept as printed" and the phase 1 readers' notes,
  `data/review/1macc1-16-readers/reader-NN.md`): the draft keeps them (7:5 *adpetebet*, 9:9 *inquinnt*, 10:49 *que ugna*, *fugerun*,
  10:68 *dolorc*, 11:6 *consalu arunt*, 11:9 *lege, v Ptolemæus*, *elocare*, 11:14 *ea empestate*, 11:49 *dexre-*, 14:48
  *adfigerentnr*, 15:10 *ad cum*, 16:2 *idue*, …). List each in your chapters with the correction and its evidence (1750
  `sources/archive/1750/text.txt` about lines 143360–147900, which prints 1 Maccabees line for line; the Vulgate; the sense) and an
  Apply line, for Claude to put in `data/review/1macc1-16-draft-fixes.md`; do not edit the draft. Where 1738 and 1750 differ and both
  make sense, say which and why. Spelling is the orthography rules' business, not a misprint.
- **Footnotes** (11) are in the read lines only (`data/witnesses/read-1738/1Macc1-16.tsv`), not the edition; the notes reader takes
  them. Ignore them unless one shows a word of the text is wrong.
- **The title**: the draft's `\mt1` is a placeholder, not yours.

## Inputs

- `text/draft/1MA.usfm` (the draft), `text/draft/1MA.preview.usfm` (macrons and spelling by the approved rules),
  `data/review/1macc1-16-chNN.md` (propose's flags), `text/orig/1MA.usfm` (the printed text, approved, never edit).

## Output (in `data/review/1macc1-16-phase2/`)

Only your own files: `rN-layout.tsv`, `rN-forms.tsv`, `rN.md` (columns as 4 Esdras's), written a chapter at a time. Every verse of
your chapters gets a layout row (its words exactly the draft's: `python data/review/1macc1-16-phase2/merge.py --partial` checks
this; run it before you finish). In `rN.md`: the conventions you applied (paragraphs, speech, letters), the names table, the
misprints and readings, the style-rules calls worth Claude's eye, and **"For the next reader"**: names and conventions your
neighbour must match. Be economical: one script that prints each verse beside the Vulgate, the WEB and the preview. Do not run
`propose`; edit nothing else. Final message: rows written and the judgment calls for Claude to see, in a few lines.

| id | chapters | verses |
|---|---|---|
| r1 | 1–3 | 194 |
| r2 | 4–6 | 193 |
| r3 | 7–9 | 155 |
| r4 | 10–11 | 164 |
| r5 | 12–16 | 222 |
