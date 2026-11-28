# Ezra: brief for the notes reader (phase 2)

*2026-11-27.* One reader takes chapters 1–10 (the KJV's numbering, which the draft and preview use; 1738's 8:1–2 are
the KJV's 7:27–28). It writes two files here, exactly as 2 Chronicles' reader A did:

- `notes.md`: the light notes proposed, in the form of `../2chr1-36-phase2/notes-a.md` (read it first,
  whole: its header, *Sources read*, its sections, each item's evidence, **Why it passes the bar**, the proposed
  note's Latin, its **Apply** line, and the items recommended left out). Leave every **Decision:** line blank.
- `notes-1554.md`: Castellio's 1554 annotations on Ezra and the 1554 text's margins, read
  on the page images, in the form of `../2chr1-36-phase2/notes-1554-a.md` (where they are, canvases, crops, the
  annotations sorted, the asterisk table).

**Process and bar:** `../ot-notes-process.md` (decisions 1A–4A) and the bar as it stands (Nathan, 2026-11-19: no note
for a departure without plot or theological significance, a name, place or number included; `../num-notes.md` §F: a
construal the context sets right is left out; 2026-11-21: a note where the book would contradict itself and the Hebrew
does not). See what Nathan accepted for 2 Kings (`../2kgs1-25-edition.md` point 2 and its Decision: one note, and what
was left out) and 1 Kings (`../1kgs1-22-edition.md`: three notes), and what is proposed for 2 Chronicles
(`../2chr1-36-edition.md` point 2, not yet decided).

**Inputs:**
- `../ezra-notes-candidates.md` (`python -m pipeline notes Ezra`): 3 marks, 8 BSB version notes, 15 numerals,
  one short verse.
- The preview `text/draft/EZR.preview.usfm`, the draft fixes `../ezra1-10-draft-fixes.md`, the printed text
  `text/orig/draft/EZR.usfm`, the read lines `data/witnesses/read-1738/Ezra1-10.tsv` (1738's footnotes are its `%`
  rows), and `../ezra1-10-transcription.md` (§ For phase 2: footnotes, marks, asterisks, wording).
- Parallel texts in `sources/parallel/` (WLC, BSB, KJV, Vulgate, LXX), and the NRSVue's footnotes on Bible Gateway (read
  them, don't store them).
- The verse readers' reports `r1.md`–`r3.md` here, and the names reader's `names.md` if written.
- 1554 (MDZ bsb10196330): Ezra's text begins on canvas 259 (after 2 Chronicles, canvases 239–258; the Prayer of
  Manasses on 256–257); the annotations on 2 Chronicles are on canvas 834 (*IN II. PARALIPOMENON*, columns 363–364):
  Ezra's (if any) follow them. Cached crops in `sources/mdz-1554/`; fetch more with `curl`. 1573 (bsb10141277) through
  its search API only. `docs/editions.md` § "2 Chronicles in 1554 and 1573" says what was found there.

**Known candidates** (check each; propose only what passes):
- Castellio's two *G. … H.* marks (8:5 *Zathoe*, 8:10 *Baani*: family names the Greek adds; dropped from the draft,
  their words kept): the BSB itself follows the LXX at 8:5 and 8:10 (its notes). A note, or none as for names?
- **9:9** *Deum nostrum nōn relīquerimus* ("we did not forsake our God"; the Hebrew, the KJV and the Vulgate: "our God
  has not forsaken us"; 1573 the same as 1738: reader r3).
- **4:10–11, 7:12** *Chananæa*, *eximiō Chananæō*: Castellio renders the Aramaic וּכְעֶנֶת ("and now", "and so forth")
  as Canaan, making Ezra "an eminent Canaanite" (reader r2).
- 5:3 *venerunt ad nos* (1750 *ad eos*; the KJV "came to them"), 6:3 (no words for "let the foundations be strongly
  laid"), 4:22 (a question made a statement), 10:28 *Benai* (Hebrew Bebai; 1573 *Benai*), 2:25 (the BSB's note).
- **Numbers**: the candidates' 15 numerals against the Hebrew (the readers found every number in 1:9–11, 2:3–69 and
  8:3–35 matching the KJV: say which candidates are the tool's misreadings).
- 1738's two footnotes (2:63 *d)* on Urim and Thummim, 9:8 *a)* on *palum*) and its two asterisks with no footnote (6:2
  after *Ecbatanis*, 7:6 after *eruditus*), against the 1554 annotations.

**Rules:** cite only evidence you saw (a page, a file, a tool's output; say when a tool returns nothing). Never copy
Gaffiot's text; macrons in proposed Latin checked with `python -m pipeline latin macron-check`. Don't edit any file but
your own two, except that facts about the 1554 and 1573 editions go into `docs/editions.md` (a section "Ezra in
1554 and 1573", evidence cited, the unverified marked). Be economical with page
images: find the pages by the MDZ search API first. Report at the end in a few lines: notes proposed (verse, kind), left
out near the bar, and anything the edition summary must ask Nathan.
