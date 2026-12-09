# Habakkuk, Zephaniah and Haggai: brief for the notes reader (phase 2)

*2026-12-09.* One reader, three books (the KJV's numbering, which the drafts and previews use). Repo (Windows):
`C:\Users\nathanjamesanderson\Documents\biblia-castellionis`. **Read `../hos1-14-phase2/notes-brief.md` and what it points to
(`../dan1-12-phase2/notes-brief.md`) first: everything there applies**, and model the form on `../hos1-14-phase2/notes.md` and the settled
Joel, Amos and Jonah notes (`../joel1-3-phase2/notes.md`, `../amos1-9-phase2/notes.md`, `../jonah1-4-phase2/notes.md`), with their edition
summaries (`../hos1-14-edition.md` item 4, `../amos1-9-edition.md`, `../jonah1-4-edition.md`: what was accepted and what left out, and why). Write
**three files**: `notes.md` here (Habakkuk), `../zeph1-3-phase2/notes.md` and `../hag1-2-phase2/notes.md`, a section at a time, a progress line at
the top of each. Leave every **Decision:** line blank.

- Inputs: `../hab-notes-candidates.md`, `../zeph-notes-candidates.md`, `../hag-notes-candidates.md`; the previews `text/draft/HAB.preview.usfm`,
  `ZEP.preview.usfm`, `HAG.preview.usfm`; the printed texts `text/orig/HAB.usfm`, `ZEP.usfm`, `HAG.usfm`; the three transcriptions
  (`../hab1-3-`, `../zeph1-3-`, `../hag1-2-transcription.md`; Haggai's item 3 on 1738's numbering).
- **1738's footnotes**: the `%` rows of `data/witnesses/read-1738/Hab1-3.tsv`, `Zeph1-3.tsv`, `Hag1-2.tsv`. Which are Castellio's (1554's
  annotations; 1573's margins and *ANNOTATIO.* blocks: find the canvases by the search API), and does any meet the bar. Habakkuk 2:17's asterisk
  with no footnote: check whether it stands at an annotation lemma.
- Known candidates to weigh. **Habakkuk**: **2:4** *justus fide sua vivet* (Rom 1:17, Gal 3:11, Heb 10:38: compare Castellio's Romans, Galatians,
  Hebrews in `text/`), 1:5 (Acts 13:41, which follows the LXX's *despisers*), 2:3 (Heb 10:37), 3:1 *ad defensiones* (Shigionoth: a musical term he
  renders as a word), *Sela* (3:3, 3:9, 3:13), 3:19's close. **Zephaniah**: 1:4 (*Chemarim*), 1:5 *Malcham*, 1:11 *Molaris* (Maktesh), 2:14, 3:9
  (*labium purum*), 3:17. **Haggai**: 1:1 (*Darius*), 2:7 (*the desire of all nations*: the Vulgate's *desideratus cunctis gentibus*, a Messianic
  reading, against the moderns' *treasures*), 2:6 (Heb 12:26), 2:23 (the signet). Expect a few notes.
- Apply lines checked against the previews (`python -m pipeline review check <notes.md> --to text/draft/<USFM>.preview.usfm`). The previews are verse
  (`\q1`/`\q2` lines) where the book is verse: an Apply line's old text must include any line marker inside it. The previews will be rebuilt after the
  verse readers' merge; keep the old text short.
- Facts about the 1554 and 1573 editions go into `docs/editions.md` (Habakkuk, Zephaniah and Haggai sections after Nahum's, or after Jonah's if
  Nahum's is not yet written; evidence cited, the unverified marked).

Report at the end in a few lines: notes proposed (verse, kind), those left out near the bar, and anything the edition summaries must ask Nathan.
