# Sirach 0–51, phase 2: status and calls (2026-12-13)

Printed text approved by Nathan 2026-12-13 ("Approve, phase 2"; decision 107), `text/orig/SIR.usfm`.

## Done

- **Draft fixes** (`../sir1-51-draft-fixes.md`, applied, 517 ok): §1 Castellio's 507 *L.*/*G.*/*H.* marks dropped, their words kept
  (decision 92 as for Tobit, Judith and Wisdom; to confirm in the edition summary); §2 eleven misprints (5:4 *sinet*, 5:7 *innocentes*,
  11:7 *Priusquam*, 13:11 *stultitiam*, 14:21 *ejus*, 19:12 *stulti*, 24:27 *omnes*, 24:29 *sitiant*, 27:5 *cribro*, 38:38
  *tribunalibus*, 50:1 *Simon*). 1:11 *Hac* kept (the ablative).
- **propose Sir 0-51** → `data/review/sir0-51-chNN.md` (52 files), `text/draft/SIR.preview.usfm` (1,570 verses; no BSB, so no
  quotation marks, verse lines or paragraphs from it). The headings 24:0 and 51:0 are still `\v 0`: the readers give them marks `d`.
- **Briefs**: `MAPS-BRIEF.md` (one maps reader), `BRIEF.md` (eight verse readers, r1–r8, about 200 verses each); `merge.py` adapted.

- **r1** (0–6): 195 layout rows, 41 forms rows; preface prose in three paragraphs (0:1, 0:5, 0:8); 1–6 verse on the WEB's lines.
  For the next draft fixes (r1.md): **undo 5:7 *innocentes* → *in nocentes*** (upon the guilty: the Greek ἐπὶ ἁμαρτωλούς, the
  Vulgate *in peccatores*; my §2 item was wrong); 4:22 *permittit* → *permittet* (1750; future beside *deseret*); 0:8 *Evergetae* →
  *Euergetae* (1738's u, Εὐεργέτης); 3:23 *curiosus.Non* spacing. r1's layout rows to be re-keyed when these are applied.

- **Maps** (`maps.md`): Vulgate 151 rows (6 unaligned, 6 crossings), Greek 233 (the 30–36 blocks in the Greek's order + 3
  crossings), WEB 232 (1 unaligned, 1 crossing; its KJV placeholder replaced); prologue: Vulgate 1:1 (prologue + *Omnis sapientia*)
  → 0:1, Brenton's lettered 1:1 rows → 0:1–9 and 1:1; 54 of 1738's verses reached by none. The reader's three open calls (the WEB's
  empty rows placed with Castellio's passage; Vulgate 1:1 at 0:1; Brenton 30:13a-b → 30:11–12) kept as made, for the edition summary.
  `notes Sir` re-run → `../sir-notes-candidates.md`. Tests pass.

- **r2** (7–12): 172 layout rows, 28 forms rows; r1's conventions kept; speech only at 11:25–26; 10:16 *deturpat* and 12:17 *ibi*
  kept (Vulgate *exhonoravit*, *illic*); 8:4 *linguis* and 8:14's double negative kept as printed; the WEB map one verse late at 8:4–6
  and 11:14 (to correct in `web.map.tsv`); a book-wide rule wanted for *-eris*/*-erīs* after *nē* (proofreader).

- **r3** (13–18): 174 layout rows, 41 forms rows; speech quoted at 13:8, 13:29, 16:15–16; 14:24's stop a comma (*Qui …, qui …, is
  perpetuo versabitur*); 17:30 hard to construe, left with Castellio's commas (worth a look on the page); WEB map a verse late at
  13:25–29.
- **Draft fixes §3** (`../sir1-51-draft-fixes.md` item 3, applied, 12 ok): 5:7 *in nocentes* restored (§2 undone), 4:22 *permittet*,
  0:8 *Euergetae*, 3:23 spacing; four marks printed *G,*/*L,* (14:26, 15:2, 15:3, 24:13) that §1 missed; four words printed tight
  (15:1, 15:11, 16:1, 18:9); whole-draft scans found no others. r1's and r3's rows re-keyed; `merge.py --partial`: no problems.

- **r4** (19–24): 206 layout rows (24:0 marks `d`), 49 forms rows; 24:5–31 Wisdom's speech quoted (framed by *ita dicens:*),
  reopened at 24:16 and 24:27; **24:41–47 quoted again as Wisdom's (*Ego vero (sapientia)*): open for Nathan in the edition summary**
  (the Greek and the WEB make Sirach the speaker; the alternative leaves it unquoted); 20:16 and 23:25–27 quoted; 19:5 *resistit*
  kept; 23:21–23 recast (colon, lower case); 19:21 *domino* lower case (a human master). For the next draft fixes: 24:42 *puluinum*
  → *pulvinum* (u/v missed).

- **r5** (25–30): 192 layout rows, 50 forms rows; speech only at 29:33–34 (one quotation over both sayings); 25:5–6 *Quam …* as
  exclamations (as 3:18); stanza breaks added at 26:23, 26:26, 29:4, 29:11. For the next draft fixes: 27:20 *rececepturus* →
  *recepturus*; 27:29 *revoluentur* → *revolventur*; 28:3 *Homo ne* → *Homone*; 25:18–20, 25:25 *quævis* (æ left by the draft);
  29:15 *adferet* (1738 and 1750) against the sense and the Greek (*auferet*): open, for the notes reader. WEB map a verse late at
  29:22. 27:30 *Inlūsiō*: the *ill-* → *inl-* rule lowered the capital (check the rule's case handling).

- **r6** (31–37): 212 layout rows, 48 forms rows; speech only at 37:1; the prayer 36:1–18 verse, unquoted (Sirach's own); breaks
  added at 34:13, 36:22; 36:18 *Dominum* capital; 36:2's two printed full stops made commas in the row. For the next draft fixes:
  37:5 *adivvat* → *adjuvat* (u/v normalization of *adiuuat*; look for other *ivv*/*vv* in the draft). 32:23 *petricosis* unknown.

- **r7** (38–43): 197 layout rows, 45 forms rows; 39:19–36 quoted (the hymn framed by 39:18 *dicetis:*), reopened at 39:26, 39:32;
  the creation hymn 42:15–43:35 verse, unquoted; **38:37–38 Castellio's bracket taken out** (it holds a needed member of the *nec*
  series; decision 101; alternative: keep it) and **42:1–2's colon moved after *peccaveris*** (Greek περὶ τούτων): both for the
  edition summary; 41:6 *Ditem* capital; 40:5 *nocturnus*, 41:13 *nominis* kept. For the next draft fixes: 41:15 *utrumuis* →
  *utrumvis*. Book-wide: *Īdēm* → *Īdem* (29:6 and 44:24 still to row; the proofreader).

- **r8** (44–51): 222 layout rows (51:0 marks `d`), 71 forms rows; names table in `r8.md` (settled forms; the kings' from 1–2 Kings).
  For the summary: 49:13–15 one question (*item Josuam* a second object of *praedicem*); 50:5–13 one exclamation; 51:27–28 quoted
  (alternative: unquoted); **50:31–32 bracket kept as printed** (in neither the Vulgate nor the Greek; the notes reader); `?` → `!` at
  46:3, 47:16, 48:4; 47:7 *Nam* capital kept; 49:10 *cheruborum* lower case; 44:24 *ĭdem* neuter (the same oath; so the book-wide
  *Īdem* fix does not take 44:24); 50:28 *montis* kept. Names to settle: 48:19 *Sennacheribus* (settled 2 Kings *Senacheribus*),
  *Sīrachī* (Greek and Wiktionary only), *Oniae* unmarked, 44:16 *Nōē* (settled Genesis *Nōa*).
- **Draft fixes §4** (item 4, applied, 12 ok): 24:42 *pulvinum*, 25:18–20, 25:25 *quaevis*, 27:20 *recepturus*, 27:29 *revolventur*,
  28:3 *Homone*, 37:5 *adjuvat*, 41:15 *utrumvis*, 47:27 *semine*, 48:25 *Esaias* (i/j normalization; no other *-ajas*); the twelve
  layout rows (r4–r8) re-keyed.
- **Rule narrowed**: `orthography.tsv` *dexteri → dextri* was a stem and also caught *dexteritās* (49:3 *dextritāte*); now two word
  rows, *dexteri*, *dexteris*, as its note (*dextrī, dextrīs*) said. First use of *dexteritas* in the Bible; for the summary.
- **WEB map corrected** (`data/versification/web.map.tsv`): 8:4–5 → 8:5, 11:14 → 11:14, 13:15 → 13:19, 13:21 → 13:25, 13:22 → 13:26,
  13:23 → 13:28 (13:24–26 → 13:30 as before), 29:17 → 29:22 (readers r2, r3, r5); checked with `parallel.aligned`.
- **merge.py --write** (1,570 layout rows, 373 forms rows) → `data/decisions/Sir.layout.tsv`, `Sir.forms.tsv`; **propose Sir 0-51**
  rerun: 1,570 verses; 24:0 and 51:0 `\d`; quotation flags (24:16, 24:27, 39:26, 39:32 reopened at stanza breaks; 39:20, 39:25 inner
  quotes) all as intended. For the proofreader: 39:20 *Quid hoc, quōrsum hoc?* against 39:25 *Quid hoc? Quōrsum hoc?* (check 1738).
- **Notes reader** launched (`notes-brief.md`) at 57% used, 1h50m before the reset.

- **Notes reader** (`notes.md`): head note at 1:1 (the marks, 234 verses; Castellio's own notice on his brackets; the Latin order of
  30–36), 45:31 Castellio's margin *i)* (1573 canvas 481); left out near the bar 24:41, 38:37–38, 50:31–32 (the longer Greek
  doxology; *Etiam atque etiam* = Amen, amen), 15:8 (his one annotation on the book, dropped by 1738), 10:9. 1738's 144 footnotes are
  Castellio's margins (five checked in 1573); 3:5 *H.* a 1738 misprint for *G.*; `docs/editions.md` "Ecclesiasticus in 1554 and 1573".
- **Draft fixes §5** (applied, 2 ok): 29:15 *adseret* (Claude saw 1738's *adſeret* on leaf 799; read line corrected; printed text by
  `../sir-orig-fixes.md`, for Nathan); 17:30 *dēficit* in 1573's place. r3, r5 rows re-keyed; merged; propose rerun.
- **Proofreaders** p1 (0–25) and p2 (26–51) launched together (`PROOF.md`) at 68% used, 1h33m before the reset (the near-reset burn).
- **p1** (0–25): 0 layout rows, 77 forms rows (32 *-erīs* after *nē* etc., as the settled books 33 : 5; 8 future passives *-ēris*;
  case, *īdem* masculine 6:17, 10:5, wrong words); *Sapientia* lower case throughout (recommended, as Wisdom and Proverbs); 24:41–47
  quoted kept. Acted on: **draft fixes §6** 7:30 *deserueris* (u/v slip; r2 row re-keyed); **0:8 *Euergetae*** kept from the u/v
  rule by `macronize.JV_KEEP_NAMES` (test added); **rule rows** *tentabit*, *intelligentis*, *contemtim* under decisions 37 and 30.
  Left for Nathan: 13:8 *irrīdeat* → *inrīdeat*? (no standing rule for *irr-*; the settled books keep *irrevoc-*, *irrequi-* and write
  *inrig-*, *inrog-*, *inrit-*).
- **p2** (26–51): 7 layout rows, 38 forms rows; 28:28 *seras* and 36:27 *transsilienti* (long ſ; Claude saw both on leaves 798 and
  805: `../sir-orig-fixes.md` items 2–3, **draft fixes §7**, read lines corrected, r5/r6 rows re-keyed); 48:4–10 one question; 50:32
  *Etiam atque etiam.* own line; 39:20 as 39:25; twelve **rule rows** under decisions 30/37/42/51/89 (*ēmptiōnem* … *promptū*);
  Claude's `final-forms.tsv` (7:30 *dēseruerīs*, 43:9 *apparātus*). Names left for Nathan (*Senacheribus*, *Nōē*).
- **merge.py --write** (1,570 layout, 490 forms), **propose** rerun; notes items 1–2 check ok against it.
- **Edition summary** `../sir1-51-edition.md` written; HUMAN.md Now item. Waiting on Nathan.

## Next

- Nathan on `../sir1-51-edition.md`; then settle (notes 1–2, title, `sir-orig-fixes.md`, gold, ledger, site build with chapter 0).

## Settled

2026-12-13: Nathan "Yes, as recommended" (decision 109). notes.md items 1–2 applied to the preview (2 ok); the title and `\ms Interpretis Græcī Præfātiō` set; 48:19 *Senacheribus* (`final-forms.tsv`); sir-orig-fixes.md items 1–3 applied to `text/orig/SIR.usfm` (3 ok); preview → `text/SIR.usfm`; draft and preview removed; gold rebuilt (1,570 verses); ledger settled; `publish.parse` taught to read a `\c 0` and the printed text's `\v 0` headings; 24:0 and 51:0 joined to their `\d` lines (as the Psalms'); tests 245 OK; site built (ecclesiasticus/0.html shows the preface).
