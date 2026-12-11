# Tobit 1–14, phase 2: the edition

*2026-12-10. Decision 85's phase 2 (PLAN.md §4) for the first book of the Apocrypha, after phase 1's approval 2026-12-09
(`tob1-14-transcription.md`, decision 90). Gate 2: the book settled → `text/TOB.usfm`. The work: `tob1-14-phase2/` (`STATUS.md` every
decision and call; `maps.md`; `BRIEF.md` and the verse readers' `r1.md`–`r3.md`; `notes-brief.md`, `notes.md`; `PROOF.md`, `p1.md`;
`merge.py`, `TOB.draft.usfm` the draft as settled), `tob1-14-draft-fixes.md`, `tob-orig-fixes.md`. **Settled 2026-12-10 on Nathan's
"Yes, settle it"** → `text/TOB.usfm`, the five notes applied, title `\mt1 Tōbīās`; gold rebuilt, ledger `settled`; the site builds.*

## State

- **The edition** (`text/draft/TOB.preview.usfm` until settled; `data/decisions/Tob.layout.tsv` 330 rows, `Tob.forms.tsv` 264): 1738's
  own numbering (329 verses and 1:0; decision 90), prose with paragraphs by the sense and Castellio's own breaks (1738's indents, decision
  91), Tobit's hymn (13:2–23) as verse, 1:0 (*Tobæī liber …*) a `\d` heading. Speech quoted with *inquit* outside; Tobit's first-person
  narration (1:1–3:6) unquoted; the prayers prose inside their marks; 131 quotations, 6 inner, all balanced. Decision 91's punctuation
  rules applied in the same pass (no comma after a sentence-opening connective, as modern editions' *nam cum*).
- **Castellio's marks** (*G.*, *L.*, *H.*, 160 lines in 84 verses) dropped, their words kept; his **13:6 remark** taken out of the verse
  (decision 92); his **long parentheses** kept (decision 93: his preface says he set ill-fitting passages *his notis ( )*). The printed
  text (`text/orig/TOB.usfm`) keeps all three.
- **Scripture quoted by formula** (*ita dicitur:*, *his verbis:*, *tu dixisti:*, *ut est in illa sententia:*) marked `\qt` at 1:29, 2:6,
  2:10, 4:12, 8:8, 13:5: the first `\qt` outside the New Testament.
- **Names, one form each** (decision 88): *Tōbæus* (the father, Castellio's own name for Tobit; no source knows it, the ō as *Tōbīās*),
  *Tōbīās*, *Ragūēl*, *Raphaēl*, *Gabēl*, *Edna*, *Sara* (unmarked as the settled books; *Sarā* ablative), *Asmodæus*, *Ēsaraddōn*
  (1738 *Esarhaddon* at 1:30–31, to the settled form). *Achior*, *Nabathus*, *Acrim* unknown to every source, left unmarked.
- **Numbering maps**: the Vulgate, Brenton's Septuagint (the short Greek, which Castellio's *G.* passages follow) and the WEB mapped to
  1738's ids (`maps.md`), so the site can show them beside the Latin.
- **Proofread** (p1, all fourteen chapters): the preview's words match 1738's word for word, every difference an approved rule, a dropped
  mark, the remark, or a listed fix; 13 forms corrected (ablative *Jōvā* ×3, three repeated-word rows that needed `#N`, *introieris*,
  *mordācitātem*, *jūcundē*, *Tōbæus*, *Asmodæō*, *Achiacharō*, *sapphīriō*); the three readers' layout consistent.

## Calls made (for Nathan's later reading)

1. **The edited text** (`tob1-14-draft-fixes.md` §3–6, decision 30's standing rule): 1:0 *fuisset*, *cujusdam*; 5:23 *Nathanem*; 5:24
   *salvi*; 13:5 *beneficentia*; 14:6 *pacatiores*; 14:15 *inductus*; 1:30–31 *Esaraddon*. Kept as printed: 5:14 *si salveo* (the answer
   to *Salve*), 6:14 and 10:2 *venirent*, 14:14 *Achiacharus* (the note joins the three names).
2. **Rules added** (decision 30): *sumturi → sumpturi* (7:9, as the other *-mpt-* rows); phrase *enim vero → enimvero* (3:3; every
   settled book prints *Enimvērō*, 30×). Exceptions: *mē cum* kept apart at 1:23 and 3:13 (`data/rules/exceptions.tsv`, as Num 25:12).
3. **The readers' calls** (`tob1-14-phase2/STATUS.md`, all accepted): the charge 4:4–25 one quotation in five paragraphs; a `\p` inside
   2:17 (as Dan 3:23); 7:11's indent kept inside Castellio's parenthesis; 7:2 `?` → `!`; 13:19–20 `!`; two stops added (11:10, 12:13).
4. **Five notes** (`tob1-14-phase2/notes.md`, accepted by Nathan, decision 93): 1:0 the head note on his marks and parentheses (from his
   own preface in 1554 and 1573), 13:6 his remark, 3:7 *Sara*/*Zara* (his margin), 4:19 his annotation on the graves, 14:14 *Aquicar* =
   *Achior* = *Achiacharus*. Left out near the bar: 10:17–19 (Raguel speaks the Greek's Edna's farewell), 6:5 and 8:2 (the fish's heart
   without the liver), the ages in 14, 12:14, 4:17, 12:8, 2:11, footnote *c)*; the passages only Castellio has (his Hebrew source), which
   the head note covers.
5. **Edition history** (`docs/editions.md`, Tobit sections): 1554 and 1573 print an *In Tobiam præfātiō interpretis* that 1738 leaves out;
   1738's two bare asterisks (2:11, 4:19) are the calls of his two annotations; 1573 numbers the verses as 1738 does where checked; 3 Esdras
   stands before Tobit in 1554, 1573 and 1738 alike (decision 93).

## For Nathan

1. **Settle Tobit** (the five notes applied, title `\mt1 Tōbīās`, `\h`/`\toc` *Tōbīās*; gold rebuilt; the draft and preview removed;
   ledger `settled`)? **Recommended.**
2. **Castellio's preface to Tobit** (*In Tobiam præfātiō interpretis*, 1554 and 1573): print it in the edition (before the book, as an
   introduction in Latin), or leave it to the front matter's account of his method? **Recommended: leave it to the front matter for now**
   and decide with the other prefaces and *Admonitiones* when the Apocrypha section is assembled; the head note already gives its substance.

**Decision:** settle (Nathan, 2026-12-10: "Yes, settle it"); item 2 as recommended (the preface left to the front matter for now).
On settling, the printed text's 1:0 was set as `\d` (`tob-orig-fixes.md`, the marker only), as the build requires.
