# Jeremiah: brief for the notes reader (phase 2)

*2026-12-05.* One reader, chapters 1–52 (the KJV's numbering, which the draft and preview use), in parts. Repo
(Linux): `/home/njanders/Documents/code/biblia-castellionis`. It writes `notes.md` here, in the form of Isaiah's
(`../isa1-66-phase2/notes.md`: read it first, whole, for the form: its header, *Sources read*, its sections, each item's
evidence, **Why it passes the bar**, the proposed note's Latin, its **Apply** line, the items recommended left out, and
its section for `docs/editions.md`). See how Isaiah's seven notes were decided in `../isa1-66-edition.md`.

- `notes.md`: the light notes proposed. Leave every **Decision:** line blank.
- 1738's footnotes and Castellio's 1554 annotations on Jeremiah, in sections of their own in the same file.
- **Write as you go**, a section at a time, so nothing is lost if you are stopped; keep a line at the top saying how
  far you got.

**Process and bar:** `../ot-notes-process.md` (decisions 1A–4A) and decision 88's bar as Isaiah's, Proverbs', Job's,
Ecclesiastes' and the Song's readers applied it (Nathan, 2026-11-19: no note for a departure without plot or
theological significance, a name, place or number included; `../num-notes.md` §F: a construal the context sets right is
left out; 2026-11-21: a note where the book would contradict itself and the Hebrew does not; decision 88: confusion over
who is who). Accepted so far: Isaiah 7, Proverbs 17, Job 11, Ecclesiastes 2, the Song 2. Jeremiah is long and is quoted
in the New Testament (31:31–34 in Hebrews 8 and 10; 31:15 in Matthew 2:18; 7:11 in Matthew 21:13): weigh those verses
especially, but the bar is the same; expect a handful to a dozen notes, not dozens.

**Inputs:**
- `../jer-notes-candidates.md` (`python -m pipeline notes Jer`): 17 verses with BSB notes naming a version, 21 numerals
  differing from the Hebrew, 2 verses far shorter than the Hebrew; its one *G.* hit (34:1) is a stray OCR line from
  Acts, not Jeremiah's (Jeremiah has no *G.*/*L.*/*H.* marks).
- **1738's footnotes**: 156 lettered notes, the `%` rows of `data/witnesses/read-1738/Jer1-52.tsv` (leaf, column, line;
  the word each hangs on is in the readers' notes `../jer1-52-readers/reader-NN.md`). Mostly glosses (*scilicet …*,
  *hebraice …*) and cross-references. Decide which are Castellio's (compare 1554's margins and 1573's) and whether any
  meets the bar as a note; the edition does not print 1738's footnotes as such (decision 67).
- The verse readers' reports `r1.md`–`r11.md` here (their "for the notes reader" lists), as they appear: take them up
  in a last part.
- The preview `text/draft/JER.preview.usfm` (work from the current preview and recheck your Apply lines at the end: it
  is rebuilt after the verse readers and the proofreaders), the printed text `text/orig/JER.usfm`,
  `../jer1-52-transcription.md` (§ For phase 2: the wording against 1750 and the Hebrew, e.g. 52:15, 52:31
  *vicesimoquarto*, 39:1-2), `../jer1-52-draft-fixes.md` (the words settled there; a note only if it meets the bar).
- Parallel texts in `sources/parallel/` (WLC, BSB with its footnotes in `bsb/files/`, KJV, Vulgate, LXX: Brenton is in
  the Septuagint's order; use `parallel.aligned('lxx','Jer')` for the Greek at a KJV id), and the NRSVue's footnotes on
  Bible Gateway (read them, don't store them).
- 1554 (MDZ bsb10196330): find Jeremiah's text and any annotations (*IN IEREMIAM*, near the other books' annotations at
  the end of the volume; Isaiah's were on canvases 842–846: see `docs/editions.md`) with the search API
  (`https://api.digitale-sammlungen.de/iiif/services/search/v1/bsb10196330?q=WORD`), then the hOCR
  (`https://api.digitale-sammlungen.de/ocr/bsb10196330/<canvas>`) and crops of the page images
  (`https://api.digitale-sammlungen.de/iiif/image/v2/bsb10196330_<00NNN>/<x,y,w,h>/1000,/0/default.jpg`), cached in
  `sources/mdz-1554/`. 1573 (bsb10141277): Jeremiah on canvases 519–553, hOCR cached in `sources/mdz-1573/`
  (`python -c "from pipeline import mdz; print(mdz.page_text(mdz.page_words(N)))"`); 1573 prints Castellio's annotations
  under the chapters (Isaiah's 7:14 note came from there).
- Known candidates to weigh: 31:31–34 (the new covenant, against Hebrews 8:8–12 in `text/HEB.usfm`); 31:15 (against
  Matthew 2:18 in `text/MAT.usfm`); 31:22 (*femina circumdabit virum*); 23:5–6 (the righteous Branch, *Jova justitia
  nostra*); 7:11; 17:9; 52:31 (the 24th day, with the Septuagint against the Hebrew's 25th); 52:15; 39:1-2 (the breach
  before the siege); 1738's 874 *k) amygdalus hebraice a maturando nomen habet* (1:11–12's wordplay, almond/watch); 25:26
  and 51:41 (Sheshach); the chapters the Septuagint orders otherwise (a note? probably not: the edition follows the
  Hebrew order as Castellio does).

**Rules:** cite only evidence you saw (a page, a file, a tool's output; say when a tool returns nothing). Never copy
Gaffiot's text; macrons in proposed Latin checked with `python -m pipeline latin macron-check`. Apply lines against the
preview (`python -m pipeline review check data/review/jer1-52-phase2/notes.md --to text/draft/JER.preview.usfm`).
Don't edit any file but your own, except that facts about the 1554 and 1573 editions go into `docs/editions.md` (in a
Jeremiah section after Isaiah's, evidence cited, the unverified marked). Be economical with page images: find the
pages by the search API first. Use the scratchpad
`/tmp/claude-1000/-home-njanders-Documents-code-biblia-castellionis/c087a7e3-8fba-42ea-91cb-9335ed08a69b/scratchpad/notes/`.
Report at the end in a few lines: notes proposed (verse, kind), left out near the bar, and anything the edition summary
must ask Nathan.
