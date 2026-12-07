# Isaiah 1–66, phase 2: the edition and its notes

*2026-12-04. Decision 85's phase 2 (PLAN.md §4), begun on Nathan's "Start phase 2" after the printed text was approved
for now (`isa1-66-transcription.md`, gate 1, 2026-12-04), and finished on his instruction of the same day: "After the
quota resets, do all of the remaining work on Isaiah, apply your recommendations (e.g. changing spelling where it makes
a word sense fit the context better, and the notes you think deserve inclusion). Then commit and push to GitHub." This
is gate 2: the book settled with its notes → `text/ISA.usfm`. Modelled on the Song (`song1-8-edition.md`) and
Ecclesiastes (`eccl1-12-edition.md`). The work: `isa1-66-phase2/` (`STATUS.md`; the briefs `BRIEF.md`, `notes-brief.md`,
`PROOF.md`; the eleven verse readers' reports `r1.md`–`r11.md`; `notes.md`, written in four parts; the four
proofreaders' `p1.md`–`p4.md`; `merge.py`), the draft fixes `isa1-66-draft-fixes.md`, the printed text's fixes
`isa-orig-fixes.md`, and six settled slips proposed in `edition-fixes.md` (items 463–468).*

**Decision:** every point below as Claude recommends (Nathan, 2026-12-04: "apply your recommendations … and the notes
you think deserve inclusion"). Settled for now under decision 30; Nathan's in-depth reading comes later, and each call
below is kept reviewable. Point 9 accepted by him 2026-12-07; point 10 is left for him.

## The points (each decided as recommended)

1. **The book settled for now.** The preview `text/draft/ISA.preview.usfm`: the draft with the approved spelling rules
   and the merged calls (`data/decisions/Isa.layout.tsv`, 1292 rows, one per verse; `Isa.forms.tsv`). The 1292 items in
   `isa1-66-ch01.md` … `-ch66.md` all check (`review check`: 1292 already applied). Isaiah is **verse** on the BSB's
   lines where the BSB sets verse, broken only where Castellio's own clauses end, and **prose** in the narrative (6–8 in
   part, 20, 36–39, matching the settled 2 Kings 18–20) and the oracle headings (1:1, 2:1, 13:1, 15:1, 17:1, 19:1, 21:1,
   21:11, 21:13, 22:1, 23:1, 14:28, 26:1, 30:6, 38:9, set `m`, the verse after a heading inside its row with no stanza
   break, as Prov 30:1). The BSB's section headings are left out. Eleven verse readers set every verse; four
   proofreaders read every verse against 1738, the BSB, the Vulgate, the Hebrew, 1573 and the settled books.
2. **Seven notes** (`isa1-66-phase2/notes.md`; the NRSVue's footnotes read at Bible Gateway where a doubt remained;
   1554 and 1573 read in the OCR, page images where cited):
   - **7:14** *puella*: the Hebrew's *ʿalmah*; the Septuagint's and Matthew 1:23's *virgō* (the edition's own Matthew
     reads *Virgō ventrem lātūra est*). The note gives Castellio's own reason from his 1554 annotation, printed in 1573
     under the chapter: Matthew followed the Greek, because Isaiah foretold the virgin birth *nōn verbō, sed rē ipsā et
     sententiā*. Without it the edition's Isaiah and Matthew contradict each other on the most quoted verse of the book.
   - **10:17** *Augustus*: Castellio's word for "the Holy One", its first place in Isaiah (26 in all), with the note of
     Job 6:10 and Psalms 71:22, 78:41 (*Augustus hīc Deus est; Hebraicē …*).
   - **12:2** and **26:4** *Ja*: the short name of God, glossed with Castellio's own margin (*Ja idem quī Jōva dīcitur,
     dēcurtātō verbō*, 1738's footnote *m)* and 1573's margin); at both places, as the Psalms note theirs.
   - **21:8** *clāmat leō*: the moderns follow the Dead Sea scroll's "watcher"; Castellio keeps the Hebrew's lion, as his
     margin shows (*speculator, leōnis mōre speculāns*), and without the note a lion speaks the watchman's words.
   - **56:8**: Castellio makes the wild beasts of 56:9 the ones gathered (his 1554 annotation: as Ezek 39:17); the moderns
     supply "others", the foreigners. The closest call of the set: who is gathered changes the sense of the promise.
   - **66:4** *īnfantēs*: "their infants" (his margin: God will punish even the infants) where the Hebrew, the Vulgate,
     the Septuagint and the moderns have delusions or punishments.

   **Left out** (recommended, with their Apply lines or reasons in `notes.md`): 65:11 *Gad*/*Mēnī* (names; Castellio
   glosses them), 40:3 (the voice *in sōlitūdine*, a construal shared with the Septuagint, the Vulgate and the edition's
   own Matt 3:3), 4:2, 5:17, 9:1, 9:6, 14:12, 31:8, 44:28, 45:7, 52:15, 53:8–9, 53:11, 66:3; Castellio's two admissions,
   27:7 *Hōs duōs versūs nōn intellegō* and 58:9 *Hoc nōn intellegō*, have no note, as Eccl 12:6.
3. **Four readings of the printed text corrected** (`isa-orig-fixes.md`, applied to `text/orig/ISA.usfm`): long *ſ* read
   as *f* in phase 1, each seen on the page: 10:14 *stridente*, 27:8 *deserendo*, 33:14 *sontes*, 42:22 *adserente*. A
   sweep of every other *f*-word found no more.
4. **Four words where 1738 differs from 1573** (`isa1-66-draft-fixes.md` §5): the edition follows 1573, with 1750 and
   (at three) 1554: **3:12** *infāmēs* (1738 *infantes*, which matches the Hebrew's "children": a real choice of sense,
   but Castellio's own editions print *infames*), **19:4** *dūrōrum dominōrum* (1738 *duorum*), **47:9** *Atquī*,
   **49:23** *dēmissō*. The printed text keeps 1738's words.
5. **A spelling the sense needs** (§6): **58:4** *ad pugnīs impiē cædendum*, "to strike with the fists" (*caedō*); 1738
   and 1573 print *cedendum*, the period's *ce-* for *cae-*, which reads as *cēdō* "yield". Changed for this verse only.
6. **Names in one form** (§1 item 33, §7): the prophet **Ēsāiās** (1738 *Esaias*; the draft had turned the *i* into
   *j*), as the settled 2 Kings and the New Testament; **37:38** *Ēsaraddōn*, **37:12** *Charram*, **37:38** *Nisrōchī*,
   **7:1–9:11** *Phaca* and *Razīn*, **20:1** *Azōtum* and *Tartān*, as the settled 2 Kings and the other books, where
   Castellio's Isaiah (in 1573 too) spells them otherwise. 39:1 *Merōdacus* is kept (the Hebrew of Isaiah differs from
   Kings').
7. **Slips of the draft and of 1738** (§1, 37 items, under decision 30's standing rule): among them 49:7 *sui* (1738
   *suis*), 61:10 *suo*, the draft's u/v at 1:4 *dēseruērunt*, 22:24 *pelvibus*, 44:16 *incaluit*, 48:19 *alvī*, and 16:5
   *jūsque*.
8. **Spelling rules added** (`data/rules/orthography.tsv`, 25 rows, decision 30's standing rule, each beside approved
   rows of the same kind): *ad-* + *p*/*sp* assimilated where the settled text has only the assimilated form (*appetītis*,
   *appropinquet*, *appōnentur*, *appellet*, *appārēbuntque*, *approbem*, *asperget* …), *-mpt-* (*redēmptī*,
   *perēmptus*, *contemptam*), *intelleg-* (*intellegendæ*, *intellegentiæ*), *temptātūrum*, *septentriōn-*,
   *bracchiālia*, *litterārum*. *adf-*, *adl-* and *adsc-* stay as the settled books keep them.
9. **For Nathan (not decided): six settled slips** found on the way, proposed in `edition-fixes.md` items 463–468: 2 Kgs
   19:28 and 19:33 *eādem* (the ablative with *viā*, as Isaiah 37:29, 37:34), Job 29:3, 33:30, 37:3 *conlūstr-*
   (*lūstrō*, as Isa 42:6), and 1 Kgs 4:22 *vīctus* "food" (as Isa 55:2). **Accepted** (Nathan, 2026-12-07: "Yes, apply them"); applied.
10. **For Nathan (not decided): the printed text's footnotes.** 1738 prints 183 lettered footnotes on Isaiah; nearly all
    stand in 1573's margin with the same letter, and 1554's margins carry them too, so they are Castellio's. Its 36
    asterisks without a note are the calls of Castellio's 1554 annotations (*IN ESAIAM*), which 1573 prints under the
    chapters and 1738 omits. The edition does not print them (decision 67), except as the notes above draw on them.
    Three footnote calls placed by 1573 (10:17 *e)* on *virgulta*; 65:12 *a)* on *numerābō*; 66:12 *i)* on *ad latus*);
    828 *l)* reads in 1573 *Senacheribi exercitus.* (1738's own words cut by the scan); 858 *d)* begins *copiam*, 1554's
    word at 47:9 (*tantam copiam*). For the transcription when it is next opened; nothing in `text/orig/` changes.

## The layout calls (the readers', checked by the proofreaders)

- **Quotation**: God's words in the oracles unquoted (*sīc ait Jōva*, *inquit Jōva*); narrative scenes quoted as the
  settled narrative books (6:8–13, 7:3–16, 20:2–4, 36–39 as 2 Kings 18–20, with 36:4–10's message to Hezekiah nested
  in Rabshakeh's speech, since Isaiah's Latin addresses him directly where 2 Kgs 18:19 reports it); words after a verb
  of saying quoted (14:24–25 and 62:8–9 God's oath); the people's words (*dīcitis*, *dīcent*) quoted. 57:19 *Pāx pāx …,
  inquit Jōva* unquoted, as the formula oracles; 63:1–6 the warrior's answers quoted, the watcher's questions not (as
  the BSB). 1738's stops kept where 2 Kings differs over the same Latin (36:9, 36:16, 36:17, 36:20); full stops from
  1573 where 1738's comma joins sentences (1:4, 33:15, 36:6, 36:15, 52:9, 54:6, 54:17, 57:15, 59:15).
- **Capitals**: 6:3's cry in capitals as 1738 and 1573 (*GLŌRIĀ*); *Augustus* capital as God's title, *augustō Jōvā*
  (10:20) and *sānctī* (1:4, 5:19, 5:24) lower case as adjectives, as the settled *augustum Deum*; 14:12 *lūcifer*
  lower case (the morning star, not a name); the new names of 60:14, 60:18, 62:4, 62:12 lower case as printed.

## Done on the way (no decision needed)

- **The title**: `\h Ēsāiās`, `\toc1 Vātēs Ēsāiās`, `\toc2 Ēsāiās`, `\mt2 Vātēs` above `\mt1 Ēsāiās`, as leaf 819 prints
  *VATES.* / *ESAIAS.* (the printed text's `\mt2 VATES.` / `\mt1 ESAIAS.`), the order as Matthew's `\mt2` above `\mt1`.
- The parallel numbering checked first (`data/versification/vulgate.map.tsv`, `lxx.map.tsv`, row `Isa`; `STATUS.md`).
- `docs/editions.md`, Isaiah: the oracle headings 1573 lacks; 1573's margins and annotations, and 1554's *IN ESAIAM*
  (canvases 842–846, about 36 annotations, the same as 1573's under the chapters); the words the verse readers found.

## The proofreaders (p1–p4, every verse)

Every word of the preview against 1738: each difference is an approved rule or a listed fix; no omission. Their finds,
applied: 1 layout row (5:24 *sānctī* lower case, as 1:4 and 5:19) and 61 forms rows, among them meanings the preview
had wrong: 12:6 and 54:1 *ovā* "rejoice" (not *ōva* "eggs"), 30:21 *“Hæc via est”*, 33:11 *pariētis* "you will bring
forth", 26:20 *latē* "hide", 25:5 and 25:11 *fastum* "pride", 55:2 and 65:25 *vīctus* "food", 60:20 *lūna occidet*
"sets", 37:29 and 37:34 *eādem* (*viā*), 37:30 and 56:7, 66:16 where a reader's row had marked both copies of a word;
names to the settled macrons (*Nabō*, *Dībōn*, *Mēdabā*, *Arphād*, *Elamīta*, *Cēdaris*, *Baladān* …); and the draft
fixes, names and rules of points 6–8. 55:11 1738's stray capital *In verbo* is set *in* (r10). Left as printed: 33:23
*mālum … suam* (1573's OCR garbled there), 3:24 *fœtor* (the settled *fētor* once beside *fœtet*), 16:9 *Jazērēnsī*
(the settled *Jazeraēnsis* once). Marked by analogy, no lexicon answer: 29:9 *admīrābundī*, 30:13 *prōtumente*, 65:11
*Menī* (the lexicon's *Mēnī* is the Egyptian king).
