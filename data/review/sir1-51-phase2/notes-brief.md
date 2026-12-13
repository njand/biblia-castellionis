# Sirach: brief for the notes reader (phase 2)

*2026-12-13.* One reader, Sirach 0–51 in 1738's numbering (1,570 verses, the translator's preface as chapter 0, verses 1–9;
decisions 90, 107). Repo (Windows): `C:\Users\nathanjamesanderson\Documents\biblia-castellionis`. **Read
`../wis1-19-phase2/notes-brief.md` and its result `../wis1-19-phase2/notes.md`, then `../jdt1-16-phase2/notes.md`, and what they point
to: everything there applies** (the form of `notes.md`, the bar, Apply lines, `docs/editions.md`). Write `notes.md` here, a section
at a time, a progress line at the top. Leave every **Decision:** line blank. **Be economical**: the work is the items below, not a
sweep of 1,570 verses. Write as you go, so nothing is lost if you stop.

## Inputs

- `../sir-notes-candidates.md` (Castellio's marks in 234 verses, from the raw OCR: use it only to count and place them);
  `maps.md` here (the Vulgate's and the Greek's numbering against 1738's; chapters 30–36 stand in a different order in the Greek);
  `STATUS.md` here; `r1.md`–`r8.md` here (the verse readers' leads: grep them for *note*, *bracket*, *parenthes*, *Vulgate*, *Greek*);
  `../sir1-51-transcription.md` (the marks, the 144 footnotes); `../sir1-51-draft-fixes.md` (§1 the 507 marks dropped);
  `text/draft/SIR.preview.usfm` (the edited text); `text/orig/SIR.usfm` (the printed text, marks in place).
- 1738's footnotes are the `%` rows of `data/witnesses/read-1738/Sir1-51.tsv`. As for Wisdom: are they Castellio's (1554 at MDZ
  bsb10196330, 1573 at MDZ bsb10141277; search API in `CLAUDE.md`, Sources) or the Leipzig editors'? Check a few in 1573 and say;
  does any meet the bar?
- Parallels: `sources/parallel/<vulgate|lxx|web>/Sir.tsv`, under 1738's ids by `pipeline.parallel.aligned(key, 'Sir')`.

## Required (as Tobit's, Judith's and Wisdom's head notes, decision 92)

1. **One note at the head of the book** (anchor 1:1, or 0:1 if the preface is the better place: say which and why) explaining
   Castellio's *L.* … *G.* / *G.* … *H.* marks, which the edited text drops: what they bracket, how many passages (count them from
   `../sir1-51-draft-fixes.md` §1), that the printed text keeps them; and what his preface or annotations on Ecclesiasticus in
   1554/1573 say about his source. If the same note should say a word on his parentheses (below), fold it in. Short, in the settled
   notes' Latin, worded as the earlier head notes.

## Candidates to weigh against the bar

- **Castellio's own brackets**: 24:41 *Ego vero (sapientia)*; 38:37–38 (a bracket the verse reader took out, decision 101's practice:
  check that call); 50:31–32 *(qui sapientia pios imbuit. Praedicetur Deus in perpetuum) etiam atque etiam.*, kept, crossing the verse
  number, its words in neither the Vulgate nor the Greek. What are they (his additions, a doxology from somewhere)? A note, or a clause
  in the head note?
- **29:15** *adferet* (1738) against *auferet* (1750 or others): which does the sense and the Greek support? A note only if a reader
  would be misled; otherwise a line for the edition summary.
- **17:30**: hard to construe (see `r3.md`); does the Greek or Vulgate explain it? Note or not.
- **The order of 30–36**: Castellio follows the Latin order, the Greek differs (maps.md). A clause in the head note, probably.
- **The preface (chapter 0)**: the Greek translator's prologue; the Vulgate prints it as a *prologus* (its 1:1 per maps.md). A note
  only if useful.
- **50:28** *montis Samariae* (1738) against 1750 *montibus*: below the bar unless you find otherwise.
- The famous places, for theological weight only (decision 88): 24 (Wisdom's self-praise, *Ego ex ore Altissimi*), 44:1 (*Laudemus
  viros gloriosos*), 15:14 (free will, *reliquit illum in manu consilii sui*), 17:1, 25:24 (sin began with a woman). A note only where
  Castellio's Latin departs from the Vulgate's familiar words in a way a reader would want to know.

## Output

`notes.md` here, with **Apply** lines checked against the preview (`python -m pipeline review check
data/review/sir1-51-phase2/notes.md --to text/draft/SIR.preview.usfm`; the old text short and inside one line). Facts about the 1554
and 1573 Ecclesiasticus (its marks, notes, preface, place) go into `docs/editions.md`, in a new section "Ecclesiasticus in 1554 and
1573" after the Wisdom sections (evidence cited, the unverified marked). Edit nothing else. Final message: notes proposed (verse,
kind), those left out near the bar, questions for Nathan, in a few lines.
