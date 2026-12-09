# Jonah 1–4, phase 2: the verse readers' brief (2026-12-09)

Phase 2 of decision 85 (PLAN.md §4) for Jonah, done exactly as Hosea's was (settled the same day). Repo (Windows):
`C:\Users\nathanjamesanderson\Documents\biblia-castellionis`. **Read `data/review/hos1-14-phase2/BRIEF.md` first and everything it points
to (Ezekiel's and Daniel's briefs with their "Conventions after rN" sections), then `data/review/hos1-14-edition.md` (Hosea's settled
conventions: quotation marks, verse lines, stanza breaks, names) and Hosea's readers' reports `hos1-14-phase2/r1.md`–`r3.md`, `p1.md`–`p3.md`**;
everything there applies, with Jonah for Hos, `jonah1-4-phase2/` for the folder, and the date 2026-12-09 on every note. Row formats:
`data/decisions/Hos.layout.tsv`, `Hos.forms.tsv`. The settled prophets: `text/HOS.usfm`, `text/ISA.usfm`, `text/EZK.usfm`.

**Save as you go**: write your files a chapter at a time.

## Inputs

- `text/draft/JON.usfm`: the draft, **already in the KJV's numbering** (`data/versification/Jonah.draft.edits.tsv` applied). Layout row ids are
  `Jonah.C.V` in this numbering.
- `data/review/jonah1-4-chNN.md` (propose's flags), `text/draft/JON.preview.usfm` (macrons), `text/orig/JON.usfm` (the printed text, approved,
  1738's numbering; never edit), `data/review/jonah1-4-transcription.md` (its items 3 and 7: numbering and words to look at).
- Parallels `sources/parallel/<kjv|bsb|wlc|lxx|vulgate>/Jonah.tsv` (use `pipeline.parallel.aligned(key, 'Jonah')` for the KJV's numbering).
  Follow the BSB's lines (verse `q1/q2`, prose where it has prose), as Hosea's readers did.
- Quotation conventions as Hosea's (hos1-14-edition.md, State): the oracle unquoted, *inquit Jōva* inside it the book's voice; words given
  as spoken inside it quoted; reported speech and predicates unquoted; narrative speech (Amos 7:10–17, the visions' dialogues) quoted as in
  the narrative books.
- Jonah is narrative (prose, speech quoted as in the narrative books) with one psalm, 2:2–9, verse on the BSB's lines (1738 prints it as prose). The draft is versified (1:17/2:1 opens chapter 2 mid-sentence, 2:10/3:1).
- Names: the settled books' forms with their macrons (search `text/*.usfm`); list those with no answer.
- 1738's misprints (transcription item 7) are read as the word meant in the edited text: list each with its evidence for Claude to apply to
  the draft (as `hos-draft-fixes.md`); do not edit the draft.

## Output (in `data/review/jonah1-4-phase2/`)

Only your own files: `rN-layout.tsv`, `rN-forms.tsv`, `rN.md`, written a chapter at a time. Be economical: one script that prints each verse
beside the KJV, BSB (layout) and preview. Do not run `propose`; edit nothing else. Scratch outside the repo.
Final message: rows written and the judgment calls for Claude to see, in a few lines.

| id | chapters |
|---|---|
| r1 | all |
