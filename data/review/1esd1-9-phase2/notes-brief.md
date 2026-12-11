# 3 Esdras: brief for the notes reader (phase 2)

*2026-12-11.* One reader, 3 Esdras 1–9 (OSIS `1Esd`, Castellio's *Esdrae Liber III*, the Greek 1 Esdras) in 1738's
numbering (451 verses; decision 90, not versified). Repo (Windows):
`C:\Users\nathanjamesanderson\Documents\biblia-castellionis`. **Read `../tob1-14-phase2/notes-brief.md` and its
result `../tob1-14-phase2/notes.md` first, and what they point to (`../zech1-14-phase2/notes-brief.md`,
`../esth1-10-phase2/notes.md`): everything there applies** (the form of `notes.md`, the bar, Apply lines,
`docs/editions.md`). Write `notes.md` here, a section at a time, a progress line at the top. Leave every
**Decision:** line blank. **Be economical**: 3 Esdras has no Hebrew original as a whole and no BSB notes; the work is
the items below, not a sweep of every verse.

## Inputs

- `../1esd-notes-candidates.md` (`pipeline notes 1Esd`: one *G. L.* mark, at 1:1); `maps.md` here (the numbering
  against the Greek (Brenton) and the WEB, and "Seen in passing … for the notes search"); `STATUS.md` here (the calls
  so far); `r1.md`–`r4.md` here (the verse readers' leads); `../1esd1-9-transcription.md`;
  `../1esd1-9-draft-fixes.md`; `text/draft/1ES.preview.usfm` (the edited text); `text/orig/1ES.usfm` (the printed
  text). 1738's two footnotes are the `%` rows of `data/witnesses/read-1738/1Esd1-9.tsv` (at 8:5, from Ezra 7:9; at
  9:50 *Attharates*, from Nehemiah 8:9): an editor's or Castellio's? (1573 at MDZ: search API in `CLAUDE.md`,
  Sources). Does either meet the bar?
- Parallels: `sources/parallel/<lxx|web>/1Esd.tsv`, under 1738's ids by `pipeline.parallel.aligned(key, '1Esd')`
  (the Vulgate has no 3 Esdras in our source). The canonical parallels (2 Chronicles 35–36, Ezra 1–10, Nehemiah
  7:73–8:12) are settled in `text/2CH.usfm`, `text/EZR.usfm`, `text/NEH.usfm`, with their notes: the same names and
  numbers there are the measure for consistency (decision 88: one form per person).

## Required

1. **The *G. L.* mark** (1:1 in 1738 and 1750): what it says about the whole book (that Castellio translated it from
   the Greek; *Græca lēctiō*?). Tobit's head note (decision 92) is the model; decide whether 3 Esdras needs one, and
   word it as Tobit's if so.

## Candidates to weigh against the bar

- **The readers' leads**: 1:38 Joachaz taken into Egypt; 5:17, 5:23, 5:25, 5:27 numbers against the Greek (and
  against Ezra 2 / Nehemiah 7 as settled); names fused with prepositions in the lists (*Ecbethlomone* …); 7:11
  *Levitis*; 9:14, 9:32, 9:35, 9:44; 9:50 *Attharates* (the footnote).
- **The book's own story** (3:1–5:6, the three guards' contest, which no canonical book has): a note? Decision 88
  and Esther's notes are the measure; probably none, since the book itself is the text.
- **Sasbasar's three forms** (*Abassaro* 2:12, *Sannabassaro* 2:15, *Sanabassar-* 6:18, 6:20): is it one man
  (Sheshbazzar), and what form do Ezra's settled verses use? Recommend a form or a note; the summary will ask Nathan.
- **The Arabic numerals** in the lists (5:9–45, 8:30–49): how Ezra and Nehemiah settled them. Report, don't change.

## Output

`notes.md` here, with **Apply** lines checked against the preview (`python -m pipeline review check
1esd1-9-phase2/notes.md --to text/draft/1ES.preview.usfm`; the old text short and inside one line). Facts about the
1554 and 1573 3 Esdras (its marks, notes, place) go into `docs/editions.md`'s section "3 Esdras in 1738" (add to
it, evidence cited, the unverified marked). Edit nothing else. Final message: notes proposed (verse, kind), those
left out near the bar, and the questions for Nathan, in a few lines.
