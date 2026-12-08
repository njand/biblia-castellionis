# Ezekiel 1–48, phase 2: the edition and its notes

*2026-12-08. Decision 85's phase 2 (PLAN.md §4), after phase 1's approval the same day (`ezek1-48-transcription.md`). Gate 2: the book settled with its notes
→ `text/EZK.usfm`. Modelled on Jeremiah (`jer1-52-edition.md`). The work: `ezek1-48-phase2/` (briefs, nine verse readers' reports `r1.md`–`r9.md`, `notes.md`, four
proofreaders' `p1.md`–`p4.md`, `merge.py`, `fixes.py`, `apply_draft_fixes.py`), the draft fixes `ezek1-48-draft-fixes.md`, the printed-text corrections `ezek-orig-fixes.md`.*

**Decision:** every point below as Claude recommends, settled for now under decision 30 (Nathan, 2026-12-08, "Apply your recommendations. Be sure to go with the correct
semantic meaning where there is a judgement call."). His in-depth reading comes later; each call stays reviewable. Points 2, 3 and 7 are left for him.

1. **The book settled.** `text/EZK.usfm`: the draft in the KJV's numbering (203 versification rows) with the approved spelling rules and the merged calls
   (`data/decisions/Ezek.layout.tsv`, 1,273 rows, one per verse; `Ezek.forms.tsv`, 499). Prose where the BSB sets prose (the visions, the narrative, chapters 40–48 and
   most of 1–14), verse on the BSB's lines for the oracles and songs (7:2–27, parts of 17 and 18, 19:2–14, 21:9–17 and 25–32, 23:32–34, 26:17–18, 27:3–11 and 25–36,
   28:12–19, the dirges 31–32, 35:3–4). Title `\mt1 Ezechiēl` (1738 prints EZECHIEL.). 2:1 opens a paragraph (`p`): the KJV's chapter break falls inside Castellio's sentence
   *Eō vīsō … audīvī loquentis vōcem, et ita mihi dīcentis*, and a chapter must open a paragraph.
2. **Ten notes** (`ezek1-48-phase2/notes.md`, decision 88's bar): Castellio's four *G.…H.* marks, dropped from the text with a note each as in the Psalms, Proverbs and Esther
   (**20:15**, the weakest, a single pronoun, kept for consistency; **40:43**; **40:44**; **43:7**); **22:25** (he keeps *prophets*, the moderns read *princes*); four of his own readings
   (**31:11** *deō gentium*; **28:14** *ut sīs deus*; **39:2** *sextabō*; **27:15** *Rhodiī* for Dedan, a name in a list, kept because the edition would otherwise say *Rhodians* where the
   Hebrew has Dedan: confusion over who is who, decision 88); and **41:3** (added by Claude: 1573 prints *G.vtriusque humeri H.*, 1738 prints the words without the signs; the Septuagint's
   *seven cubits on this side and seven on that* against the Hebrew's *the width of the entrance seven cubits*). **Left out near the bar:** 1:10 / 10:14, 48:35, 16:57, 32:27, 37:23, 40:49, 8:14,
   4:5–6, 20:25, 21:21, 38:2–3 (his admission *Gog & Magog … ego nescio*), 45:1, 47:1–12. 38:6 has no mark (the candidates file's hit was Judith 2).
3. **Quotation conventions** (`ezek1-48-phase2/BRIEF.md`): the oracles after *Sīc dīcit Dominus Jōva* are the book's own voice, unquoted; a charge before one is quoted and closed at its colon; words said
   to the prophet are quoted; Castellio's vocative is *homō*, not *fīlī hominis*. **Left for Nathan:** long speeches kept as one quotation with *inquit Dominus Jova* closing and reopening it (14:13–20,
   chapter 18, 23:2–21, 43:7–17, 47:8–12), against the alternative of an unquoted oracle; 33:27; 12:11 and 17:9/17:12 (unquoted where the BSB quotes); 21:14–17 (the sword song unquoted); 6:11 (only *Āh*);
   unframed charges quoted (4:1, 5:1, 13:17, 19:1); 3:9–10 one speech.
4. **Words corrected** (`ezek1-48-draft-fixes.md`, all by sense): **printed text** (`ezek-orig-fixes.md`, applied to `text/orig/EZK.usfm`): twelve misreadings of the page (5:1 *trutina*, 7:15 *Foris arma*,
   15:2 *arborum*, 16:32 *similis*, 16:51 *insontes*, 20:35 *solitudinem*, 21:12 *gladius* (a catchword), 28:14 *sacro*, 36:19 *dissipaui*, 39:27 *conspectu*, 41:7 *circuitus*, 45:1 *sortiemini*); the read lines are
   corrected with them and the draft rebuilt from them. **The draft's own words:** 9:9 *deseruisse* (*dēserō*), 11:1/11:13 *Banaiae*, 11:2 *consilium*, 15:2 *ramosis*, 18:9 *ex meis*, 18:30 *pro suis*, 18:31
   *peccata commisistis*, 18:32 *revocate*, 20:18 *-ve*, 28:13 *jaspidem*, 41:1 *cubitorum*, 41:3 *cubitis*, 41:24 *valva*, 13:18–21 *pulvinulos*; printer's misprints stay as printed in `text/orig/`
   (decision 58). **Two by sense:** 27:22 *Ramani* for 1738's *Romani* (1573 prints *Ramani*; the Hebrew's *Sheba and Raamah* are the merchants of the trade list, not Romans, and the KJV has Raamah) and 39:15 *valle* for
   *vallae* (a genitive after *in* makes no sense; 1573 *valle*; the Hebrew's valley of Hamon-gog).
5. **Stops** (layout rows): 8:4 a comma before *qua* (*gloriam, qua forma videram*: the relative clause, not a new sentence; 1738's full stop is a misprint); 24:22 a colon after *facio* (1573; the clauses
   that follow are what they shall do); 24:14 and 30:12 a full stop (1573 agrees); 40:45, 43:16 and 37:8 supplied where 1738 prints none and a capital follows; 43:18 comma → colon.
6. **Spelling rules added** (`data/rules/orthography.tsv`, 31 word rows): *adpendic-* → *appendic-*, *adpar-/adpon-/adport-/adpos-* → *app-/apport-/apposu-*, *adscend-* → *ascend-* (the settled books have
   *ascendit* 55×), *humer-* → *umer-*, the *-ms-/-mt-* words → *-mps-/-mpt-*, *quatuor-* → *quattuor-*, *septemtrion-* → *septentrion-*, *decimoquarto* → *decimo quarto*, *vigintiquinque* → *viginti quinque*,
   *faeditatibus* → *foeditatibus* (Gaffiot *fœdĭtās*). Left as the settled books have them: *adf-/adg-/ads-* words.
7. **Edition-wide slips, fixed 2026-12-08 at Nathan's request** (hand edits to settled text): Jeremiah 9:12 *rēgiō* → *regiō*; Jeremiah 40:8 and 42:1 *Jezonias* → *Jezoniās*; Ezekiel 26:1 and 33:30 *ā Jōva* → *ā Jōvā*. The "six settled *ā Jōva*" were not found: a search of `text/` finds only two ablative *ā Jōva*, both in Ezekiel, now fixed; the other *Jōva* before a preposition are nominatives. 2 Kings has no *Jezonias* (25:23 already reads *Jazaniās*).
8. **Names left unmarked** (no lexicon answer): *Chobar*, *Buzis*, *Deblatha*, *Ramani* and the like (the readers' and proofreaders' lists); Castellio's *Tabernaculana/-imea* (Oholah and Oholibah).
9. **From phase 1, still open:** the asterisks without footnotes, the uncheckable gutter and edge verse starts, tight commas, and the zoomed second reading of leaves 954–965 and 969–980 (not done).

The ledger, `data/gold/Ezek.tsv` and the tests (233, pass) are current. `merge.py` no longer runs: the draft and the preview were removed on settling (their rows are in `data/decisions/`).
