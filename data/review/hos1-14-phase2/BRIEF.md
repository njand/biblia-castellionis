# Hosea 1–14, phase 2: the verse readers' brief (2026-12-09)

Phase 2 of decision 85 (PLAN.md §4) for Hosea, done as Ezekiel's and Daniel's were. Repo (Windows):
`C:\Users\nathanjamesanderson\Documents\biblia-castellionis`. **Read `data/review/ezek1-48-phase2/BRIEF.md` first, all of it, with its
"Conventions after rN" sections and `r1.md`, `r2.md`; then `data/review/dan1-12-phase2/BRIEF.md`**; everything there applies, with Hos for
Ezek/Dan, `hos1-14-phase2/` for their folders, and the date 2026-12-09 on every note. Also `CLAUDE.md`, `brief.md`,
`data/decisions/Ezek.layout.tsv`/`Ezek.forms.tsv` and `Dan.layout.tsv`/`Dan.forms.tsv` (row formats), and `text/EZK.usfm`, `text/ISA.usfm`,
`text/DAN.usfm` (the settled prophets: their verse, quotation and name conventions).

**Save as you go**: write your files a chapter at a time (a quota reset is close).

## Inputs

- `text/draft/HOS.usfm`: the draft, **already in the KJV's numbering** (16 versification rows applied,
  `data/versification/Hos.draft.edits.tsv`). Layout row ids are `Hos.C.V` in this numbering.
- `data/review/hos1-14-chNN.md` (propose's flags, KJV numbering), `text/draft/HOS.preview.usfm` (macrons, KJV numbering),
  `text/orig/HOS.usfm` (the printed text, approved, 1738's numbering; never edit), `data/review/hos1-14-transcription.md`.
- Parallels `sources/parallel/<kjv|bsb|wlc|lxx|vulgate>/Hos.tsv` (WLC/LXX in the Hebrew's numbering: use
  `pipeline.parallel.aligned(key, 'Hos')`). The BSB sets Hosea almost all as verse (`q1/q2`): follow its lines, as Isaiah's and
  Jeremiah's readers did, with prose where the BSB has prose (1:1–9, 3:1–5 narrative).
- Quotation conventions as the settled prophets': the LORD's speech in Hosea is mostly the prophet's oracle with no frame (no marks, as
  Isaiah); quote words given as spoken inside it (*dicite fratribus vestris*, the people's *agite, redeamus ad Jovam*, Ephraim's sayings,
  14:2–3's prayer), *inquit* outside.
- Names: the settled books' forms (search `text/*.usfm`, above all 2 Kings, 2 Chronicles, Isaiah): Castellio's *Osea*, *Beeri*, *Ozias*,
  *Iothamus*, *Achazus*, *Ezechias*, *Ieroboamus*, *Ioas*, *Gomer*, *Diblaim*, *Iezrael*, *Ephraimita*, *Samaria*, *Bethauen*, *Galgala*, *Gabaa*,
  *Rama*, *Adama*, *Seboim*, *Achor*, *Baal*, *Assyrius*, *Iarebus* and the rest as the draft spells them; take each settled form with its
  macrons from the settled books, and list those with no answer.

## Output (in `data/review/hos1-14-phase2/`)

Only your own files: `rN-layout.tsv`, `rN-forms.tsv`, `rN.md` (columns as Ezekiel's/Daniel's), written a chapter at a time. Be economical: one
script that prints each verse beside the KJV, BSB (layout) and preview. Do not run `propose`; edit nothing else. Scratch outside the repo.
Final message: rows written and the judgment calls for Claude to see, in a few lines.

| id | chapters |
|---|---|
| r1 | 1–4 |
| r2 | 5–9 |
| r3 | 10–14 |
