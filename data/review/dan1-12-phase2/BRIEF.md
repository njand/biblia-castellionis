# Daniel 1–12, phase 2: the verse readers' brief (2026-12-08)

Phase 2 of decision 85 (PLAN.md §4) for Daniel, done as Ezekiel's was (settled 2026-12-08). Repo (Windows):
`C:\Users\nathanjamesanderson\Documents\biblia-castellionis`. **Read `data/review/ezek1-48-phase2/BRIEF.md` first, all of it, with its
"Conventions after rN" sections and `r1.md`, `r2.md`**; everything there applies, with Dan for Ezek, `dan1-12-phase2/` for
`ezek1-48-phase2/`, and the date 2026-12-08 on every note. Also `CLAUDE.md`, `brief.md`, `data/decisions/Ezek.layout.tsv`/`Ezek.forms.tsv`
(row formats), and `text/EZK.usfm`, `text/2KI.usfm`.

## Inputs

- `data/review/dan1-12-phase2/DAN.versified.usfm`: the draft in the KJV's numbering (69 versification rows applied; chapters 13–14,
  Susanna and Bel, are not yours). Layout row ids are `Dan.C.V` in this numbering. **In chapter 3, the KJV's 3:23 holds
  Castellio's whole Greek insertion** (the *G. L.* line, Azarias's prayer, the Song of the Three; 1738's 24–91): one very long verse. Set it
  for the layout as the BSB/Brenton's would (prayer and song are verse; the narrative lines prose); the BSB has no text for it, so use
  Brenton's Greek (`sources/parallel/lxx`, the Prayer of Azariah and Song of the Three) and the Vulgate (`sources/parallel/vulgate/Dan.tsv`) as
  your guide, and make the row a prose-and-verse row as Prov 30:1 / Ezek rows do with a heading plus verse inside one row. Report what
  you did clearly in `r1.md`; Claude will review it. Keep the words exactly.
- `data/review/dan1-12-chNN.md` (propose's flags; 1738's numbering for 3 and 5), `text/draft/DAN.preview.usfm` (macrons, 1738's numbering; match
  words not numbers), `text/orig/DAN.usfm` (the printed text, approved, never edit), `data/review/dan1-14-transcription.md`.
- Parallels `sources/parallel/<kjv|bsb|wlc|lxx|vulgate>/Dan.tsv`. Daniel 2:4–7:28 is Aramaic in the Hebrew; the BSB sets Daniel mostly as prose,
  with verse for the songs and visions' poetry (Nebuchadnezzar's hymns 4:3, 4:34–35, 2:20–23, 6:26–27; check the BSB's `q1/q2`).
  Quotation conventions as Ezekiel's: words spoken are quoted (the king's commands, the courtiers' *O rex, in aeternum vive*, the dream
  tellings), narrative as prose, the angel's words to Daniel (8–12) quoted as a speech, *inquit* outside.
- Names: the settled books' forms (search `text/*.usfm`, above all 2 Kings, 2 Chronicles, Isaiah, Ezra, Nehemiah and Esther): *Nabuchodonosor*,
  *Daniel*, *Sidrac*, *Misac*, *Abdenago*, *Balsasar*, *Darius*, *Cyrus*, *Gabriel*, *Michael*, *Belteshazzar*; list those with no answer.

## Output (in `data/review/dan1-12-phase2/`)

Only your own files: `rN-layout.tsv`, `rN-forms.tsv`, `rN.md` (columns as Ezekiel's), written a chapter at a time. Be economical: one script that
prints each verse beside the KJV, BSB (layout) and preview. Do not run `propose`; edit nothing else. Scratch outside the repo. Final message: rows
written and the judgment calls for Claude to see, in a few lines.

| id | chapters |
|---|---|
| r1 | 1–4 |
| r2 | 5–8 |
| r3 | 9–12 |
