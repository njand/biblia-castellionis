# Ecclesiastes: brief for the notes reader (phase 2)

*2026-12-03.* One reader, chapters 1–12 (the KJV's numbering, which the draft and preview use). It writes here, as
Proverbs' notes readers did (`../prov1-31-phase2/notes-a.md`: read it first, whole, for the form: its header, *Sources
read*, its sections, each item's evidence, **Why it passes the bar**, the proposed note's Latin, its **Apply** line, the
items recommended left out, and its §H for `docs/editions.md`):

- `notes.md`: the light notes proposed. Leave every **Decision:** line blank.
- Castellio's 1554 annotations on Ecclesiastes (if 1554 has any) and the 1554 text's margins, read on the page images,
  go in the same file, in a section of their own (as Job's and Ruth's: `../ruth-notes-1554.md`).

**Process and bar:** `../ot-notes-process.md` (decisions 1A–4A) and decision 88's bar as Proverbs' and Job's readers
applied it (Nathan, 2026-11-19: no note for a departure without plot or theological significance, a name, place or
number included; `../num-notes.md` §F: a construal the context sets right is left out; 2026-11-21: a note where the
book would contradict itself and the Hebrew does not; decision 88: confusion over who is who). See what Nathan accepted
for Proverbs (`../prov1-31-edition.md` point 2 and its Decision: 17 notes, among them 14:34 *benignitās est piāculum*,
kind B, where Castellio reads against every other version) and Job (`../job1-42-edition.md`: eleven notes).
Ecclesiastes has no *G.*/*L.*/*H.* marks, so no additions to note.

**Inputs:**
- `../eccl-notes-candidates.md` (`python -m pipeline notes Eccl`): the BSB's notes naming a version (2:25, 8:10, 9:2),
  the numerals against the Hebrew (5).
- The preview `text/draft/ECC.preview.usfm` (rebuilt after the verse readers' merge: wait for Claude's word, or work
  from the current preview and recheck your Apply lines at the end), the draft fixes `../eccl1-12-draft-fixes.md`, the
  printed text `text/orig/ECC.usfm`, the read lines `data/witnesses/read-1738/Eccl1-12.tsv` (1738's 65 footnotes are its
  `%` rows), and `../eccl1-12-transcription.md` (§ For phase 2: footnotes, the three asterisks at 3:1, 3:11, 8:10,
  misprints, wording against 1750).
- Parallel texts in `sources/parallel/` (WLC, BSB with its footnotes in `bsb/files/`, KJV, Vulgate, LXX), and the
  NRSVue's footnotes on Bible Gateway (read them, don't store them).
- The verse readers' reports `r1.md`, `r2.md` here when they are done (their "for the notes reader" lists), `STATUS.md`.
- 1554 (MDZ bsb10196330): find Ecclesiastes' text and any annotations *IN ECCLESIASTEN* (near Proverbs' canvases
  366–379 for the text, and 836–846 for the annotations; `docs/editions.md` § "Proverbs in 1738, 1554 and 1573" says
  what was found there) with the MDZ search API (`https://api.digitale-sammlungen.de/iiif/services/search/v1/bsb10196330?q=WORD`),
  then the hOCR (`https://api.digitale-sammlungen.de/ocr/bsb10196330/<canvas>`) and crops of the page images
  (`https://api.digitale-sammlungen.de/iiif/image/v2/bsb10196330_<00NNN>/<x,y,w,h>/1000,/0/default.jpg`; add `-L` to
  curl: the server redirects to a corrected box), cached in `sources/mdz-1554/`. 1573 (bsb10141277): Ecclesiastes on
  canvases 440–445, their hOCR cached in `sources/mdz-1573/` (1573 prints its own lettered margin glosses beside the
  text: 5:12's *g nam labor cibum conficit quamuis copiosum*, canvas 442).
- Known candidates: 12:6, where 1738's note *p) Hæc quatuor ego non intelligo.* has Castellio say he does not understand
  the four figures (is the note his? 1554 or 1573?); 1738's 65 footnotes against 1554's and 1573's margins (are they
  Castellio's?); the asterisks at 3:1, 3:11 and 8:10; 2:25 (*quis enim plus quam ego*, the Hebrew's "apart from me"
  against the BSB's "apart from Him"); 8:10 *commendari* ("praised", the Hebrew's "forgotten"); 9:2's *boni et improbi*
  (the Hebrew lacks "and the bad"); 5:12 *parum*/*paruum* (draft fixes §5); 3:11 *ita vitam indiderit* (the Hebrew's
  עֹלָם, "eternity"/"the world"); 12:5's figures; 3:21 (whether the spirit of man goes upward).

**Rules:** cite only evidence you saw (a page, a file, a tool's output; say when a tool returns nothing). Never copy
Gaffiot's text; macrons in proposed Latin checked with `python -m pipeline latin macron-check`. Apply lines against the
preview (`python -m pipeline review check data/review/eccl1-12-phase2/notes.md --to text/draft/ECC.preview.usfm`).
Don't edit any file but your own, except that facts about the 1554 and 1573 editions go into `docs/editions.md` (add to
the section "Ecclesiastes in 1738 (phase 1, 2026-12-03)", renaming it "Ecclesiastes in 1738, 1554 and 1573", evidence
cited, the unverified marked). Be economical with page images: find the pages by the search API first. Use your own
scratch folder under `/tmp/claude-1000/`. Report at the end in a few lines: notes proposed (verse, kind), left out near
the bar, and anything the edition summary must ask Nathan.
