# Malachi 1–4, phase 2: the verse readers' brief (2026-12-09)

Phase 2 of decision 85 (PLAN.md §4) for Malachi, done exactly as Hosea's was (settled the same day). Repo (Windows):
`C:\Users\nathanjamesanderson\Documents\biblia-castellionis`. **Read `data/review/hos1-14-phase2/BRIEF.md` first and everything it points
to (Ezekiel's and Daniel's briefs with their "Conventions after rN" sections), then `data/review/hos1-14-edition.md` (Hosea's settled
conventions: quotation marks, verse lines, stanza breaks, names) and Hosea's readers' reports `hos1-14-phase2/r1.md`–`r3.md`, `p1.md`–`p3.md`**;
everything there applies, with Mal for Hos, `mal1-4-phase2/` for the folder, and the date 2026-12-09 on every note. Row formats:
`data/decisions/Hos.layout.tsv`, `Hos.forms.tsv`. The settled prophets: `text/HOS.usfm`, `text/JOL.usfm`, `text/AMO.usfm`, `text/OBA.usfm`, `text/JON.usfm`, `text/ZEP.usfm`, `text/HAG.usfm`, `text/ISA.usfm`.

**Save as you go**: write your files a chapter at a time.

## Inputs

- `text/draft/MAL.usfm`: the draft, **already in the KJV's numbering** (`data/versification/Mal.draft.edits.tsv` applied). Layout row ids are
  `Mal.C.V` in this numbering.
- `data/review/mal1-4-chNN.md` (propose's flags), `text/draft/MAL.preview.usfm` (macrons), `text/orig/MAL.usfm` (the printed text, approved,
  1738's numbering; never edit), `data/review/mal1-4-transcription.md` (its items 3 and 7: numbering and words to look at).
- Parallels `sources/parallel/<kjv|bsb|wlc|lxx|vulgate>/Mal.tsv` (use `pipeline.parallel.aligned(key, 'Mal')` for the KJV's numbering).
  Follow the BSB's lines (verse `q1/q2`, prose where it has prose), as Hosea's readers did.
- Quotation conventions as Hosea's (hos1-14-edition.md, State): the oracle unquoted, *inquit Jōva* inside it the book's voice; words given
  as spoken inside it quoted; reported speech and predicates unquoted; narrative speech (Amos 7:10–17, the visions' dialogues) quoted as in
  the narrative books.
- Malachi is a set of disputations: the Lord's speech through the prophet is oracle (unquoted, as Hosea's and Amos's), and the people's retorts he quotes (*Quibus in rebus nos amas?*, 1:2 and the like, after *dicitis* or *inquitis*) are words given as spoken inside it, so quoted; 3:16's narrative and 3:14–15's report of what the people said as the BSB has them. Prose or verse as the BSB's lines. 1:1 *Minax oraculum …* is the book's title sentence (`m`, as Habakkuk's and Nahum's 1:1). 1738 prints four chapters as the KJV. The draft is versified (`data/versification/Mal.draft.edits.tsv`: 1:2/3 at *Esaum autem odi*). `mal-draft-fixes.md` is already applied (2:6 *recte*).
- Names: the settled books' forms with their macrons (search `text/*.usfm`); list those with no answer.
- 1738's misprints (transcription item 7) are read as the word meant in the edited text: list each with its evidence for Claude to apply to
  the draft (as `hos-draft-fixes.md`; `mal-draft-fixes.md` for this book); do not edit the draft.

## Output (in `data/review/mal1-4-phase2/`)

Only your own files: `rN-layout.tsv`, `rN-forms.tsv`, `rN.md`, written a chapter at a time. Be economical: one script that prints each verse
beside the KJV, BSB (layout) and preview. Do not run `propose`; edit nothing else. Scratch outside the repo.
Final message: rows written and the judgment calls for Claude to see, in a few lines.

| id | chapters |
|---|---|
| r1 | all |
