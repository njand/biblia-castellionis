# Ezekiel: brief for the notes reader (phase 2)

*2026-12-08.* One reader, chapters 1–48 (the KJV's numbering, which the versified draft and the rebuilt preview use), in parts. Repo
(Windows): `C:\Users\nathanjamesanderson\Documents\biblia-castellionis`. It writes `notes.md` here, in the form of Jeremiah's
(`../jer1-52-phase2/notes.md` and `../jer1-52-edition.md`: read them first, whole, for the form: its header, *Sources read*, its sections,
each item's evidence, **Why it passes the bar**, the proposed note's Latin, its **Apply** line, the items recommended left out, and its section
for `docs/editions.md`). Isaiah's (`../isa1-66-phase2/notes.md`) is the second model.

- `notes.md`: the light notes proposed. Leave every **Decision:** line blank.
- 1738's footnotes and Castellio's 1554 annotations on Ezekiel, in sections of their own in the same file.
- **Write as you go**, a section at a time; keep a line at the top saying how far you got.

**Process and bar:** `../ot-notes-process.md` (decisions 1A–4A) and decision 88's bar as Isaiah's, Proverbs', Job's,
Ecclesiastes' and the Song's readers applied it (Nathan, 2026-11-19: no note for a departure without plot or
theological significance, a name, place or number included; `../num-notes.md` §F: a construal the context sets right is
left out; 2026-11-21: a note where the book would contradict itself and the Hebrew does not; decision 88: confusion over
who is who). Accepted so far: Isaiah 7, Proverbs 17, Job 11, Ecclesiastes 2, the Song 2. Ezekiel is long, its numerals (the 390 and 40 days of 4:5–6, the temple measures)
and the Septuagint differ from the Hebrew often: weigh them, but the bar is the same; expect a handful to a dozen notes, not dozens.

**Inputs:**
- `../ezek-notes-candidates.md` (`python -m pipeline notes Ezek`, run before the versification: **its verse ids are 1738's numbering for the
  chapters that differ (1, 4, 6, 11, 19–21, 28, 35, 47 …); rerun `python -m pipeline notes Ezek` to refresh it (it is yours to overwrite? no: write the
  rerun to your scratchpad) or match by the Latin**): 36 verses with BSB notes naming a version, 71 numerals differing from the Hebrew, Castellio's
  marks. His G.…H. marks stand at 40:43, 40:44 and 43:7 (found by reader r8); the candidates file also lists 38:6, which the readers did not find in the read
  lines: check leaf 985 col. 1 on the page (`sources/archive/crops/`) and say what you see.
- **1738's footnotes**: the `%` rows of `data/witnesses/read-1738/Ezek1-48.tsv` (leaf, column, line; the word each hangs on is in the readers' notes
  `../ezek1-48-readers/reader-NN.md` and the verse readers' "for the notes reader" lists). Mostly glosses and cross-references. Decide which are
  Castellio's (compare 1554's margins and 1573's) and whether any meets the bar; the edition does not print 1738's footnotes as such (decision 67).
- The verse readers' reports `r1.md`–`r9.md` here (their "for the notes reader" lists and doubts): take them up in a last part.
- The preview `text/draft/EZK.preview.usfm` (KJV numbering; recheck your Apply lines at the end, it is rebuilt after the proofreaders), the printed text
  `text/orig/EZK.usfm`, `../ezek1-48-transcription.md`.
- Parallel texts in `sources/parallel/` (WLC, BSB with its footnotes in `bsb/files/`, KJV, Vulgate, LXX: Brenton is in the Septuagint's order; use
  `parallel.aligned('lxx','Ezek')`), and the NRSVue's footnotes on Bible Gateway (read them, don't store them).
- 1554 (MDZ bsb10196330) annotations on Ezekiel (find them with the search API, see `docs/editions.md`); 1573 (bsb10141277) prints Castellio's annotations
  under the chapters: find Ezekiel's canvases with the search API, hOCR cached in `sources/mdz-1573/`.
- Known candidates to weigh: 1:1 (the thirtieth year); 1:10 / 10:14 (the cherub's face); 4:5–6 (390 and 40 days; the Septuagint's 190); 8:14 (Tammuz);
  11:19; 20:25 (statutes not good); 21:21 (teraphim); 28:2, 28:12–19 (the king of Tyre); 29:17; 37:1–14; 38:2–3 (*Rosh, Meshech, Tubal*, Castellio's
  *Gog*); 40–48's measures; 47:1–12; 45:1 *sortiemini* (printed ſ for f, corrected on settling); verses the Septuagint lacks (1:14, 10:14, 11:11–12, 27:31,
  32:19, 33:26, 40:30).

**Rules:** cite only evidence you saw (a page, a file, a tool's output; say when a tool returns nothing). Never copy
Gaffiot's text; macrons in proposed Latin checked with `python -m pipeline latin macron-check`. Apply lines against the
preview (`python -m pipeline review check data/review/ezek1-48-phase2/notes.md --to text/draft/EZK.preview.usfm`).
Don't edit any file but your own, except that facts about the 1554 and 1573 editions go into `docs/editions.md` (in a
Ezekiel section after Isaiah's, evidence cited, the unverified marked). Be economical with page images: find the
pages by the search API first. Use the scratchpad
Use the scratchpad given in your prompt.
Report at the end in a few lines: notes proposed (verse, kind), left out near the bar, and anything the edition summary
must ask Nathan.
