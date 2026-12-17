# 2 Maccabees, phase 2: the verse readers' brief (2026-12-17)

Phase 2 of decision 85 (PLAN.md §4), done as 4 Esdras's was. Repo (Windows):
`C:\Users\nathanjamesanderson\Documents\biblia-castellionis`. **Read first**: `CLAUDE.md`, `brief.md`,
**`data/review/2esd1-16-phase2/BRIEF.md`** and the briefs it points to (`data/review/epjer-bar-phase2/BRIEF.md`,
`data/review/sir1-51-phase2/BRIEF.md` and back; their rules apply unchanged except as below), and **`docs/style-rules.md`**
(decision 91: punctuation, capitals and paragraphs to modern Latin editions' standards; apply them to every verse you read, in this
same pass). For narrative prose, read how the settled books set theirs: **`text/1ES.usfm`** (3 Esdras, the closest model: history
with royal letters; its calls in `data/review/1esd1-9-phase2/STATUS.md` and `data/review/1esd1-9-edition.md`), `text/JDT.usfm`
(Judith: battles, speeches, prayers), `text/EZR.usfm` and `text/EST.usfm` (letters and decrees). Row formats:
`data/decisions/2Esd.layout.tsv`, `2Esd.forms.tsv`. Date every note 2026-12-17. **Save as you go**: write your files a chapter at a
time.

## What is different here

- **Book**: 2 Maccabees, 1738's *MACHABAEORVM LIBER II.*, OSIS **`2Macc`** (USFM `2MA`; decision 142 approved its printed text).
  1738's own numbering (decision 90), ids `2Macc.C.V`, 558 verses in the draft: **7:7 is numbered at *Hoc pacto*** (1738's margin
  skips it, 1750 prints it; `data/review/2macc1-15-draft-fixes.md` 1), and **1738's 12:1 opens with the date** the Vulgate puts in
  11:38 (*Igitur anno centesimo quadragesimo octavo, Xantici vicesimaquinta*): keep it there, as printed. Give a layout row for every
  verse the draft has.
- **Parallels**: the Clementine Vulgate, Brenton's Greek and the WEB, all moved to 1738's ids
  (`pipeline.parallel.aligned('vulgate'|'lxx'|'web', '2Macc')`; `data/review/2macc1-15-phase2/maps.md`; a few 1738 verses get no
  text of their own, being inside the verse before: 2:17, 2:19 (Greek/WEB), 2:33, 4:20, 11:37, 12:46 and 15:37 (Greek/WEB)).
  Castellio translates the Greek: Brenton is the text he followed, the WEB a close English lead; the Vulgate is the Latin tradition.
  There is no BSB or KJV text here. Divide and punctuate by his words.
- **Prose throughout** (1738 and the WEB set it so). **Paragraphs** by sense: the WEB's `\p` (in
  `sources/parallel/web/files/53-2MAeng-web.usfm`) are a lead; 1738's indents besides each chapter's start are 1:19, 3:7,
  3:13, 11:16, 12:21, 13:10, 14:39 (keep each unless the sense forbids, and say so). The book's parts are a lead: 1:1–9 and 1:10–2:18
  (two letters of the Jews of Jerusalem to those in Egypt), 2:19–32 (the epitomist's preface, in the first person), 3 (Heliodorus),
  4–7 (Jason, Menelaus, the persecution, Eleazar, the seven brothers and their mother), 8–10:9 (Judas's first wars, Antiochus's
  death, the temple purified), 10:10–13 (Eupator; Lysias), 14–15 (Nicanor), 15:37–39 (the epitomist's close). Keep each paragraph
  under about 250 words where the sense allows.
- **Letters** (1:1–9, 1:10–2:18, 9:19–27, 11:16–21, 11:22–26, 11:27–33, 11:34–38): set as the settled books set embedded letters
  and decrees (look at 3 Esdras 2:16–24, 6:8–22, 8:9–24 and Ezra 4–7 in `text/1ES.usfm`, `text/EZR.usfm`, and their calls): a
  letter begins its own paragraph; the salutation and *Valete* stay in it; follow those books on quotation marks and on whether the
  opening line (*Rex Antiochus … salutem*) is its own line. 1:1–2:18 are the book's own opening, two letters with no narrator's
  frame.
- **Quotation marks**: words spoken are quoted, nested ‘…’; a new paragraph inside a speech reopens with “. Speeches, prayers
  (1:24–29, 15:22–24), the martyrs' last words (6:24–28, 6:30, chapter 7), the mother's (7:22–23, 7:27–29), Judas's exhortations,
  Nicanor's boasts (15:3–5): quote each, opening and closing by its frame (*inquit*, *ait*, *dixit*, *sic loquitur*, a colon), with
  *inquit* inside the quotation where the Latin puts it there (“…,” inquit, “…”). Reported speech in the accusative and infinitive
  is not quoted. The epitomist's first person (2:19–32, 6:12–17, 15:37–39) is not quoted. The WEB's marks are a lead.
- **The title**: the draft's `\mt1` is a placeholder, not yours.
- **Names**: give **the settled books' forms and macrons** (`text/*.usfm`: e.g. *Isrāēl*, *Hierosolyma*, *Jūdæa*, *Jūdæī*,
  *Ægyptus*, *Babylōn*, *Mōsēs*, *Nehemiās*, *Jeremīās*, *Persis*, the forms in 3 Esdras, Ezra, Nehemiah, Daniel and Judith),
  Gaffiot's (`python -m pipeline latin macron WORD`) otherwise, and list them in a names table: *Jūdās Machabæus*, *Antiochus*
  (*Epiphanēs*, *Eupator*), *Seleucus*, *Ptolemæus*, *Heliodōrus*, *Simōn*, *Oniās*, *Jāsōn*, *Menelāus*, *Lȳsimachus*, *Apollōnius*,
  *Eleāzarus*, *Philippus*, *Nīcānor*, *Gorgiās*, *Timotheus*, *Bacchidēs*, *Lȳsiās*, *Dēmētrius*, *Alcimus*, *Rāzis*, the cities and
  peoples (*Tyrus*, *Antiochīa*, *Joppē*, *Jamnia*, *Scythopolis*, *Idūmæa*, *Ammōnītæ*, *Arabes*…) and the months (*Chasleu*,
  *Xanthicus*, *Adar*, *Dioscorinthius*). Give every name one form through the book: where 1738 varies (12:24 *Sositheo*, *Dositheus*
  elsewhere), list it for Claude; do not normalize a name the printer spelled differently without saying so. Lower-case names and
  adjectives as printed are capitalised.
- **Misprints kept as printed** (`data/review/2macc1-15-transcription.md` "The text as printed" and the phase 1 readers' notes,
  `data/review/2macc1-15-readers/reader-NN.md`, `STATUS.md`): the draft keeps them (tall *i* read as *l*: *ricordlam*,
  *beneficli*, *patlenter*, *venlendum*, *scribls*, *mlrarentur*, *potentlam*, *Domlnum*, *Antiochl*, *omnls*, *agl* and others;
  *TitusManlius*, *IgiturNicanor*, *capiteNicanoris*, *promiscrat*, missing spaces and stops). List each in your chapters with the
  correction and its evidence (1750, `sources/archive/1750/text.txt` ~147500–151300, which prints 2 Maccabees line for line; the
  Greek; the sense) for Claude to put in `2macc1-15-draft-fixes.md`; do not edit the draft. Where 1738 and 1750 differ and both make
  sense, say which and why. Spelling is the orthography rules' business, not a misprint.
- **Footnotes** (three: 6:1, 7:24, 13:15) are in the read lines only (`data/witnesses/read-1738/2Macc1-15.tsv`), not the edition;
  the notes reader takes them. Ignore them unless one shows a word of the text is wrong.

## Inputs

- `text/draft/2MA.usfm` (the draft), `text/draft/2MA.preview.usfm` (macrons and spelling by the approved rules),
  `data/review/2macc1-15-chNN.md` (propose's flags), `text/orig/2MA.usfm` (the printed text, approved, never edit).

## Output (in `data/review/2macc1-15-phase2/`)

Only your own files: `rN-layout.tsv`, `rN-forms.tsv`, `rN.md` (columns as 4 Esdras's), written a chapter at a time. Every verse of
your chapters gets a layout row (its words exactly the draft's: `python data/review/2macc1-15-phase2/merge.py --partial` checks
this; run it before you finish). In `rN.md`: the conventions you applied (paragraphs, letters, speech), the names table, the
misprints and readings, the style-rules calls worth Claude's eye. Be economical: one script that prints each verse beside the Greek,
the WEB and the preview. Do not run `propose`; edit nothing else; touch no 1 Maccabees file. Scratch outside the repo. Final
message: rows written and the judgment calls for Claude to see, in a few lines.

| id | chapters | verses |
|---|---|---|
| r1 | 1–4 | 159 |
| r2 | 5–8 | 136 |
| r3 | 9–12 | 151 |
| r4 | 13–15 | 112 |
