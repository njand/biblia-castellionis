# Zechariah 1–14, phase 2: the verse readers' brief (2026-12-09)

Phase 2 of decision 85 (PLAN.md §4) for Zechariah, done exactly as Hosea's was (settled the same day). Repo (Windows):
`C:\Users\nathanjamesanderson\Documents\biblia-castellionis`. **Read `data/review/hos1-14-phase2/BRIEF.md` first and everything it points
to (Ezekiel's and Daniel's briefs with their "Conventions after rN" sections), then `data/review/hos1-14-edition.md` (Hosea's settled
conventions: quotation marks, verse lines, stanza breaks, names) and Hosea's readers' reports `hos1-14-phase2/r1.md`–`r3.md`, `p1.md`–`p3.md`**;
everything there applies, with Zech for Hos, `zech1-14-phase2/` for the folder, and the date 2026-12-09 on every note. Row formats:
`data/decisions/Hos.layout.tsv`, `Hos.forms.tsv`. The settled prophets: `text/HOS.usfm`, `text/JOL.usfm`, `text/AMO.usfm`, `text/OBA.usfm`, `text/JON.usfm`, `text/ZEP.usfm`, `text/HAG.usfm`, `text/ISA.usfm`.

**Save as you go**: write your files a chapter at a time.

## Inputs

- `text/draft/ZEC.usfm`: the draft, **already in the KJV's numbering** (`data/versification/Zech.draft.edits.tsv` applied). Layout row ids are
  `Zech.C.V` in this numbering.
- `data/review/zech1-14-chNN.md` (propose's flags), `text/draft/ZEC.preview.usfm` (macrons), `text/orig/ZEC.usfm` (the printed text, approved,
  1738's numbering; never edit), `data/review/zech1-14-transcription.md` (its items 3 and 7: numbering and words to look at).
- Parallels `sources/parallel/<kjv|bsb|wlc|lxx|vulgate>/Zech.tsv` (use `pipeline.parallel.aligned(key, 'Zech')` for the KJV's numbering).
  Follow the BSB's lines (verse `q1/q2`, prose where it has prose), as Hosea's readers did.
- Quotation conventions as Hosea's (hos1-14-edition.md, State): the oracle unquoted, *inquit Jōva* inside it the book's voice; words given
  as spoken inside it quoted; reported speech and predicates unquoted; narrative speech (Amos 7:10–17, the visions' dialogues) quoted as in
  the narrative books.
- Zechariah has three parts. Chapters 1–6 are the night visions: narrative in the first person with the angel's and the prophet's dialogue, prose as the BSB, speech quoted as in the narrative books (as Amos's visions, `text/AMO.usfm` 7–9); the oracles the angel is told to proclaim (1:14–17, 2:6–13, 3:7–10, 4:6–10) are given as spoken and stand inside his quoted words, nested ‘…’ where they sit inside another speech. Chapters 7–8 are dated narrative with oracles, as Haggai's (`text/HAG.usfm`: quoted after the verb of saying). Chapters 9–14 are oracle: verse on the BSB's lines, unquoted, as Hosea's and Amos's; 11:4–17 is the prophet's sign-act told in the first person (prose where the BSB has prose; the words given as spoken quoted). 9:1 and 12:1 are headings (*Minax oraculum …*: `m` lines, as Habakkuk's 1:1). The draft is versified (`data/versification/Zech.draft.edits.tsv`: chapter 13, from 1738's eleven verses to the KJV's nine). `zech-draft-fixes.md` is already applied (9:1 the parenthesis, 9:13 *natos*, 13:4 *induent*, 13:7 *dispergentur*, 14:16 *quicumque*). Leave 2:8 *disspoliarunt* as the draft (one spelling question for four books, Claude's). Check that the three readers' ranges agree: write in your rN.md the convention you applied for each kind of speech.
- Names: the settled books' forms with their macrons (search `text/*.usfm`); list those with no answer.
- 1738's misprints (transcription item 7) are read as the word meant in the edited text: list each with its evidence for Claude to apply to
  the draft (as `hos-draft-fixes.md`; `zech-draft-fixes.md` for this book); do not edit the draft.

## Output (in `data/review/zech1-14-phase2/`)

Only your own files: `rN-layout.tsv`, `rN-forms.tsv`, `rN.md`, written a chapter at a time. Be economical: one script that prints each verse
beside the KJV, BSB (layout) and preview. Do not run `propose`; edit nothing else. Scratch outside the repo.
Final message: rows written and the judgment calls for Claude to see, in a few lines.

| id | chapters |
|---|---|
| r1 | 1–6 |
| r2 | 7–11 |
| r3 | 12–14 |
