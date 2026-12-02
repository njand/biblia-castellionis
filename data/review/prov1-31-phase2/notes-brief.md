# Proverbs: brief for the notes readers (phase 2)

*2026-12-02.* Two readers, one after another or at once: **A** takes chapters 1–15, **B** 16–31 (the KJV's numbering,
which the draft and preview use). Each writes two files here, as Job's notes readers did (`../job1-42-phase2/notes-a.md`,
`notes-b.md`: read one first, whole, for the form: its header, *Sources read*, its sections, each item's evidence,
**Why it passes the bar**, the proposed note's Latin, its **Apply** line, the items recommended left out, and its §H for
`docs/editions.md`):

- `notes-a.md` / `notes-b.md`: the light notes proposed. Leave every **Decision:** line blank.
- Castellio's 1554 annotations on your chapters and the 1554 text's margins, read on the page images, go in the same
  file, in a section of their own (as Job's and Ruth's: `../ruth-notes-1554.md`).

**Process and bar:** `../ot-notes-process.md` (decisions 1A–4A) and decision 88's bar as Job's readers applied it (Nathan,
2026-11-19: no note for a departure without plot or theological significance, a name, place or number included;
`../num-notes.md` §F: a construal the context sets right is left out; 2026-11-21: a note where the book would contradict
itself and the Hebrew does not; decision 88: confusion over who is who). See what Nathan accepted for Job
(`../job1-42-edition.md` point 2 and its Decision: eleven notes) and Esther (`../esth1-10-edition.md`, `../esth1-10-phase2/
notes.md`: ten notes, among them one for each Greek addition).

**Castellio's Greek additions.** Proverbs has sixteen (the table in `../prov1-31-transcription.md`; his *G.*, *L.*, *H.*
marks are dropped from the draft, `../prov1-31-draft-fixes.md` §2, so the reader of the edition cannot tell them from the
Hebrew's text). Propose a note for each, in the form Nathan accepted for Esther (`Castelliō ex Græcō addit (…); Hebraicē
nōn est.`, *ex Vulgātā* where his *L.* marks a Vulgate reading too), citing the Septuagint verse from Brenton
(`sources/parallel/lxx/Prov.tsv`) and, where it has it, the Clementine Vulgate (`sources/parallel/vulgate/Prov.tsv`).
24:16's *in diē* (*G. L.*, a phrase) and 3:28, 4:10, 9:6 (a clause inside a verse) are the small ones: say whether they
pass the bar or fold into one note. Reader A has 3:28–9:18 (eight), reader B 17:16–27:21 (eight).

**Inputs:**
- `../prov-notes-candidates.md` (`python -m pipeline notes Prov`): the BSB's notes naming a version (14 verses), the
  numerals against the Hebrew (9), Castellio's marks (16).
- The preview `text/draft/PRO.preview.usfm` (rebuilt after the verse readers' merge), the draft fixes, the printed text
  `text/orig/PRO.usfm` (`../prov-orig-fixes.md`: two readings to be corrected), the read lines
  `data/witnesses/read-1738/Prov1-31.tsv` (1738's 206 footnotes are its `%` rows), and `../prov1-31-transcription.md`
  (§ For phase 2: footnotes, the asterisk at 24:16, misprints, wording against 1750).
- Parallel texts in `sources/parallel/` (WLC, BSB with its footnotes in `bsb/files/`, KJV, Vulgate, LXX), and the
  NRSVue's footnotes on Bible Gateway (read them, don't store them).
- The verse readers' reports `r1.md`–`r8.md` here (their "for the notes reader" lists), `STATUS.md`.
- 1554 (MDZ bsb10196330): find Proverbs' text and the annotations *IN PROVERBIA* (after *IN IOBVM* or the Psalms, near
  canvas 835) with the MDZ search API (`https://api.digitale-sammlungen.de/iiif/services/search/v1/bsb10196330?q=WORD`),
  then the hOCR (`https://api.digitale-sammlungen.de/ocr/bsb10196330/<canvas>`) and crops of the page images
  (`https://api.digitale-sammlungen.de/iiif/image/v2/bsb10196330_<00NNN>/<x,y,w,h>/1000,/0/default.jpg`), cached in
  `sources/mdz-1554/` with `curl`. 1573 (bsb10141277): Proverbs on canvases 425–439, their hOCR cached in
  `sources/mdz-1573/`. `docs/editions.md` § Job says what was found for Job.
- Known candidates: 1:18 *vītam īnsidentēs* and 1:23 *quæ vōs adflābō* (1573 and 1750 the same: Castellio's own: do they
  pass?); 13:22 *relinquit* (1573 *relinquet*); the asterisk at 24:16 before *Nam licet septies*; 1738's 206 footnotes
  against 1554's margins and annotations (are they Castellio's?).

**Rules:** cite only evidence you saw (a page, a file, a tool's output; say when a tool returns nothing). Never copy
Gaffiot's text; macrons in proposed Latin checked with `python -m pipeline latin macron-check`. Apply lines against the
preview (`python -m pipeline review check data/review/prov1-31-phase2/notes-X.md --to text/draft/PRO.preview.usfm`).
Don't edit any file but your own, except that facts about the 1554 and 1573 editions go into `docs/editions.md` (a
section "Proverbs in 1738, 1554 and 1573", evidence cited, the unverified marked; reader B adds to reader A's section,
or writes it if A has not). Be economical with page images: find the pages by the search API first. Use your own
scratch folder under `/tmp/claude-1000/`. Report at the end in a few lines: notes proposed (verse, kind), left out near
the bar, and anything the edition summary must ask Nathan.
