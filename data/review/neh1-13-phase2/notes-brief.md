# Nehemiah: brief for the notes reader (phase 2)

*2026-11-27.* One reader takes chapters 1–13 (the KJV's numbering, which the draft and preview use; 1738's chapters 2
and 8 began inside the KJV's 1:11 and 7:73). It writes two files here, exactly as Ezra's notes reader did
(`../ezra1-10-phase2/notes.md`, `notes-1554.md`):

- `notes.md`: the light notes proposed, in the form of `../2chr1-36-phase2/notes-a.md` (read it first,
  whole: its header, *Sources read*, its sections, each item's evidence, **Why it passes the bar**, the proposed
  note's Latin, its **Apply** line, and the items recommended left out). Leave every **Decision:** line blank.
- `notes-1554.md`: Castellio's 1554 annotations on Nehemiah and the 1554 text's margins, read
  on the page images, in the form of `../2chr1-36-phase2/notes-1554-a.md` (where they are, canvases, crops, the
  annotations sorted, the asterisk table).

**Process and bar:** `../ot-notes-process.md` (decisions 1A–4A) and the bar as it stands (Nathan, 2026-11-19: no note
for a departure without plot or theological significance, a name, place or number included; `../num-notes.md` §F: a
construal the context sets right is left out; 2026-11-21: a note where the book would contradict itself and the Hebrew
does not). See what Nathan accepted for 2 Kings (`../2kgs1-25-edition.md` point 2 and its Decision: one note, and what
was left out) and 1 Kings (`../1kgs1-22-edition.md`: three notes), and what is proposed for 2 Chronicles
(`../2chr1-36-edition.md` point 2 and `../ezra1-10-edition.md` point 2, not yet decided).

**Inputs:**
- `../neh-notes-candidates.md` (`python -m pipeline notes Neh`).
- The preview `text/draft/NEH.preview.usfm`, the draft fixes `../neh1-13-draft-fixes.md`, the printed text
  `text/orig/draft/NEH.usfm`, the read lines `data/witnesses/read-1738/Neh1-13.tsv` (1738's footnotes are its `%`
  rows), and `../neh1-13-transcription.md` (§ For phase 2: footnotes, marks, asterisks, wording).
- Parallel texts in `sources/parallel/` (WLC, BSB, KJV, Vulgate, LXX), and the NRSVue's footnotes on Bible Gateway (read
  them, don't store them).
- The verse readers' reports `r1.md`–`r4.md` here, and the names reader's `names.md` if written.
- 1554 (MDZ bsb10196330): Nehemiah's text follows Ezra's (Ezra on canvases 259–264, `../ezra1-10-phase2/notes-1554.md`);
  the annotations *IN NEHEMIAM* follow *IN ESDRAM* on canvas 835. Cached crops in `sources/mdz-1554/`; fetch more with
  `curl`. 1573 (bsb10141277) through its search API only. `docs/editions.md` § "Ezra in 1554 and 1573" says what was
  found there.

**Known candidates** (check each; propose only what passes):
- Castellio's *L. inquit Esdras, H.* at 9:7 (dropped from the draft, *inquit Esdras* kept; reader r3 made it the prayer's
  speech tag): from the Greek? (Brenton's Nehemiah is not in `sources/parallel/lxx/`: say what you can find.)
- Omissions against the Hebrew (1738 and 1750 alike): 4:13 "on the higher places", 10:26 *Hanan*, 12:36 *Gilalai*, 13:28
  "the Horonite"; 1:1 no superscription ("The words of Nehemiah").
- **Numbers**: 7:19 *duo millia sexcenti septem* (2,607; the Hebrew 2,067; Ezra 2:14 has 2,056); the candidates' numerals.
- Construals: 3:20 *ad montem* ("earnestly"), 3:8 *Haracaimi* ("son of the perfumers" as a name), 6:9 (the prayer read as
  narrative), 11:14 *Gedolimi*, 12:39 *Meam*, 13:24 *Semiazōticē*.
- 1738's nine footnotes (1:1, 3:7, 4:12, 5:14, 7:63, 7:65, 8:15, 10:31, 10:38) and its asterisk with no footnote (4:12
  after *accolebant*), against the 1554 annotations (*IN NEHEMIAM*, after *IN ESDRAM* on canvas 835).

**Rules:** cite only evidence you saw (a page, a file, a tool's output; say when a tool returns nothing). Never copy
Gaffiot's text; macrons in proposed Latin checked with `python -m pipeline latin macron-check`. Don't edit any file but
your own two, except that facts about the 1554 and 1573 editions go into `docs/editions.md` (a section "Nehemiah in
1554 and 1573", evidence cited, the unverified marked). Be economical with page
images: find the pages by the MDZ search API first. Report at the end in a few lines: notes proposed (verse, kind), left
out near the bar, and anything the edition summary must ask Nathan.
