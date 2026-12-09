# Hosea: brief for the notes reader (phase 2)

*2026-12-09.* One reader, chapters 1–14 (the KJV's numbering, which the draft and the preview use). Repo (Windows):
`C:\Users\nathanjamesanderson\Documents\biblia-castellionis`. **Read `../dan1-12-phase2/notes-brief.md` first (Ezekiel's and Daniel's brief):
everything there applies, with Hosea for Ezekiel**, `hos1-14-phase2/` for the folder, and these differences. Models of the form:
`../dan1-12-phase2/notes.md` and `../dan1-14-edition.md`, then `../jer1-52-phase2/notes.md`.

- Write `notes.md` here, a section at a time, with a line at the top saying how far you got (a quota reset is close). Leave every
  **Decision:** line blank.
- Inputs: `../hos-notes-candidates.md` (already in the KJV's numbering: 8 BSB notes naming a version, 2 numerals, no G.…H. marks); the
  preview `text/draft/HOS.preview.usfm`; the printed text `text/orig/HOS.usfm` (1738's numbering); `../hos1-14-transcription.md`.
- **1738's footnotes**: the `%` rows of `data/witnesses/read-1738/Hos1-14.tsv` (about 70 lettered notes, b) on leaf 1022 to s) on 1029;
  the word each hangs on is in `../hos1-14-readers/reader-NN.md`). Mostly glosses; several are Christian readings (*Christiani*, *Messiam*,
  *christianitatis*, 6:2 *cum Christo, qui tertio die reuixit*). Decide which are Castellio's (compare 1554's and 1573's margins) and whether
  any meets the bar; the edition does not print 1738's footnotes as such (decision 67).
- Known candidates to weigh, Hosea's: 1:2–3 (the wife of whoredoms), 1:7 (the LXX), 1:10–2:1 (the Hebrew's numbering), 2:15 *Achor*, 2:16 *Ishi*/*Baali*,
  4:7, 5:13 / 10:6 *Jareb*, 6:7 (*ut Adamus*: Adam or "like men"), 7:14, 10:14 *Shalman*, 11:1 (*ex Aegypto filium meum*: Matt 2:15),
  12:4–5 (Jacob and the angel), 13:14 (*ero tua pestis, o mors*: 1 Cor 15:55, the LXX's "where is thy victory"), 13:16/14:1, 14:2 (*vitulos labiorum*:
  Castellio's *labrorum nostrorum tauros*, the LXX's "fruit of our lips", Heb 13:15). Expect a handful of notes.
- Apply lines checked against the preview: `python -m pipeline review check data/review/hos1-14-phase2/notes.md --to text/draft/HOS.preview.usfm`.
- Facts about the 1554 and 1573 editions go into `docs/editions.md` (a Hosea section after Daniel's, evidence cited, the unverified marked).

Report at the end in a few lines: notes proposed (verse, kind), those left out near the bar, and anything the edition summary must ask Nathan.
