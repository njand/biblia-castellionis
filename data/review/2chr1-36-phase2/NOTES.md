# 2 Chronicles: brief for the two notes readers (phase 2)

*2026-11-26.* Reader A takes chapters 1–18, reader B 19–36 (the KJV's numbering, which the draft and preview use;
1738's chapter breaks sit differently at 10:1, 13:1, 19:1, 23:1, 25:1, 27:1, 28:1 and 29:1, `BRIEF.md`). Each writes
two files here, exactly as 2 Kings' readers did:

- `notes-a.md` / `notes-b.md`: the light notes proposed, in the form of `../2kgs1-25-phase2/notes-a.md` (read it first,
  whole: its header, *Sources read*, its sections, each item's evidence, **Why it passes the bar**, the proposed
  note's Latin, its **Apply** line, and the items recommended left out). Leave every **Decision:** line blank.
- `notes-1554-a.md` / `notes-1554-b.md`: Castellio's 1554 annotations on your chapters and the 1554 text's margins, read
  on the page images, in the form of `../2kgs1-25-phase2/notes-1554-a.md` (where they are, canvases, crops, the
  annotations sorted, the asterisk table).

**Process and bar:** `../ot-notes-process.md` (decisions 1A–4A) and the bar as it stands (Nathan, 2026-11-19: no note
for a departure without plot or theological significance, a name, place or number included; `../num-notes.md` §F: a
construal the context sets right is left out; 2026-11-21: a note where the book would contradict itself and the Hebrew
does not). See what Nathan accepted for 2 Kings (`../2kgs1-25-edition.md` point 2 and its Decision: one note, and what
was left out) and 1 Kings (`../1kgs1-22-edition.md`: three notes). 2 Chronicles retells Kings: where Castellio's
Chronicles agrees with his settled Kings against the Hebrew of Chronicles (or the reverse), say so.

**Inputs:**
- `../2chr-notes-candidates.md` (`python -m pipeline notes 2Chr`): your chapters' entries (28 numerals against the
  Hebrew, 25 BSB version notes, Castellio's one mark, one short verse).
- The preview `text/draft/2CH.preview.usfm`, the draft fixes `../2chr1-36-draft-fixes.md`, the printed text
  `text/orig/draft/2CH.usfm`, the read lines `data/witnesses/read-1738/2Chr1-36.tsv` (1738's footnotes are its `%`
  rows), and `../2chr1-36-transcription.md` (§ For phase 2: footnotes, marks, asterisks, numbers, wording).
- Parallel texts in `sources/parallel/` (WLC, BSB, KJV, Vulgate, LXX), and the NRSVue's footnotes on Bible Gateway (read
  them, don't store them).
- The verse readers' reports `r1.md`–`r11.md` here (those written so far), and the names reader's `names.md` if written.
- 1554 (MDZ bsb10196330): the text of 2 Chronicles follows 1 Chronicles, after 2 Kings (whose text and annotations
  `../2kgs1-25-phase2/notes-1554-a.md`, `-b.md` locate: text near canvas 217, annotations *IN IIII. LIB. REGVM* on
  canvas 833); the annotations on Chronicles (headed *IN … PARALIP.* or as headed) follow 2 Kings'. Cached pages are in
  `sources/mdz-1554/`; fetch more with `curl` (or the web-fetch tool if curl fails TLS). 1573 (bsb10141277) through its
  search API only. `docs/editions.md` § "2 Kings in 1554 and 1573" says what was found.

**Known candidates** (check each; propose only what passes):
- **The Prayer of Manasses** (33:13): printed by 1738 inside the chapter, marked *L.* … *H.* (dropped from the draft,
  its words kept). Does 1554 print it here, marked so? Its place in the Bible is Nathan's question
  (`../2chr1-36-transcription.md` point 2); a note at 33:13 saying it is from the Latin, not the Hebrew, is your call.
- 25:28 *L. G. … Davidis … H.* with 1738's footnote *b) Heb. Iudææ.* (the Hebrew "city of Judah").
- **Numbers**: 13:3 (40,000 and 80,000 for the Hebrew's 400,000 and 800,000) and 13:17 (50,000 for 500,000), with
  1738's asterisk at 13:3; 15:11 *sexcentos* (700); 27:8 *decimo quinto* (25, as 27:1); 36:11 *undecimo* (21); the
  candidates' other numerals. Which are Castellio's (1554), which 1738's?
- 1738's 10 footnotes (glosses; 9:12's says *Correxi autem hunc locum ex 3. Reg. 10, 19.*: Castellio corrected 9:12 from
  1 Kings 10) and its asterisks with no footnote (4:11, 9:17, 9:18, 13:3, 20:1, 21:3, 22:6, 28:16, 29:19, 36:8), against
  the 1554 annotations.
- Omissions noticed: 29:22 (the lambs), 30:24 (the princes' gift).

**Rules:** cite only evidence you saw (a page, a file, a tool's output; say when a tool returns nothing). Never copy
Gaffiot's text; macrons in proposed Latin checked with `python -m pipeline latin macron-check`. Don't edit any file but
your own two, except that facts about the 1554 and 1573 editions go into `docs/editions.md` (a section "2 Chronicles in
1554 and 1573", evidence cited, the unverified marked; reader B adds to reader A's section). Be economical with page
images: find the pages by the MDZ search API first. Report at the end in a few lines: notes proposed (verse, kind), left
out near the bar, and anything the edition summary must ask Nathan.
