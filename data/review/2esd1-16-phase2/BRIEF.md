# 4 Esdras, phase 2: the verse readers' brief (2026-12-15)

Phase 2 of decision 85 (PLAN.md §4), done as the Letter's and Baruch's was. Repo (Windows):
`C:\Users\nathanjamesanderson\Documents\biblia-castellionis`. **Read first**: `CLAUDE.md`, `brief.md`,
**`data/review/epjer-bar-phase2/BRIEF.md`** and the briefs it points to (`data/review/sir1-51-phase2/BRIEF.md` and back; their
rules apply unchanged except as below), and **`docs/style-rules.md`** (decision 91: punctuation, capitals and paragraphs to modern
Latin editions' standards; apply them to every verse you read, in this same pass). For prose, read how the settled books set
theirs: **`text/1ES.usfm`** (3 Esdras, the closest model, with its calls in `data/review/1esd1-9-phase2/STATUS.md` and
`data/review/1esd1-9-edition.md`), `text/DAN.usfm` chapters 7–12 (visions with an angel's dialogue), `text/EZK.usfm`. Row formats:
`data/decisions/Bar.layout.tsv`, `Bar.forms.tsv`. Date every note 2026-12-15. **Save as you go**: write your files a chapter at a
time.

## What is different here

- **Book**: 4 Esdras, 1738's *ESDRAE LIBER IIII.*, OSIS **`2Esd`** (USFM `2ES`; decision 116 brought it into scope, decision 119
  approved its printed text). 1738's own numbering (decision 90): 872 verses, ids `2Esd.C.V`. **Chapter 7 has no verses 71–140**
  (1738 lacks the passage found in 1875; its 7:36–70 are the WEB's 7:106–140), and **8:3–4 are missing** (1738's margin skips them;
  its 8:2 runs on through them): give layout rows only for the verses the draft has; do not number 8:3–4.
- **Parallel**: only the WEB (`pipeline.parallel.aligned('web', '2Esd')`, already moved to 1738's ids:
  `data/review/2esd1-16-phase2/maps.md`; nine verses get no text of their own there, 3:34, 9:14, 9:18, 10:60, 11:14, 14:20, 14:46,
  15:61, 16:19: look at the verse before). The Clementine Vulgate here and Brenton lack the book; there is no BSB and no KJV text in
  `sources/parallel` for it. The WEB translates the Latin tradition (and notes the Syriac and Ethiopic), so it is a close lead for
  sense, but Castellio's Latin is his own paraphrase: divide and punctuate by his words.
- **Prose throughout**, as 1738 prints it and as the WEB sets it (its `layout` column has no verse lines). Say in your notes if you
  think a passage reads as verse (the laments of 15–16, the song-like passages of 5 and 9); keep it prose. **Paragraphs** by sense:
  the WEB's `\p` (in `sources/parallel/web/files/58-2ESeng-web.usfm`) are a lead; 1738 prints each chapter as one paragraph (one
  indent, 1:37). The book's parts are a lead too: 1–2 (the Lord's charge to Ezra against Israel, the call of the nations), 3–14 (the
  seven visions: 3:1–5:20, 5:21–6:34, 6:35–9:25, 9:26–10:59, the eagle 10:60–12:51, the man from the sea 13, Ezra and the books 14),
  15–16 (prophecies of woe).
- **Quotation marks**: words spoken are quoted, nested ‘…’; a new paragraph inside a speech reopens with “. The book is mostly a
  dialogue between Ezra and the angel (Uriel, 4:1) and the Lord's words to Ezra, framed by *inquit*, *ait*, *respondit*, *Et ego:*,
  *Et ille:*: quote each speech, opening and closing by those frames, with *inquit* inside the quotation where the Latin puts it
  there (the settled books' convention: “…,” inquit, “…”). Ezra's own narrative in the first person is not quoted. In 1–2 and 15–16
  the Lord's words given to the prophet (*Haec dicit Dominus*, *ecce loquere*) are quoted as the settled prophets quote them
  (`text/JER.usfm`, `text/EZK.usfm`: look how an oracle opening with *dicit Dominus* is set). Prayers (Ezra's 8:20–36) are quoted.
  The WEB's marks are a lead.
- **The title**: the draft's `\mt1` is a placeholder, not yours.
- **Names**: give **the settled books' forms and macrons** (`text/*.usfm`: e.g. *Esdras*, *Isrāēl*, *Hierosolyma*, *Babylōn*,
  *Mōsēs*, *Abrāhāmus*, *Isaacus*, *Jācōbus*, *Ēsāus*, *Dāvīd*, *Sīōn*, *Salathiēl*, the forms of 3 Esdras and Ezra; the genealogy
  of 1:1–3 as 1 Chronicles 6 and Ezra 7 settle the same men, where they are the same), Gaffiot's (`python -m pipeline latin macron
  WORD`) otherwise, and list them in a names table, with *Uriel*, *Jeremiel*, *Phaltiel* and the angels', the twelve prophets' of
  1:39–40, and the peoples of 15–16 (*Asia*, *Ægyptus*, *Arabes*, *Carmonii*…). Lower-case names and adjectives as printed are
  capitalised.
- **Misprints kept as printed** (`data/review/2esd1-16-transcription.md` "The text as printed" and the phase 1 readers' notes,
  `data/review/2esd1-16-readers/reader-NN.md`, `STATUS.md`): the draft keeps them (*He is* 1:2, *mnndum*, *merccdem*,
  *perlculorum*, *ereuerit*, *tnr*, *ædfiicium*, *ca po*, *teram*, *ibi* (1750 *tibi*), …). List each in your chapters with the
  correction and its evidence (1750 `sources/archive/1750/text.txt` ~140000–143000, which prints 4 Esdras line for line; the WEB;
  the sense) for Claude to put in `2esd1-16-draft-fixes.md`; do not edit the draft. Where 1738 and 1750 differ and both make sense,
  say which and why. Spelling is the orthography rules' business, not a misprint.
- **Footnotes** (34) are in the read lines only (`data/witnesses/read-1738/2Esd1-16.tsv`), not the edition; the notes reader takes
  them. Ignore them unless one shows a word of the text is wrong.

## Inputs

- `text/draft/2ES.usfm` (the draft), `text/draft/2ES.preview.usfm` (macrons and spelling by the approved rules),
  `data/review/2esd1-16-chNN.md` (propose's flags), `text/orig/2ES.usfm` (the printed text, approved, never edit).

## Output (in `data/review/2esd1-16-phase2/`)

Only your own files: `rN-layout.tsv`, `rN-forms.tsv`, `rN.md` (columns as Baruch's), written a chapter at a time. Every verse of
your chapters gets a layout row (its words exactly the draft's: `python data/review/2esd1-16-phase2/merge.py --partial` checks
this; run it before you finish). In `rN.md`: the conventions you applied (paragraphs, speech), the names table, the misprints and
readings, the style-rules calls worth Claude's eye. Be economical: one script that prints each verse beside the WEB and the
preview. Do not run `propose`; edit nothing else. Scratch outside the repo. Final message: rows written and the judgment calls for
Claude to see, in a few lines.

| id | chapters | verses |
|---|---|---|
| r1 | 1–4 | 177 |
| r2 | 5–7 | 184 |
| r3 | 8–10 | 167 |
| r4 | 11–13 | 155 |
| r5 | 14–16 | 189 |
