# Obadiah and Jonah: brief for the notes reader (phase 2)

*2026-12-09.* One reader, both books (the KJV's numbering, which the drafts and previews use). Repo (Windows):
`C:\Users\nathanjamesanderson\Documents\biblia-castellionis`. **Read `../hos1-14-phase2/notes-brief.md` and what it points to
(`../dan1-12-phase2/notes-brief.md`) first: everything there applies**, and model the form on `../hos1-14-phase2/notes.md` and the Joel and Amos notes (`../joel1-3-phase2/notes.md`, `../amos1-9-phase2/notes.md`, if written) (with
`../hos1-14-edition.md` item 4: what was accepted and what left out, and why). Write **two files**: `../obad1-phase2/notes.md` (Obadiah) and
`notes.md` here (Jonah), a section at a time, a progress line at the top of each. Leave every **Decision:** line blank.

- Inputs: `../obad-notes-candidates.md`, `../jonah-notes-candidates.md`; the previews `text/draft/OBA.preview.usfm`, `JON.preview.usfm`; the printed
  texts `text/orig/OBA.usfm`, `JON.usfm` (1738's numbering: Jonah's follows the Hebrew at 1:17/2:1 and 2:10/3:1, see the transcription);
  `../obad1-transcription.md`, `../jonah1-4-transcription.md`.
- **1738's footnotes**: the `%` rows of `data/witnesses/read-1738/Obad1.tsv` (k)–o)) and `Jonah1-4.tsv` (p), q)). Which are Castellio's (1554's
  annotations *IN ABDIAM*, *IN IONAM* after *IN OSEAM* on canvas 862; 1573's margins and *ANNOTATIO.* blocks: find the canvases by the search API), and
  does any meet the bar. 1738's asterisk with no footnote (Obadiah 1:16): check whether it stands at an annotation lemma.
- Known candidates to weigh. **Obadiah**: 1:1 (*Abdiæ oraculum*), 1:7, 1:20 (*Sepharad*, *Sarephath*: names), the parallel with Jeremiah 49:7–22
  (1738's note *k) vide Ierem. 49, 16*). **Jonah**: 1:3 *in Ciliciam* for Tarshish (Castellio's own identification: compare his other *Tarshish*
  places in the settled books), 1:17 *ingentem piscem* (Matt 12:40's *cētus*), 3:3 *urbs divinae magnitudinis*, 3:4 forty days (the LXX's three), 4:6
  *cucurbitam* (the gourd/ricinus/ivy dispute: Jerome's *hedera*), 4:11. Expect a few notes.
- Apply lines checked against the previews: `python -m pipeline review check data/review/jonah1-4-phase2/notes.md --to text/draft/JON.preview.usfm`
  (and Obadiah's against `OBA.preview.usfm`). The previews are verse (`\q1`/`\q2` lines): an Apply line's old text must include any line marker inside
  it (e.g. `ō orce: \q1 sōlātiō`).
- Facts about the 1554 and 1573 editions go into `docs/editions.md` (Obadiah and Jonah sections after Amos's, evidence cited, the unverified marked).

Report at the end in a few lines: notes proposed (verse, kind), those left out near the bar, and anything the edition summaries must ask Nathan.
