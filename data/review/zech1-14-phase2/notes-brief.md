# Zechariah and Malachi: brief for the notes reader (phase 2)

*2026-12-09.* One reader, two books (the KJV's numbering, which the drafts and previews use). Repo (Windows):
`C:\Users\nathanjamesanderson\Documents\biblia-castellionis`. **Read `../hos1-14-phase2/notes-brief.md` and what it points to
(`../dan1-12-phase2/notes-brief.md`) first: everything there applies**, and model the form on `../hos1-14-phase2/notes.md` and the settled
notes of Joel, Amos, Jonah and Haggai (`../joel1-3-phase2/notes.md`, `../amos1-9-phase2/notes.md`, `../jonah1-4-phase2/notes.md`,
`../hag1-2-phase2/notes.md`), with their edition summaries (`../hos1-14-edition.md` item 4, `../amos1-9-edition.md`, `../jonah1-4-edition.md`,
`../hag1-2-edition.md`: what was accepted and what left out, and why; Micah, Nahum, Habakkuk and Zephaniah took none). Write **two files**:
`notes.md` here (Zechariah) and `../mal1-4-phase2/notes.md` (Malachi), a section at a time, a progress line at the top of each. Leave every
**Decision:** line blank.

- Inputs: `../zech-notes-candidates.md`, `../mal-notes-candidates.md`; the previews `text/draft/ZEC.preview.usfm`, `MAL.preview.usfm`; the
  printed texts `text/orig/ZEC.usfm`, `MAL.usfm` (1738's numbering; Zechariah 13 differs, `../zech1-14-transcription.md` item 3); the two
  transcriptions (`../zech1-14-`, `../mal1-4-transcription.md`).
- **1738's footnotes**: the `%` rows of `data/witnesses/read-1738/Zech1-14.tsv` and `Mal1-4.tsv` (Zechariah has notes *f)* to *i)* and more, e.g.
  5:3 *l) hunc locum verti, vt potui, non enim intelligo.*, Castellio admitting he does not understand the place; 9:11 *x) agni paschalis, qui
  Christus est.*). Which are Castellio's (1554's annotations; 1573's margins and *ANNOTATIO.* blocks: find the canvases by the search API), and
  does any meet the bar. The asterisks with no footnote (Zechariah 11:17, 14:5, 14:6; Malachi 2:15): check whether each stands at an
  annotation lemma.
- Known candidates to weigh. **Zechariah**: 9:9 (the king on an ass: Matt 21:5, John 12:15; compare Castellio's Matthew and John in `text/`),
  11:12–13 (thirty pieces of silver, *figulus*: Matt 27:9–10, which names Jeremiah), 12:10 (*quem confixerunt*: John 19:37, Rev 1:7; the
  Hebrew *me* against John's *him*), 13:7 (Matt 26:31, Mark 14:27), 14:5 (*Uzziah*'s earthquake), 6:12 (*Germen*, the Branch), 3:1–2
  (*satan*), 1:8 and 6:2–3 (the horses' colours), 12:11 (*Hadadrimmon*), 5:3 (his own admission, note *l)*). **Malachi**: 1:2–3 (Rom
  9:13), 1:11 (the pure offering), 3:1 (Matt 11:10, Mark 1:2, Luke 7:27), 4:2 (*sol justitiae*), 4:5–6 (Elijah: Matt 11:14, 17:10–13, Luke
  1:17; the Vulgate and LXX order of 4:4–6, `data/versification/lxx.map.tsv`), 2:16. Expect a few notes; the bar is the one Hosea's brief
  sets, and an NT quotation alone does not meet it.
- Apply lines checked against the previews (`python -m pipeline review check <notes.md> --to text/draft/<USFM>.preview.usfm`). The previews will
  be rebuilt after the verse readers' merge; keep the old text short, inside one line (no `\q` marker inside it where you can avoid one).
- Facts about the 1554 and 1573 editions go into `docs/editions.md` (Zechariah's and Malachi's sections, after Haggai's; Malachi's section exists:
  add to it; evidence cited, the unverified marked).

Report at the end in a few lines: notes proposed (verse, kind), those left out near the bar, and anything the edition summaries must ask Nathan.
