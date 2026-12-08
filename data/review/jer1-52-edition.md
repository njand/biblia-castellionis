# Jeremiah 1–52, phase 2: the edition and its notes

*2026-12-07. Decision 85's phase 2 (PLAN.md §4), begun 2026-12-05 after the printed text was approved for now
(`jer1-52-transcription.md`), finished on Nathan's "Finish the work on Jeremiah" (2026-12-07) after the weekly pause
(`jer1-52-phase2/STATUS.md`). Gate 2: the book settled with its notes → `text/JER.usfm`. Modelled on Isaiah
(`isa1-66-edition.md`). The work: `jer1-52-phase2/` (briefs, nine verse readers' reports `r1.md`–`r9.md`, `notes.md`,
four proofreaders' `p1.md`–`p4.md`, `merge.py`), the draft fixes `jer1-52-draft-fixes.md`.*

**Decision:** every point below as Claude recommends, settled for now under decision 30 (Nathan's in-depth reading
comes later; each call stays reviewable). Points 8 and 9 are left for him.

1. **The book settled.** `text/JER.usfm`: the draft with the approved spelling rules and the merged calls
   (`data/decisions/Jer.layout.tsv`, 1,362 rows, one per verse; `Jer.forms.tsv`, 645). Verse on the BSB's lines, prose in
   the narrative (chapters 19–21, 26–29, 32, 34–45 in part, 52 as 2 Kings 24:18–25:30) and the oracle headings.
   39:1-2 and 41:13-14 are numbered as ranges (`\v 1-2`), Castellio's sentence not dividing at the KJV's boundary.
   Title `\mt1 Jēremīās` (1738 prints IEREMIAS.).
2. **Five notes** (`jer1-52-phase2/notes.md`, decision 88's bar): **1:12** *mātūrābō* (the almond/watching wordplay,
   Castellio's own gloss); **10:11** (Castellio printed this verse in Italian in 1554 and 1573, to mirror the Aramaic;
   1738 prints a later editor's Latin, which the edition keeps); **25:26** *Sesac* and **51:1** *Lebcamai* (the
   ciphers for Babylon and Chaldea); **27:1** *Jōācimī* (the Hebrew's Jehoiakim where the chapter itself names
   Zedekiah; the BSB and NRSVue read Zedekiah). **Left out near the bar:** 52:15 (Castellio's emendation from 2 Kgs
   25:11), 31:31–34, 31:22, 52:31, 17:16, 2:34, 20:3 *Omniterrium*, 23:33–38 *minæ*, 26:22 *hominēs Ægyptiōs*, 46:25.
3. **Draft fixes** (`jer1-52-draft-fixes.md`): 1738's slips; three words to 1573 (46:23, 25:13, 18:3); four kept as
   1738 (40:10, 49:29, 17:10, 50:15); names to the settled forms; the readers' finds (§8).
4. **Spelling rules added** (`data/rules/orthography.tsv`): eight *-mpt-*/*-mps-* word rules (2026-12-06), and now
   *adpellātum*, *adposuīque*, *adplicet* (ad- assimilated, decision 37), *brachiumque* → *bracchiumque*, and the two
   old rules *obediverit*/*obedivissent* retargeted to *oboedierit*/*oboedissent* (they predated decision 42's stem
   rule *obedi → oboedi*; settled books are untouched).
5. **The proofreaders** (p1–p4, every verse): no omission or unexplained change against 1738; no layout row changed.
   65 forms rows: the ablative *Jōvā* (about twenty places where the preview had *Jōva*), ablative *hōc*, *vēnit*,
   *hic*, names to the settled macrons (*Bārūch-*, *Magdōl-*, *Dībōn-*, *Jōnādabī*, *Phassūr*), *āles*, *lustrum*,
   *sinam*, *fētificāveritis*.
6. **Quotation**: as r1–r9's conventions (`BRIEF.md`, `STATUS.md`): God's words in the oracles unquoted, scenes and
   words after a verb of saying quoted, relayed messages nested.
7. **The parallel numbering** checked first (`data/versification/lxx.map.tsv`, 41 shift rows; the Vulgate's 37:4–5).
8. **For Nathan (not decided): spelling and name gaps left as 1738 prints them** — *Anāthōtēnsibus* (1:1) beside
   *Anāthōth-*, *Tōpheth/Tōphet* (7:31, 19:6–14: 1738 varies; the settled 2 Kgs 23:10 *Tōphet*), *Cittiās* (2:10) beside
   *Cittimus*, *Ammōnis* (25:3: Josiah's father, settled *Āmōn*; now *Āmōnis*, `edition-fixes.md` 469, 2026-12-08), *Choniās* (22:24, 22:28) beside *Jechoniās*,
   *Merōdachus* (50:2, settled *Merōdacus*), 20:17 *necāveris*, 26:16 *adloquī*, 51:44 *bolum*, *adscīscente* (30:21),
   *Tōphet* and the chapter 39 officers' names.
9. **For Nathan (not decided): quotation calls** — 18:5–11 unquoted but 24:4–10 quoted though the frames are alike;
   45:2–5's *Sīc dīcit Jōva* unmarked where Isa 37:6 and 2 Kgs 19:6 nest it in ‘…’; the questions of the notes
   (10:11 Italian or Latin; 31:31–34, 31:22, 52:31 left without notes).
10. **For Nathan: the printed text's footnotes** (1738's 156 lettered footnotes; 22 asterisks = 1554/1573's annotations
    *IN IEREMIAM*): not printed (decision 67), as Isaiah's point 10.
