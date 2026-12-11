# Judith 1–16, phase 2: the edition

*2026-12-11. Decision 85's phase 2 (PLAN.md §4) for the third book of the Apocrypha in Castellio's order (decision 93), after phase 1's
approval 2026-12-11 (`jdt1-16-transcription.md`, decision 90). Gate 2: the book settled → `text/JDT.usfm`. The work: `jdt1-16-phase2/`
(`STATUS.md` every call; `MAPS-BRIEF.md`, `maps.md`; `BRIEF.md` and the verse readers' `r1.md`–`r4.md`; `notes-brief.md`, `notes.md`;
`PROOF.md`, `p1.md`; `merge.py`), `jdt1-16-draft-fixes.md` (§1–5), `jdt-orig-fixes.md`, `settled-slips-jdt-proof.md`.*

## State

- **The edition** (`text/draft/JDT.preview.usfm` until settled; `data/decisions/Jdt.layout.tsv` 344 rows, `Jdt.forms.tsv` 297): 1738's
  own numbering (344 verses; decision 90, not versified), prose with paragraphs by the sense (1738 has no indents but the chapter
  openings and one at 6:14, moved a sentence on), **Judith's song (16:1–18) as verse** in six stanzas, though 1738 prints it as prose.
  Speech quoted with *inquit* outside, a paragraph inside a speech reopening “, the king's charge 2:5–8 nested as the settled edicts,
  the prayers (9, 13:5–6) prose inside their marks; 73 quotations, 2 inner, balanced. Decision 91's punctuation rules applied.
- **Castellio's *L.* … *G.* marks** (241, in 103 verses) dropped, their words kept (draft fixes §1), as Tobit's decision 92; the printed
  text keeps them; the head note explains them.
- **Names**, one form each (decision 88): *Jūditha*, *Olofernēs* (1738's spelling, no H), *Achior*, *Bagōās*, *Betulia* (bare; 6:14's
  one *Bethuliam* made *Betuliam*), *Oloferniānī*, *Nabūchodonosor*; Castellio's own forms kept where they differ from the settled
  books (*Gothoniēlis*, a Simeonite's father, not the judge Othniel; *Nathaniēlem*; *Dōthaim*; *Esdrēlōnis*/*Esdraēlōnem* as printed).
- **Numbering maps**: the Vulgate (112 rows; one verse, 8:14, with no counterpart; four crossings), Brenton's Septuagint and the WEB
  (92 each) mapped to 1738's ids (`maps.md`), so the site can show them beside the Latin.
- **Proofread** (p1, all sixteen chapters): every word difference from 1738 an approved rule or a listed fix; no mark left; 46 forms
  rows (*Olofernēs* made one form, *hōc*/*hīc*, perfect subjunctives *-erīs*, fourth-declension genitives, cases, quantities); no layout
  fault; the four readers' conventions agree. Over 200 preview macrons corrected in all.

## Calls made (for Nathan's later reading)

1. **The edited text** (`jdt1-16-draft-fixes.md` §2–5, decision 30's standing rule): 1:15 *convivia* (1738 *cõuiuia*); 7:23 *clade*
   (1738 *cla de*); 6:14 *Betuliam*; 10:9 *voce* (*voee*); 12:19 *clarissimus* (*clarissimis*); 15:5 *juberentque, ut*; 16:23
   *manumisit* (*manumifit*); and *siluerunt* (7:28), *deseruerit* (13:12), which the draft's u/v rule had broken. Kept as printed:
   3:1 *Surios* (1750 the same; the Greek's Sur), 4:15 *infulis* (the Greek's turbans), 14:10 *infidentium*.
2. **The printed text** (`jdt-orig-fixes.md`): 16:1 *Ordimini*, which `ocrdraft.drop_capital` had split as the interjection *O*; the code
   now keeps a word whose first two letters cannot begin a Latin word (tests pass).
3. **Rules added** (decision 30): *adparebant*, *adscensibus*, *adpareret*, *contemtorem*, *emtitii*, *tentaverit(is)*,
   *contemsissent*, *negligas*, *adgregatus*, each as the approved rows of its pattern. The plural perfect subjunctive *-erītis* left
   as the preview has it (the settled books are mixed; four proofreader rows dropped).
4. **The readers' calls** (`STATUS.md`): Judith's silent prayer 13:5–6 quoted; 10:19 `?` after *pugnemus* (the Greek and the Vulgate);
   *ititābō*, *ititābat*, *redimīvit*, *dīversābātur* (unknown to every source) marked by their conjugations.
5. **Edition history** (`docs/editions.md`, "Judith in 1738", "Judith in 1554 and 1573"): 1738's six footnotes are Castellio's own
   margins in 1554 and 1573; no annotations or preface on Judith; 1573 prints an *Argumentum in Iuditham* that 1738 omits; 1573 numbers
   as 1738 where checked. From MDZ's OCR, no page image seen.

## For Nathan

1. **Castellio's marks dropped, one head note** (as Tobit's decision 92)? **Recommended.**
2. **Two notes** (`jdt1-16-phase2/notes.md`): 1:1 the head note (his *Ad lectores admonitio*: Judith among the books not extant in
   Hebrew, translated from the Greek, with what the Latin has more marked *L.*); 7:17 *Mōabītæ* for the Greek's Ammonites, his own
   change, with his margin's reason. **Recommended: accept both.** Left out near the bar: 7:2's numbers and his margin (*L. viginti. G.
   viginti duo.*, whose "G." 22,000 is the Vulgate's figure, not Brenton's 12,000), 14:15's mice, 16:19, 8:1's genealogy, Achior's
   circumcision, the famous scenes (no departure from the Greek or the Vulgate). **Recommended: no note at 7:2.**
3. **1573's *Argumentum in Iuditham***: **recommended: leave it to the front matter for now**, as Tobit's preface and 3 Esdras's
   *Argumentum*.
4. **Four slips in settled books** (`settled-slips-jdt-proof.md`): 2 Kings 25:30 and Jeremiah 52:34 *penū*; Isaiah 5:24
   *contempserint*; Ezekiel 16:31 *neglegendō*. **Recommended: accept.**
5. **Settle Judith** (the notes applied, title `\mt1 Jūditha`, `\h`/`\toc` *Jūditha*; gold rebuilt; the draft and preview removed;
   ledger `settled`)? **Recommended.**

**Decision:** all five items as recommended (Nathan, 2026-12-11: "Yes, as recommended"): the marks dropped with one head note,
the two notes accepted (no note at 7:2), the *Argumentum* left to the front matter, the four settled slips corrected, the book
settled → `text/JDT.usfm`.
