# Judith: brief for the notes reader (phase 2)

*2026-12-11.* One reader, Judith 1–16 in 1738's numbering (344 verses; decision 90). Repo (Windows):
`C:\Users\nathanjamesanderson\Documents\biblia-castellionis`. **Read `../tob1-14-phase2/notes-brief.md` and its result
`../tob1-14-phase2/notes.md`, then `../1esd1-9-phase2/notes.md`, and what they point to (`../zech1-14-phase2/notes-brief.md`,
`../esth1-10-phase2/notes.md`): everything there applies** (the form of `notes.md`, the bar, Apply lines, `docs/editions.md`). Write
`notes.md` here, a section at a time, a progress line at the top. Leave every **Decision:** line blank. **Be economical**: the work is
the items below, not a sweep of every verse.

## Inputs

- `../jdt-notes-candidates.md` (Castellio's marks in 94 verses); `maps.md` here (the Vulgate's and the Greek's numbering against 1738's,
  the crossings, and "For the notes search"); `STATUS.md` here; `r1.md`–`r4.md` here (the verse readers' leads);
  `../jdt1-16-transcription.md`; `../jdt1-16-draft-fixes.md` (§1 the 241 marks dropped); `text/draft/JDT.preview.usfm` (the edited
  text); `text/orig/JDT.usfm` (the printed text, marks in place). 1738's six footnotes are the `%` rows of
  `data/witnesses/read-1738/Jdt1-16.tsv` (7:2 *L. viginti. G. viginti duo.*; 7:17 *Ammonitæ legitur …*; 8:1 the Vulgate's genealogy;
  14:15 *L. muros ex suis cauernis egressos.*; 16:19 *scilicet propter cædem.*): Castellio's margins (1554 at MDZ bsb10196330, 1573 at
  MDZ bsb10141277: search API in `CLAUDE.md`, Sources; 1573's Judith from canvas 338) or the Leipzig editors'? Does any meet the bar?
- Parallels: `sources/parallel/<vulgate|lxx|web>/Jdt.tsv`, under 1738's ids by `pipeline.parallel.aligned(key, 'Jdt')`.

## Required (as Tobit's decision 92)

1. **One note at the head of the book** (anchor 1:1) explaining Castellio's *L.* … *G.* marks, which the edited text drops: what they
   bracket (passages from the Latin, the Vulgate, inside his text from the Greek), how much of the book they cover, that the printed
   text keeps them; and anything his preface or annotations on Judith in 1554/1573 say about his source (as 3 Esdras's head note used
   his 3:7 annotation). Short, in the settled notes' Latin, worded as Tobit's and 3 Esdras's head notes.

## Candidates to weigh against the bar

- The footnotes above (7:2's numbers are his own apparatus: one note may give both; 14:15 the mice; 16:19).
- `maps.md`'s list: the Vulgate's different numbers (1:2, 2:1, 7:2, 7:11, 8:4); 11:1's Vulgate phrase without a mark; Vulgate 8:14
  unaligned; Vulgate 16:26–27.
- The famous places, for plot or theological weight only (decision 88; Esther's and Tobit's accepted notes as the measure): Achior's
  speech (5), Judith's prayer (9), the beheading (13), Achior's circumcision (14:6 or as 1738 numbers it), the song (16).
- Names with no lexicon answer that may be a known person under another form (r1–r4's tables: *Gothoniēlis* = Othniel?).

## Output

`notes.md` here, with **Apply** lines checked against the preview (`python -m pipeline review check jdt1-16-phase2/notes.md --to
text/draft/JDT.preview.usfm`; the old text short and inside one line). Facts about the 1554 and 1573 Judith (its marks, notes, preface,
place) go into `docs/editions.md`, in a new section "Judith in 1554 and 1573" after "Judith in 1738" (evidence cited, the unverified
marked). Edit nothing else. Final message: notes proposed (verse, kind), those left out near the bar, questions for Nathan, in a few
lines.
