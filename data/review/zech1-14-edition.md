# Zechariah 1–14, phase 2: the edition

*2026-12-09. Decision 85's phase 2 (PLAN.md §4), after phase 1's approval 2026-12-09 (`zech1-14-transcription.md`). Gate 2: the book settled → `text/ZEC.usfm`. The work:
`zech1-14-phase2/` (`BRIEF.md`, the verse readers' `r1.md` (1–6), `r2.md` (7–11), `r3.md` (12–14), the proofreader's `PROOF.md` and `p1.md`, `notes-brief.md` and `notes.md`,
`merge.py`, `final-forms.tsv`, `ZEC.versified.usfm` the draft as settled), `zech-draft-fixes.md`, `zech-orig-fixes.md`. **Settled for now 2026-12-09 by Claude** under Nathan's
standing order of that day.*

## State

- **The edition** (`text/ZEC.usfm`, 211 verses; `data/decisions/Zech.layout.tsv` 211 rows, `Zech.forms.tsv` 121). Chapters 1–6, the night visions: prose, first-person narrative with
  the dialogue quoted (*inquit*, *inquam* outside the marks), the oracles the angel is told to proclaim nested ‘…’ inside his words (1:3, 1:14–17, 2:4–13 as one proclamation, 6:12–15).
  Chapters 7–8: dated narrative as Haggai's, the Lord's words quoted after the frame with *Sīc dīcit* and *inquit Jōva* inside, the message for the people and the people's words nested.
  Chapters 9–11: oracle verse on the BSB's lines, unquoted, 9:1 a heading (`m`); 11:4–17 the shepherd's sign-act in prose with the words given as spoken quoted. Chapters 12–14:
  prose where the BSB has prose (12, 13:1–6, 14), verse for 13:7–9; 12:1 a heading (`m`). Paragraphs at each chapter's start, the frames and new visions (1:7, 1:18, 5:5, 6:9) and
  the KJV's ¶ outside quotations (7:4, 7:8, 8:18, 11:10, 11:15 and in 12–14). Title `\mt1 Zacharīās` (the settled form, Luke and 2 Chronicles). Gold rebuilt, ledger `settled`,
  the draft and preview removed.
- **Versification**: chapter 13 from 1738's eleven verses to the KJV's nine (`Zech.draft.edits.tsv`, 6 rows). The Vulgate's map (as the KJV) and the Septuagint's (its 2:1–4 are
  KJV 1:18–21, 2:5–17 KJV 2:1–13) checked.

## Calls made (for Nathan's later reading)

1. **The edited text** (`zech-draft-fixes.md`, 8 items): 9:1 the parenthesis's opening mark (1750's), 9:13 *natos*, 13:4 *induent*, 13:7 *dispergentur*, 14:16 *quicumque* (1738's
   misprints and line-end divisions); 1:15 *adjuvere* (the draft's u/v step had *adivvere*), 3:1 *Ostendit* (a split drop capital), 6:10 and 6:14 *Holdaianis*, *Idaianis*, *Idaias*
   (the i/j step had made the vowel a *j*; as the settled *Banaiās*). 2:8 *dispoliārunt* by the rule of `dispolio-spelling.md`.
2. **The printed text** (`zech-orig-fixes.md`): 1:5's stray `\p`; 3:1 *O stendit* → *Ostendit*. Both found after approval.
3. **Forms**: the ablative *Jōvā* after *ā/ab* (2:9, 2:11 twice, 4:9, 6:15, 7:1, 7:12, 10:1, 12:5), which the preview missed (r2, `final-forms.tsv`, p1); 7:3 and 7:5 the
   question particle *ne* printed apart (short *ne*); 12:3 *mōlītī* (*mōlior*); names *Sophonīæ*, *Tōbīās* (the settled forms), *Holdaiānīs*, *Tōbīānīs*, *Idaiānīs*, *Idaiās*, *Helemus*,
   *Hen*, *Senaariā* (no source; marked by analogy or left).
4. **Two notes** (`zech1-14-phase2/notes.md`): **8:6** his reading, *etiam mihi vidēbitur arduum*, a statement where the Vulgate, the Septuagint and the moderns ask *should it be too
   hard for me?*; **6:14** the Hebrew's two names for the same men (Helem and Hen here, Heldai and Josiah in 6:10; decision 88). Left out: **5:6** (kind A, *speciēs* with the
   Hebrew against the Greek's *iniquity*; as Habakkuk 2:5), 5:3 (1738's footnote, his *non enim intelligo*, as Isaiah 27:7), 9:9, 11:12–13, 12:10, 13:7 (NT quotations), 14:5, 14:6.
5. **Left for Nathan**: r1's departures from the brief (4:8 as Zechariah's own frame, the angel's speech closed at 4:7; 6:12–15's nested quote open to 6:15 where the BSB closes at 6:13);
   r3's prose for 12, 13:1–6 and 14 (the BSB's; the brief had said verse); 9:4 *ea … cōnsūmenda* read as nominative; 9:8 *monumentum* (perhaps for *mūnīmentum*; 1738 and 1750 agree,
   1573 not checked); 14:6 *cara dies* (his literal rendering of the Hebrew, kept); 4:8 the one frame without a paragraph (r1 took the draft's `\p`, r2 and r3 the KJV's ¶).
