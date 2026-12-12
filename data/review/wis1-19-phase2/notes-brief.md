# Wisdom: brief for the notes reader (phase 2)

*2026-12-12.* One reader, Wisdom 1–19 in 1738's numbering (434 verses; decision 90). Repo (Windows):
`C:\Users\nathanjamesanderson\Documents\biblia-castellionis`. **Read `../jdt1-16-phase2/notes-brief.md` and its result
`../jdt1-16-phase2/notes.md`, then `../tob1-14-phase2/notes.md`, and what they point to: everything there applies** (the form of
`notes.md`, the bar, Apply lines, `docs/editions.md`). Write `notes.md` here, a section at a time, a progress line at the top. Leave
every **Decision:** line blank. **Be economical**: the work is the items below, not a sweep of every verse.

## Inputs

- `../wis-notes-candidates.md` (Castellio's marks in 10 verses, from the raw OCR); `maps.md` here (the Vulgate's and the Greek's
  numbering against 1738's, and its list "For the notes search"); `STATUS.md` here; `r1.md`–`r4.md` here (the verse readers' leads);
  `../wis1-19-transcription.md` (item 6 the marks, item 7 the footnotes); `../wis1-19-draft-fixes.md` (§1 the 22 marks dropped);
  `../wis-orig-fixes.md`; `text/draft/WIS.preview.usfm` (the edited text); `text/orig/WIS.usfm` (the printed text, marks in place).
- 1738's 44 footnotes are the `%` rows of `data/witnesses/read-1738/Wis1-19.tsv`: glosses (*a) Deus potens.*), summaries (*k) Impiorum
  conditio.*), a few explanations (766 *g) Leuius peccant, qui Dei opera …*; 769 *p) Manna, quæ nix quædam …*), one cross-reference
  (758 *Vide Ecclésiastici 16,4.*). Castellio's own margins (1554 at MDZ bsb10196330, 1573 at MDZ bsb10141277: search API in
  `CLAUDE.md`, Sources) or the Leipzig editors'? Check a few in 1573 (search a gloss's words) and say; does any meet the bar?
- Parallels: `sources/parallel/<vulgate|lxx|web>/Wis.tsv`, under 1738's ids by `pipeline.parallel.aligned(key, 'Wis')`.

## Required (as Tobit's and Judith's decision 92)

1. **One note at the head of the book** (anchor 1:1) explaining Castellio's *L.* … *G.* marks, which the edited text drops: what they
   bracket (passages from the Latin, the Vulgate, inside his text from the Greek), where (11 passages: 1:15, 2:8, 5:14, 5:17, 5:24–6:1,
   8:13, 11:4, 11:6, 17:1 twice, 17:6), that the printed text keeps them; and anything his preface or annotations on Wisdom in
   1554/1573 say about his source. Short, in the settled notes' Latin, worded as Tobit's and Judith's head notes.

## Candidates to weigh against the bar

- **1:15** *Iniustitia autem mortis est conciliatio*, marked *L.* but in neither the Clementine nor Brenton: is it in another Latin
  witness (the Vulgate's longer text, Sixtine, a Latin manuscript tradition: *Iniustitia autem mortis est acquisitio* is a known addition)?
  Cite only what you see.
- **17:6** *non*: Castellio with the Vulgate against the Greek, a reversal of sense (maps.md).
- The chapter seam 7/8 (Castellio ends chapter 7 with the others' 8:1): a note only if a reader would be misled; the head note may say
  it in a clause.
- Vulgate 6:23 (*diligite lumen sapientiæ*), absent from Castellio and the Greek.
- maps.md's small differences (1:14, 12:4, 17:14, 19:15): almost certainly below the bar; say so in a line each.
- The famous places, for theological weight only (decision 88; Esther's, Tobit's and Judith's accepted notes as the measure): 2:12–20
  (the just man, read of Christ), 2:24 (the devil's envy), 3:1, 7:25–26 (wisdom the radiance of the eternal light, Heb 1:3), 11:20
  (*mensura, numero, pondere*), 18:14–15. A note only where Castellio's Latin departs from the Vulgate's familiar words in a way a reader
  would want to know.

## Output

`notes.md` here, with **Apply** lines checked against the preview (`python -m pipeline review check wis1-19-phase2/notes.md --to
text/draft/WIS.preview.usfm`; the old text short and inside one line). Facts about the 1554 and 1573 Wisdom (its marks, notes,
preface, place) go into `docs/editions.md`, in a new section "Wisdom in 1554 and 1573" after the Judith sections (evidence cited, the
unverified marked). Edit nothing else. Final message: notes proposed (verse, kind), those left out near the bar, questions for Nathan,
in a few lines.
