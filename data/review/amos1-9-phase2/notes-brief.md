# Joel and Amos: brief for the notes reader (phase 2)

*2026-12-09.* One reader, both books (the KJV's numbering, which the drafts and previews use). Repo (Windows):
`C:\Users\nathanjamesanderson\Documents\biblia-castellionis`. **Read `../hos1-14-phase2/notes-brief.md` and what it points to
(`../dan1-12-phase2/notes-brief.md`) first: everything there applies**, and model the form on `../hos1-14-phase2/notes.md` (with
`../hos1-14-edition.md` item 4: what was accepted and what left out, and why). Write **two files**: `../joel1-3-phase2/notes.md` (Joel) and
`notes.md` here (Amos), a section at a time, a progress line at the top of each. Leave every **Decision:** line blank.

- Inputs: `../joel-notes-candidates.md` (3 BSB notes naming a version), `../amos-notes-candidates.md` (1 with MT, 2 other, 9 numerals); the
  previews `text/draft/JOL.preview.usfm`, `AMO.preview.usfm`; the printed texts `text/orig/JOL.usfm`, `AMO.usfm` (1738's numbering = the KJV's
  but for clause shifts, see the transcriptions); `../joel1-3-transcription.md`, `../amos1-9-transcription.md`.
- **1738's footnotes**: the `%` rows of `data/witnesses/read-1738/Joel1-3.tsv` (t)–g)) and `Amos1-9.tsv` (about 40). Which are Castellio's
  (1554's annotations, 1573's margins and *ANNOTATIO.* blocks: find the canvases by the search API), and does any meet the bar. 1738's asterisks
  with no footnote (Joel 1, Amos 4:12, 5:25, 6:3, 6:12): check whether they stand at Castellio's annotation lemmas (*IN IOELEM*, *IN AMOSVM*, 1554,
  after *IN OSEAM* on canvas 862), as Hosea's and Daniel's did.
- Known candidates to weigh. **Joel**: 2:28–32 (quoted at Acts 2:17–21: Castellio's Acts against his Joel), 2:30–31 (the LXX), 3:13 (Mark 4:29),
  3:10 (*cudite vomeres … in enses*, the reverse of Isa 2:4), the Hebrew's 3/4 chapters (a numbering, not a note). **Amos**: 1:1 (*ante terrae
  motum*), 2:7, 3:12 (the couch of Damascus), 4:3 *Armonam* (Harmon), 5:26 (*vestri regis umbraculum … signum*: Sakkuth and Kaiwan, quoted
  at Acts 7:42–43 from the LXX's *Moloch … Rephan*), 6:5, 6:12 (*bobus arabitur*: the moderns' "plow the sea with oxen"), 7:14 (*caprificarius*),
  8:2 (the wordplay *qayits/qets*), 9:11–12 (quoted at Acts 15:16–17 from the LXX: "the rest of men" for "Edom"), the numerals. Expect a few notes.
- Apply lines checked against the previews: `python -m pipeline review check data/review/amos1-9-phase2/notes.md --to text/draft/AMO.preview.usfm`
  (and Joel's against `JOL.preview.usfm`). The previews are verse (`\q1`/`\q2` lines): an Apply line's old text must include any line marker inside
  it (e.g. `ō orce: \q1 sōlātiō`).
- Facts about the 1554 and 1573 editions go into `docs/editions.md` (Joel and Amos sections after Hosea's, evidence cited, the unverified marked).

Report at the end in a few lines: notes proposed (verse, kind), those left out near the bar, and anything the edition summaries must ask Nathan.
