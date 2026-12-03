# Song of Songs: brief for the notes reader (phase 2)

*2026-12-03.* One reader, chapters 1–8 (the KJV's numbering, which the draft and preview use). Repo (Windows; Git Bash
or PowerShell): `C:\Users\nathanjamesanderson\Documents\biblia-castellionis`. It writes here, as Ecclesiastes' notes
reader did (`../eccl1-12-phase2/notes.md`: read it first, whole, for the form: its header, *Sources read*, its
sections, each item's evidence, **Why it passes the bar**, the proposed note's Latin, its **Apply** line, the items
recommended left out, and its section for `docs/editions.md`):

- `notes.md`: the light notes proposed. Leave every **Decision:** line blank.
- Castellio's 1554 annotations on the Song (if 1554 has any) and the 1554 text's margins, read on the page images, go
  in the same file, in a section of their own.

**Process and bar:** `../ot-notes-process.md` (decisions 1A–4A) and decision 88's bar as the Proverbs, Job and
Ecclesiastes readers applied it (Nathan, 2026-11-19: no note for a departure without plot or theological
significance, a name, place or number included; `../num-notes.md` §F: a construal the context sets right is left out;
2026-11-21: a note where the book would contradict itself and the Hebrew does not; decision 88: confusion over who is
who). See what Nathan accepted for Proverbs (`../prov1-31-edition.md`: 17 notes), Job (`../job1-42-edition.md`: 11)
and Ecclesiastes (`../eccl1-12-edition.md`: 2:25, and 10:17 added against the recommendation, the Hebrew's "son of
nobles" for *rēx cānōs habet*: a reader comparing a modern version would be puzzled). The Song has no *G.*/*L.*/*H.*
marks.

**Inputs:**
- `../song-notes-candidates.md` (`python -m pipeline notes Song`): the BSB's note at 7:9 (the LXX, Syriac and Vulgate's
  "lips and teeth" against the Hebrew's "lips of sleepers", which Castellio's *dormitantibus labellis* follows), 5:10's
  "ten thousand" (*vexillarius legionarius*).
- The preview `text/draft/SNG.preview.usfm` (rebuilt after the verse readers' merge: work from the current preview and
  recheck your Apply lines at the end), the printed text `text/orig/SNG.usfm`, the read lines
  `data/witnesses/read-1738/Song1-8.tsv` (1738's eight footnotes on the Song are its `%` rows: *q, r* 1:7, 1:14; *a*
  5:12; *t, u* in chapters 6–7 (leaf 754); *x, y, z* 8:1, 8:7, 8:11 (the marks after *VTinam*, before *despectui*, before
  *mille*: `song1-8-transcription.md`); Ecclesiastes' *p* also on leaf 751), and
  `../song1-8-transcription.md`.
- Parallel texts in `sources/parallel/` (WLC, BSB with its footnotes in `bsb/files/`, KJV, Vulgate, LXX), and the
  NRSVue's footnotes on Bible Gateway (read them, don't store them).
- The verse readers' reports `r1.md`, `r2.md` here when they are done (their "for the notes reader" lists).
- 1554 (MDZ bsb10196330): find the Song's text and any annotations (*IN CANTICUM*, near Ecclesiastes': see
  `docs/editions.md` § "Ecclesiastes in 1738, 1554 and 1573" for its canvases, the text near 380 and the annotations
  near 842) with the MDZ search API (`https://api.digitale-sammlungen.de/iiif/services/search/v1/bsb10196330?q=WORD`),
  then the hOCR (`https://api.digitale-sammlungen.de/ocr/bsb10196330/<canvas>`) and crops of the page images
  (`https://api.digitale-sammlungen.de/iiif/image/v2/bsb10196330_<00NNN>/<x,y,w,h>/1000,/0/default.jpg`), cached in
  `sources/mdz-1554/`. Git Bash `curl` fails TLS to MDZ here: use PowerShell `Invoke-WebRequest`. 1573 (bsb10141277):
  the Song follows Ecclesiastes' canvases 440–445; hOCR cached in `sources/mdz-1573/`.
- Known candidates to weigh: 7:9 (above); 5:10; 6:12 *Inscientem me reddidit animus meus Aminadabi quadrigarum
  similem* (the Hebrew's "chariots of my noble people"/Amminadib, disputed); 6:13 *Sulamitha*; 1:7 *ne pro velata*
  (1738's footnote q: *meretrice*); 2:7, 3:5 and 8:4's adjuration (the moderns' "do not arouse love until it
  pleases"); 8:6 *iovano igni* (the Hebrew's שַׁלְהֶבֶתְיָה, "flame of the LORD"/"a most vehement flame": Castellio's
  *Iova* name in an adjective); 1738's chapter summaries (*Christus lilium, ecclesia rosa …*: are they Castellio's?
  1554?), which the edition does not print (decision 67).

**Rules:** cite only evidence you saw (a page, a file, a tool's output; say when a tool returns nothing). Never copy
Gaffiot's text; macrons in proposed Latin checked with `python -m pipeline latin macron-check`. Apply lines against the
preview (`python -m pipeline review check data/review/song1-8-phase2/notes.md --to text/draft/SNG.preview.usfm`).
Don't edit any file but your own, except that facts about the 1554 and 1573 editions go into `docs/editions.md` (a
section "The Song of Songs in 1738, 1554 and 1573", evidence cited, the unverified marked). Be economical with page
images: find the pages by the search API first. Use the session scratchpad
(`C:/Users/NATHAN~1/AppData/Local/Temp/claude/1d97e08c3197217e/8719f7ee-8aa6-4f66-b8ce-84b9ca43cf13/scratchpad/`).
Report at the end in a few lines: notes proposed (verse, kind), left out near the bar, and anything the edition
summary must ask Nathan.
