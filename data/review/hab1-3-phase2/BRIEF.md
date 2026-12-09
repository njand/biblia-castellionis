# Habakkuk 1–3, phase 2: the verse readers' brief (2026-12-09)

Phase 2 of decision 85 (PLAN.md §4) for Habakkuk, done exactly as Hosea's was (settled the same day). Repo (Windows):
`C:\Users\nathanjamesanderson\Documents\biblia-castellionis`. **Read `data/review/hos1-14-phase2/BRIEF.md` first and everything it points
to (Ezekiel's and Daniel's briefs with their "Conventions after rN" sections), then `data/review/hos1-14-edition.md` (Hosea's settled
conventions: quotation marks, verse lines, stanza breaks, names) and Hosea's readers' reports `hos1-14-phase2/r1.md`–`r3.md`, `p1.md`–`p3.md`**;
everything there applies, with Hab for Hos, `hab1-3-phase2/` for the folder, and the date 2026-12-09 on every note. Row formats:
`data/decisions/Hos.layout.tsv`, `Hos.forms.tsv`. The settled prophets: `text/HOS.usfm`, `text/JOL.usfm`, `text/AMO.usfm`, `text/OBA.usfm`, `text/JON.usfm`, `text/ISA.usfm`.

**Save as you go**: write your files a chapter at a time.

## Inputs

- `text/draft/HAB.usfm`: the draft, **already in the KJV's numbering** (`data/versification/Hab.draft.edits.tsv` applied). Layout row ids are
  `Hab.C.V` in this numbering.
- `data/review/hab1-3-chNN.md` (propose's flags), `text/draft/HAB.preview.usfm` (macrons), `text/orig/HAB.usfm` (the printed text, approved,
  1738's numbering; never edit), `data/review/hab1-3-transcription.md` (its items 3 and 7: numbering and words to look at).
- Parallels `sources/parallel/<kjv|bsb|wlc|lxx|vulgate>/Hab.tsv` (use `pipeline.parallel.aligned(key, 'Hab')` for the KJV's numbering).
  Follow the BSB's lines (verse `q1/q2`, prose where it has prose), as Hosea's readers did.
- Quotation conventions as Hosea's (hos1-14-edition.md, State): the oracle unquoted, *inquit Jōva* inside it the book's voice; words given
  as spoken inside it quoted; reported speech and predicates unquoted; narrative speech (Amos 7:10–17, the visions' dialogues) quoted as in
  the narrative books.
- Habakkuk is a dialogue of complaint and answer (1:2–2:20) and a psalm (chapter 3): verse on the BSB's lines. 1738 follows the KJV (no versification edits). 1:1 *Minax oraculum, quod edidit Habacucus vates.* is the title sentence; 3:1 *Habacuci vatis precatio ad defensiones.* is the psalm's title (as the Psalms' `\d` titles inside the verse, or a `\m` line: decide by Lamentations' and the Psalms' practice and say why); *Sela* in 3:3, 3:9, 3:13 as Castellio prints it (see `text/PSA.usfm`); 3:19's close *ad praecinendum meis fidibus*. The Lord's answers (1:5–11, 2:2–20) as oracle (unquoted), the prophet's words his own (unquoted); 2:6's taunt-song, given as spoken, quoted.
- Names: the settled books' forms with their macrons (search `text/*.usfm`); list those with no answer.
- 1738's misprints (transcription item 7) are read as the word meant in the edited text: list each with its evidence for Claude to apply to
  the draft (as `hos-draft-fixes.md`; `hab-draft-fixes.md` for this book); do not edit the draft.

## Output (in `data/review/hab1-3-phase2/`)

Only your own files: `rN-layout.tsv`, `rN-forms.tsv`, `rN.md`, written a chapter at a time. Be economical: one script that prints each verse
beside the KJV, BSB (layout) and preview. Do not run `propose`; edit nothing else. Scratch outside the repo.
Final message: rows written and the judgment calls for Claude to see, in a few lines.

| id | chapters |
|---|---|
| r1 | all |
