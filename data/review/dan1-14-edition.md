# Daniel 1–14, phase 2: the edition and its notes

*2026-12-09. Decision 85's phase 2 (PLAN.md §4), after phase 1's approval 2026-12-08 (`dan1-14-transcription.md`). Gate 2: the book settled with its notes → `text/DAN.usfm`. Modelled on Ezekiel
(`ezek1-48-edition.md`). The work: `dan1-12-phase2/` (briefs, verse readers' `r1.md`–`r4.md`, `notes.md`, proofreaders' `p1.md`–`p3.md`, `versify-1011.md`, `merge.py`), `dan-orig-fixes.md`.
**Settled for now 2026-12-09** (Nathan, "Accept all": the four printed-text corrections applied to `text/orig/DAN.usfm`, the eight notes applied, chapters 1–12 in `text/DAN.usfm`, gold and ledger current). Susanna and Bel (13–14) stay in `text/draft/DAN.usfm` for the Apocrypha section; the inner `\p` kept. Nothing is committed.*

## State

- **The edition as built** (`text/draft/DAN.preview.usfm`, 730 lines; `data/decisions/Dan.layout.tsv` 460 rows, `Dan.forms.tsv` 160): chapters 1–12 and, as part of the book, Susanna (13) and Bel (14), all prose except
  7:9–10, 7:13–14, 6:26–27 and the Greek insertion's prayer and song (inside 3:23), which are verse. Tests pass (233).
- **Versification** (`data/versification/Dan.draft.edits.tsv`, 95 rows): 3:23 holds 1738's 24–91 (your call, "Inside 3:23"); 5:30 split; 5:11–13 re-divided at *quod eum Danielem* and *Tum Daniel ad regem* (p2's find);
  10:21–11:36 renumbered (versifier, 22 rows; the angel's speech now crosses the chapter break with *p* and a reopened “ at 11:1). The Vulgate's map is checked (`vulgate.map.tsv`: Vulgate 3:24–90 the insertion,
  3:91–97 = KJV 3:24–30, 3:98–100 = KJV 4:1–3, 4:1–34 = KJV 4:4–37); Brenton's has no Daniel in `lxx/*.tsv` (only a Greek USFM file, Theodotion's text), so no LXX map.
- **Quotation conventions** as Ezekiel's: the angel's speech 10:11–12:4 one quotation, broken only by *inquit*; Daniel's telling 7:2–28 one quotation with the interpreter's words in ‘…’; prayers (9:4–19) one quotation;
  reported speech in infinitives unquoted (4:23, 7:19, 12:7). `propose` still lists five spots to look at (7:5, 7:17, 7:23 nested ‘…’; 10:21 and 11:45 end inside the angel's quotation): intended.

## For you

1. **Printed-text corrections** (`dan-orig-fixes.md`, **needs your accept**; `text/orig/DAN.usfm` is not touched until you do): four long *ſ* read as *f*: 3:23 *fociis* → *sociis*, 4:15 *fortem* → *sortem*, 4:23 *fortis* →
   *sortis*, 9:12 *præsuere* → *præfuere*. The read lines, the draft and the readers' rows are already corrected. Also not in the approved printed text: Castellio's *CHALD.* mark above chapter 4 (in the read lines,
   `Dan1-14.tsv` and 1573) and 1738's footnote calls (e.g. the asterisks in 11:17).
2. **Notes** (`dan1-12-phase2/notes.md`, Decision lines blank; the nine Apply lines check against the rebuilt preview): Castellio's marks as notes, as Ezekiel, Psalms, Proverbs and Esther (3:1 the weakest: his *undēvīcēsimō* is the
   nineteenth, the Greek's the eighteenth, 1738 prints no *G.* there; 3:23 one note at the start of the insertion, 3:24's *CHAL.* dropped; 3:30; 7:9 *G. … H.*), his readings 3:25 *Deō nātī* and 5:2 *avus*/*nepōs* (the clearest), and two
   framing notes outside the bar (2:4 the book's Aramaic, 5:25 the words on the wall). Left out near the bar: 3:17, 9:25 *Messiam* (margin *Christum*), margin glosses at 4:16 and 7:18, 11:6, 11:17, dates at 1:1 and 2:1, 11:38 *Maozim*;
   the numerals (70 weeks, 2300, 1290, 1335) are the Hebrew's. **Your call**: whether the marks become notes at all, whether 3:23 gets one note or one at each end, and the two framing notes.
3. **Spelling rules added** (`data/rules/orthography.tsv`, approved under decision 30's standing rule): *intelligentia* → *intellegentia*, *adparuerunt* → *apparuerunt*, *adpellatur* → *appellatur*, *adpulisti* →
   *appulisti*, *evestigio* → *e vestigio*. Proofreaders' other gaps: 6:18 *incœnatus* (Gaffiot heads *incēnātus*; a rule if it should match *cēnātiōnem* 5:10).
4. **Left as printed in the draft's words** (printer's misprints, decision 58): 3:23 *Domi num*, 3:6 *euestigio*, 4:23 *terrestribusesse*, 5:7 *incollo*, 5:23 *Deo,(cujus*, 7:19 *exqui, rere*, 9:3 *regniPersici*, *inPerside*,
   10:… *comitanbus*, *temporre*, *facium*, *citiæ* (11:30, capitalised; the settled books spell *Cittiās*), 13:20 *fumus* (*sumus*), 14:7 *sumtum*; the phase-2 phrase rules for the run-together words are for you.
5. **Paragraphs**: r1 and r2 kept inner `\p` as "1738's indents"; 1738 has none inside chapters. They sit at the BSB's section breaks (1:8, 1:17, 2:14 …): an editorial paragraphing. Keep or drop?
6. **Susanna and Bel** (13–14) were read for layout and forms by r4 from the Vulgate and the sense (no BSB or KJV text); no proofreader has read them; their notes (*G. L.* before 13:1 is in `text/orig` only; 1738's footnote at 13:46)
   are not done. They belong to the Apocrypha section (decision 55): settle them with the book or hold them?
7. **Uncertain**: 11:22 *grassātūrā* (a guess, flagged by p3); 13:54 supplied full stop after *videris* (13:58 has one); the unchecked first-leaf gutter and edge verse starts (see the transcription); 5:11–13's boundaries rest on the KJV.

## Next

On your word: accept `dan-orig-fixes.md` (apply to `text/orig/DAN.usfm`), decide the notes, then `review apply` for notes and layout, move the chapters into `text/DAN.usfm`, `pipeline gold Dan`,
the ledger to `settled`, remove the draft and preview.
