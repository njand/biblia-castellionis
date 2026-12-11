# 3 Esdras 1–9, phase 2: the verse readers' brief (2026-12-10)

Phase 2 of decision 85 (PLAN.md §4) for 3 Esdras, done as Tobit's was. Repo (Windows):
`C:\Users\nathanjamesanderson\Documents\biblia-castellionis`. **Read first**: `CLAUDE.md`, `brief.md`, **`data/review/tob1-14-phase2/BRIEF.md`**
(and the briefs it points to: their rules apply unchanged), `data/review/tob1-14-phase2/STATUS.md` (the calls made for Tobit),
`data/review/tob1-14-edition.md`, and **`docs/style-rules.md`** (decision 91: punctuation, capitals and paragraphs to modern Latin
editions' standards; apply them to every verse you read, in this same pass). Row formats: `data/decisions/Tob.layout.tsv`,
`Tob.forms.tsv`. Date every note 2026-12-10. **Save as you go**: write your files a chapter at a time.

## What is different about 3 Esdras

- **Numbering**: 1738's own (decision 90), 451 verses, no verse 0. No KJV, **no BSB**, no Vulgate here. Layout row ids are
  `1Esd.C.V` in 1738's numbering (the draft's). The Greek (`sources/parallel/lxx/1Esd.tsv`, Brenton) and the WEB's English
  (`sources/parallel/web/1Esd.tsv`) are numbered otherwise: match by content (`data/review/1esd1-9-phase2/maps.md`, when written, gives
  the seams; the phase 1 readers' notes `data/review/1esd1-9-readers/reader-0N.md` list them too).
- **Castellio translated most of this book twice.** 3 Esdras retells 2 Chronicles 35–36 (ch. 1), Ezra 1 and 4 (ch. 2), Ezra 2–6
  (chs. 5–7), Ezra 7–10 and Nehemiah 8 (chs. 8–9); only 3:1–5:6 (the three young men) is its own. **The settled books `text/2CH.usfm`,
  `text/EZR.usfm`, `text/NEH.usfm` are Castellio's own Latin of the same events, already edited**: use them for every name's form
  and macrons, for numerals, and as models of punctuation, capitals and quotation marks in parallel passages. Where 3 Esdras's Latin
  differs (it often does: Castellio translated the Greek here), keep 3 Esdras's words; only the editing conventions carry over. Names
  that occur only here: propose forms with macrons from Gaffiot (`python -m pipeline latin macron WORD`) and the Greek, list them, one
  form per name through the book (decision 88), and say where 3 Esdras's form differs from the settled book's form of the same person
  (keep Castellio's form here unless it is plainly a misprint; list it).
- **Layout is yours**: prose throughout, paragraphs by the sense (decision 91: the Latin, Castellio's own breaks: 1738's indents and
  the chapter openings in `text/orig/1ES.usfm`, then the settled Ezra/Nehemiah/2 Chronicles paragraphs for parallel passages, then a
  modern English Bible's, the WEB's). The **lists** (5:9–46 the returning families, 8:29–49, 9:18–36 the men with foreign wives) are
  set as the settled Ezra 2, 8 and 10 set theirs. **Verse** only if the Latin is plainly a song (the young man's praise of truth,
  4:34–40, and Zerubbabel's thanksgiving, 4:58–60, are prose speeches: keep them prose unless you find good reason; say so).
- **Quotation marks**: as Tobit and Ezra: words spoken are quoted, *inquit* outside, nested ‘…’; letters and edicts (2:3–7, 2:17–24,
  2:26–30, 6:8–22, 6:24–34, 8:9–24) quoted as the settled Ezra's letters are; reported speech unquoted. The three young men's speeches
  (chs. 3–4) are quoted and paragraphed by the sense.
- **Already done** (`data/review/1esd1-9-draft-fixes.md` applied): 5:14 *Ab Adonicane*. 4:34 is *recurrat* in the draft. List any other
  misprint you find (with the evidence: 1750 `sources/archive/1750/text.txt`, the Greek, the settled parallel) for Claude to add there;
  do not edit the draft.

## Inputs

- `text/draft/1ES.usfm` (the draft), `text/draft/1ES.preview.usfm` (macrons and spelling by the approved rules),
  `data/review/1esd1-9-chNN.md` (propose's flags: 291 unknown words, mostly names), `text/orig/1ES.usfm` (the printed text, approved,
  never edit), `data/review/1esd1-9-transcription.md`.

## Output (in `data/review/1esd1-9-phase2/`)

Only your own files: `rN-layout.tsv`, `rN-forms.tsv`, `rN.md` (columns as Tobit's), written a chapter at a time. In `rN.md`: the
conventions you applied (speech, lists, paragraphs), the names table (with the settled book's form where one exists), the misprints,
the style-rules calls worth Claude's eye. Be economical: one script that prints each verse beside the Greek, the WEB, the preview and
(where there is one) the settled parallel verse. Do not run `propose`; edit nothing else. Scratch outside the repo. Final message:
rows written and the judgment calls for Claude to see, in a few lines.

| id | chapters |
|---|---|
| r1 | 1–2 |
| r2 | 3–4 |
| r3 | 5–6 |
| r4 | 7–9 |
