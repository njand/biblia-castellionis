# Isaiah: brief for the notes reader (phase 2)

*2026-12-04.* One reader, chapters 1–66 (the KJV's numbering, which the draft and preview use). Repo (Windows; Git Bash
or PowerShell): `C:\Users\nathanjamesanderson\Documents\biblia-castellionis`. It writes here, as the Song's and
Ecclesiastes' notes readers did (`../song1-8-phase2/notes.md` and `../eccl1-12-phase2/notes.md`: read one first, whole,
for the form: its header, *Sources read*, its sections, each item's evidence, **Why it passes the bar**, the proposed
note's Latin, its **Apply** line, the items recommended left out, and its section for `docs/editions.md`):

- `notes.md`: the light notes proposed. Leave every **Decision:** line blank.
- 1738's footnotes and Castellio's 1554 annotations on Isaiah, in sections of their own in the same file.
- **Write as you go**, a section at a time (the BSB candidates, then the footnotes in blocks of chapters, then 1554), so
  nothing is lost if you are stopped; the next session resumes from your last section. Keep a line at the top saying
  how far you got.

**Process and bar:** `../ot-notes-process.md` (decisions 1A–4A) and decision 88's bar as the Proverbs, Job,
Ecclesiastes and Song readers applied it (Nathan, 2026-11-19: no note for a departure without plot or theological
significance, a name, place or number included; `../num-notes.md` §F: a construal the context sets right is left out;
2026-11-21: a note where the book would contradict itself and the Hebrew does not; decision 88: confusion over who is
who). See what Nathan accepted for Proverbs (`../prov1-31-edition.md`: 17 notes), Job (`../job1-42-edition.md`: 11),
Ecclesiastes (`../eccl1-12-edition.md`: 2) and the Song (`../song1-8-edition.md`: 2). Isaiah is long and much quoted
in the New Testament: weigh especially the verses a reader would compare with the NT or a modern version (7:14, 9:6,
40:3, 53, 61:1–2 and the like), but the bar is the same; expect a few dozen notes at most, not hundreds.

**Inputs:**
- `../isa-notes-candidates.md` (`python -m pipeline notes Isa`): 56 verses with BSB notes naming a version (24 against
  the MT, 7 with it, 25 other), 13 numerals differing from the Hebrew, no G.…H. marks.
- **1738's footnotes**: 183 lettered notes, the `%` rows of `data/witnesses/read-1738/Isa1-66.tsv` (leaf, column,
  line; the mark's place in the text is in `../isa1-66-transcription.md`'s footnote section). Many are glosses
  (*scilicet …*, *hoc est …*), some give the first edition's reading (*…, 1. ed.*) and some cross-references. Decide
  which are Castellio's (compare 1554's margins and 1573) and whether any meets the bar as a note; the edition does not
  print 1738's footnotes as such (decision 67). Three are unread: 828 *l)* (the foot line cut by the scan), 858 *d)*,
  and 867 *g) Hoc non intelligo* (58:9; read it whole). Try them in 1573 or 1554, or another copy of 1738 on
  archive.org (`data/witnesses/archive.tsv`), and say what you found.
- The verse readers' reports `r1.md`–`r11.md` here: their "for the notes reader" lists.
- The preview `text/draft/ISA.preview.usfm` (work from the current preview and recheck your Apply lines at the end:
  it is rebuilt after the proofreader), the printed text `text/orig/ISA.usfm`, `../isa1-66-transcription.md`.
- Parallel texts in `sources/parallel/` (WLC, BSB with its footnotes in `bsb/files/`, KJV, Vulgate, LXX), and the
  NRSVue's footnotes on Bible Gateway (read them, don't store them).
- 1554 (MDZ bsb10196330): Isaiah's text is about canvases 416–447 (`docs/editions.md`, from search hits, unverified);
  find any annotations (*IN ESAIAM*, near the other books' annotations at the end of the volume: see `docs/editions.md`
  § "Ecclesiastes in 1738, 1554 and 1573") with the search API
  (`https://api.digitale-sammlungen.de/iiif/services/search/v1/bsb10196330?q=WORD`), then the hOCR
  (`https://api.digitale-sammlungen.de/ocr/bsb10196330/<canvas>`) and crops of the page images
  (`https://api.digitale-sammlungen.de/iiif/image/v2/bsb10196330_<00NNN>/<x,y,w,h>/1000,/0/default.jpg`), cached in
  `sources/mdz-1554/`. Git Bash `curl` fails TLS to MDZ here: use PowerShell `Invoke-WebRequest`. 1573 (bsb10141277):
  Isaiah on canvases 485–518, hOCR cached in `sources/mdz-1573/` (`python -c "from pipeline import mdz;
  print(mdz.page_text(mdz.page_words(N)))"`).
- Known candidates to weigh: 7:14 (*virgo*? read the Latin) and 1738's 8:8 footnote *a) Hebraice, Emmanuel*; 9:6
  (the child's names); 14:12 (*lūcifer*, lower case by r3); 3:12 and 19:4, 47:9 and 49:23 (1738 against 1573:
  `isa1-66-draft-fixes.md` §5; the edition's reading is settled there, a note only if it meets the bar); 44:28
  *quippe*/*quique*; 52:15 (*sparget*/"startle"); 53:8–9; 1738's 828 *m) Ia idem qui Ioua dicitur decurtato verbo*
  (12:2 or 26:4, Castellio's *Ja*).

**Rules:** cite only evidence you saw (a page, a file, a tool's output; say when a tool returns nothing). Never copy
Gaffiot's text; macrons in proposed Latin checked with `python -m pipeline latin macron-check`. Apply lines against the
preview (`python -m pipeline review check data/review/isa1-66-phase2/notes.md --to text/draft/ISA.preview.usfm`).
Don't edit any file but your own, except that facts about the 1554 and 1573 editions go into `docs/editions.md` (in its
Isaiah section, evidence cited, the unverified marked). Be economical with page images: find the pages by the search
API first. Use the scratchpad
`C:/Users/NATHAN~1/AppData/Local/Temp/claude/c92004cc0b41e5d1/24ad82fc-d619-453c-ad84-f7e00210f2bd/scratchpad/notes/`.
Report at the end in a few lines: notes proposed (verse, kind), left out near the bar, the three unread footnotes, and
anything the edition summary must ask Nathan.
