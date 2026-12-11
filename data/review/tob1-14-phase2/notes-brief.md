# Tobit: brief for the notes reader (phase 2)

*2026-12-09.* One reader, Tobit 1–14 in 1738's numbering (the draft's and the preview's; decision 90). Repo (Windows):
`C:\Users\nathanjamesanderson\Documents\biblia-castellionis`. **Read `../zech1-14-phase2/notes-brief.md` and what it points to first:
everything there applies** (the form of `notes.md`, the bar, Apply lines, `docs/editions.md`), and model the form on
`../zech1-14-phase2/notes.md` and `../esth1-10-phase2/notes.md` (Esther: a book with Greek additions; its accepted kind-C notes). Write
`notes.md` here, a section at a time, a progress line at the top. Leave every **Decision:** line blank. **Be economical**: Tobit has no
Hebrew and no BSB notes; the work is the handful of items below, not a sweep of every verse.

## Inputs

- `../tob-notes-candidates.md` (`pipeline notes Tob`: Castellio's marks in 41 verses, placed from the raw OCR); `maps.md` here (the
  numbering seams and **what Castellio has that the Vulgate and the Greek lack, and the reverse**); `STATUS.md` here (decisions and the
  readers' calls); `../tob1-14-transcription.md`; `../tob1-14-draft-fixes.md` (§1 the marks dropped, §2 the 13:6 remark taken out);
  `text/draft/TOB.preview.usfm` (the edited text); `text/orig/TOB.usfm` (the printed text, marks and remark in place).
- Parallels: `sources/parallel/<vulgate|lxx|web>/Tob.tsv`, under 1738's ids by `pipeline.parallel.aligned(key, 'Tob')`.
- 1738's two footnotes (`%` rows of `data/witnesses/read-1738/Tob1-14.tsv`): *b) Sara, princeps: Zara, aduersaria.* (3:7) and *c) L, et vnde
  nobis ades …* (5:5–6, a Vulgate reading). Are they Castellio's (1554's annotations, 1573's margins: MDZ search API, `CLAUDE.md` Sources)?
  Does either meet the bar?

## The notes required by decision 92 (write them; Nathan decided they stand)

1. **One note at the head of the book** (anchor: 1:0 or 1:1, as the form allows) explaining Castellio's marks, which the edited text
   drops: what *G.*, *L.* and *H.* bracket (Greek, Latin/Vulgate material set beside his Hebrew-based text), how much of the book they
   cover, and that the printed text (*As printed*) keeps them. Short, in the settled notes' Latin, as Esther's kind-C wording (*Castelliō ex
   Græcō addit …*) adapted.
2. **13:6, Castellio's remark** in his own words, *Hactenus ex hebræo. Quæ sequuntur præterea, habentur in Græca lingua et partim in
   Latina.*, given as his (in the edited spelling and macrons), placed at the end of 13:6.

## Candidates to weigh against the bar

- **Aquicar (1:30–31) and Achiacharus (14:14)**: one man (Greek Ἀχιάχαρος throughout); decision 88's "who is who" may want a note at
  14:14.
- **10:17–19**: Castellio's masculine participles give Raguel the farewell the Greek gives Edna (r2).
- **The passages only Castellio has** (`maps.md`, "For the notes search"): 1:13–17, 1:19, 1:24–29 (the Sennacherib story), 2:10, 2:12,
  3:5, 3:11, 4:12, 5:8, 8:21, 13:4–6. One note may cover them all (his Hebrew source) better than one each; or none, since the head note
  and 13:6 already say it. Recommend.
- **Where the Vulgate or the Greek has what he lacks** (the Vulgate's ages at 14:2, the Greek's Elymais, the dog), and the famous
  places: Raphael's self-revelation (12:15, *seven angels*), Asmodaeus (3:8), the fish (6), 4:15 (the negative Golden Rule), 12:8–9
  (almsgiving delivers from death). An apocryphal book's variants between recensions are many: the bar is plot or theological
  significance (decision 88; Esther's accepted notes as the measure), so expect a few notes besides the two required.
- Names in the preview with no lexicon answer (*Achior*, *Nabathus*, *Acrim*, *Nanathiel*): not notes, but say if any is a different
  person under a known name.

## Output

`notes.md` here, with **Apply** lines checked against the preview (`python -m pipeline review check tob1-14-phase2/notes.md --to
text/draft/TOB.preview.usfm`; the old text short and inside one line). Facts about the 1554 and 1573 Tobit (its notes, marks, numbering, its
place in the volume) go into `docs/editions.md`'s Tobit section (exists; add to it, evidence cited, the unverified marked). Edit nothing else.
Final message: notes proposed (verse, kind), those left out near the bar, anything the edition summary must ask Nathan, in a few lines.
