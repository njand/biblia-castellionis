# 1 Chronicles: brief for the two notes readers (phase 2)

*2026-11-25.* Reader A takes chapters 1–12 and reader B takes 13–29, on the KJV's numbering, which the draft and preview
use. 1738's chapter 13 begins at KJV 12:39, as `BRIEF.md` explains. Each reader writes two files here, exactly as
2 Kings' readers did:

- `notes-a.md` / `notes-b.md`: the light notes proposed, in the form of `../2kgs1-25-phase2/notes-a.md`. Read that
  whole file first: its header, *Sources read*, its sections, each item's evidence, **Why it passes the bar**, the
  proposed note's Latin, its **Apply** line, and the items recommended left out. Leave every **Decision:** line blank.
- `notes-1554-a.md` / `notes-1554-b.md`: Castellio's 1554 annotations on your chapters and the margins of 1554's text,
  read on the page images, in the form of `../2kgs1-25-phase2/notes-1554-a.md` (where they are, the canvases, the
  crops, the annotations sorted, the asterisk table).

**Process and bar:** `../ot-notes-process.md` (decisions 1A–4A), and the bar as it stands:
- no note for a departure without plot or theological significance, a name, place or number included (Nathan,
  2026-11-19);
- a construal that the context sets right is left out (`../num-notes.md` §F);
- a note where the book would contradict itself and the Hebrew does not (2026-11-21).

See what Nathan accepted for 2 Kings: `../2kgs1-25-edition.md` point 2 and its Decision (one note, 3:27, and what was
left out). Chronicles has many parallels in Samuel–Kings, so a numeral or name that differs from its parallel is not a
note by itself: the Hebrew of Chronicles differs too, and Castellio follows it.

**Inputs:**
- `../1chr-notes-candidates.md` (`python -m pipeline notes 1Chr`): your chapters' entries (81 numerals against the
  Hebrew, 50 BSB version notes, 7 short verses). **Its one "Castellio's mark" (18:8) is a false hit**: the raw OCR line
  it quotes (*tulit rex Dauid, G.L. ex quo fecit Solomo*) is 2 Sam 8:8 (`sources/archive/1738/text.txt` line 43221,
  under 2 Sam 8:7–9). That mark was handled in 2 Samuel, and 1738's 1 Chr 18:8 has no mark (Claude, 2026-11-25).
  Check the 1554 text of 1 Chr 18:8 all the same.
- The preview `text/draft/1CH.preview.usfm`, the draft fixes `../1chr1-29-draft-fixes.md`, the printed text
  `text/orig/1CH.usfm`, the read lines `data/witnesses/read-1738/1Chr1-29.tsv` (1738's footnotes are its `%` rows), and
  `../1chr1-29-transcription.md` (§ Footnotes and asterisks; § Wording).
- Parallel texts in `sources/parallel/` (WLC, BSB, KJV, Vulgate, LXX), and the NRSVue's footnotes on Bible Gateway (read
  them, don't store them).
- The verse readers' reports `r1.md`–`r10.md` here, and the names reader's `names.md` if written (use its forms).
- 1554 (MDZ bsb10196330): the text of 1 Chronicles follows 2 Kings (which begins on canvas 204, column 383). The
  annotations on 1 Chronicles (headed *IN PARALIP.* or similar) should follow 2 Kings' (canvas 833, column 362).
  Cached pages are in `sources/mdz-1554/`; fetch more with PowerShell `Invoke-WebRequest` (Git Bash curl fails TLS to
  MDZ). Reach 1573 (bsb10141277) through its search API only. `docs/editions.md` § "2 Kings in 1554 and 1573" says what
  was found.

**Known candidates** (check each; propose only what passes):
- 1738's 7 lettered footnotes: *a)* 15:21 *octauæ* (*hoc non intelligo.*), *b)* 20:6 *senos*, *c)* 24:23 (*hic
  veterem versionem secutus sum.*), *d)* 25:1, *e)* 25:3 *qui,* (*deest vnus.*), *f)* 26:23 (*imperfecta est oratio.*),
  *g)* 26:29 *operi*. *a)*, *c)*, *e)* and *f)* are Castellio's remarks on the text itself: are they in 1554? Are they
  his?
- The nine asterisks with no footnote (2:18, 3:5, 11:12, 24:6, 25:1, 26:22, and rows 150, 212, 271 of the read lines),
  against the 1554 annotations.
- 11:40 *Gareb* and 18:4 *millia* (in the Hebrew, missing in 1738 and 1750): what does 1554 print? A missing word in
  1554 too is Castellio's text; a word in 1554 but missing in 1738 is a slip for the draft.
- The wording doubts against 1750 (21:29 *eo in conspectum*, 29:25 *ante eum fuerat*, names in ch. 24): 1554's reading,
  for the record.
- 8:33, 9:39 *Cim*; 9:43 *Banaam*: 1554's reading, for the names reader.
- The 81 numerals and 50 version notes of the candidates.

**Rules:** cite only evidence you saw (a page, a file, a tool's output), and say when a tool returns nothing. Never copy
Gaffiot's text. Check the macrons of any Latin you propose with `python -m pipeline latin macron-check`. Don't edit any
file but your own two, with one exception: facts about the 1554 and 1573 editions go into `docs/editions.md`, in a
section "1 Chronicles in 1554 and 1573", with the evidence cited and anything unverified marked. Report at the end in a
few lines: the notes proposed (verse, kind), those left out near the bar, the draft slips that 1554 shows, and anything
the edition summary must ask Nathan.
