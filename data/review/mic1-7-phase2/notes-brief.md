# Micah and Nahum: brief for the notes reader (phase 2)

*2026-12-09.* One reader, both books (the KJV's numbering, which the drafts and previews use). Repo (Windows):
`C:\Users\nathanjamesanderson\Documents\biblia-castellionis`. **Read `../hos1-14-phase2/notes-brief.md` and what it points to
(`../dan1-12-phase2/notes-brief.md`) first: everything there applies**, and model the form on `../hos1-14-phase2/notes.md` and the settled
Joel, Amos and Jonah notes (`../joel1-3-phase2/notes.md`, `../amos1-9-phase2/notes.md`, `../jonah1-4-phase2/notes.md`), with their edition
summaries (`../hos1-14-edition.md` item 4, `../amos1-9-edition.md`, `../jonah1-4-edition.md`: what was accepted and what left out, and why). Write
**two files**: `notes.md` here (Micah) and `../nah1-3-phase2/notes.md` (Nahum), a section at a time, a progress line at the top of each. Leave
every **Decision:** line blank.

- Inputs: `../mic-notes-candidates.md`, `../nah-notes-candidates.md`; the previews `text/draft/MIC.preview.usfm`, `NAM.preview.usfm`; the printed
  texts `text/orig/MIC.usfm`, `NAM.usfm`; `../mic1-7-transcription.md`, `../nah1-3-transcription.md`.
- **1738's footnotes**: the `%` rows of `data/witnesses/read-1738/Mic1-7.tsv` (*r)*–*e)*) and `Nah1-3.tsv` (*f)*–*b)*). Which are Castellio's (1554's
  annotations *IN MICHAEAM*, *IN NAHVM*; 1573's margins and *ANNOTATIO.* blocks: find the canvases by the search API), and does any meet the bar.
  1738's asterisks with no footnote (Micah 2:4, 3:6, 5:1, 5:3, 5:5; Nahum 2:5, 3:14, 3:16): check whether they stand at annotation lemmas.
- Known candidates to weigh. **Micah**: 1:10–15 (the wordplay on the towns' names, as Amos 8:2's pun), 2:12–13, 4:1–3 (Isaiah 2:2–4's parallel),
  **5:2** (*Bethlehena Ephrata*, quoted in Matt 2:6: compare Castellio's Matthew in `text/MAT.usfm`), 5:5 (*Erit autem is pax*), 6:8, **7:6** (Matt
  10:35–36), 6:16 *amriana* (Omri). **Nahum**: 1:1 (*Elcesaei*), 1:15 (Isaiah 52:7, Rom 10:15), 2:7 *Husaba* (Huzzab: a name or a word), 3:8
  *Diospolim* (No-Amon: Castellio's identification with the Greek name, as the LXX), 3:9. Expect a few notes.
- Apply lines checked against the previews: `python -m pipeline review check data/review/mic1-7-phase2/notes.md --to text/draft/MIC.preview.usfm`
  (and Nahum's against `NAM.preview.usfm`). The previews are verse (`\q1`/`\q2` lines): an Apply line's old text must include any line marker inside
  it (e.g. `ō orce: \q1 sōlātiō`). The previews will be rebuilt after the verse readers' merge; keep the old text short.
- Facts about the 1554 and 1573 editions go into `docs/editions.md` (Micah and Nahum sections after Jonah's, evidence cited, the unverified marked).

Report at the end in a few lines: notes proposed (verse, kind), those left out near the bar, and anything the edition summaries must ask Nathan.
