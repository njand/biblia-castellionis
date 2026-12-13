# Sirach 0–51, phase 2: the edition

*2026-12-13. Decision 85's phase 2 (PLAN.md §4) for the fifth book of the Apocrypha in Castellio's order (decision 93), after phase 1's
approval 2026-12-13 (`sir1-51-transcription.md`, decision 107). Gate 2: the book settled → `text/SIR.usfm`. The work:
`sir1-51-phase2/` (`STATUS.md` every call; `MAPS-BRIEF.md`, `maps.md`; `BRIEF.md` and the verse readers' `r1.md`–`r8.md`;
`notes-brief.md`, `notes.md`; `PROOF.md`, `p1.md`, `p2.md`; `final-forms.tsv`; `merge.py`), `sir1-51-draft-fixes.md` (§1–7),
`sir-orig-fixes.md`.*

## State

- **The edition** (`text/draft/SIR.preview.usfm` until settled; `data/decisions/Sir.layout.tsv` 1,570 rows, `Sir.forms.tsv` 490):
  1738's own numbering (1,570 verses; decision 90, not versified). The translator's preface is chapter 0 (verses 1–9, prose in three
  paragraphs, 0:1, 0:5, 0:8); chapters 1–51 are **set as verse on the WEB's lines** (1,502 `\q1`, 1,956 `\q2`, 217 stanza breaks), the
  Latin's own clauses where they fall otherwise; 24:0 *Sapientiæ laudātiō.* and 51:0 *Jōsuæ Sīrachī fīliī precātiō.* are `\d`
  headings. Quoted: Wisdom's speech (24:5–31, framed by *ita dīcēns:*; 24:41–47, Castellio's *(sapientia)* naming her), the hymn
  39:19–36 (framed by 39:18 *dīcētis:*), 11:25–26, 13:8, 13:29, 16:15–16, 29:33–34, 37:1, 51:27–28; Sirach's own teaching and his
  prayers (36:1–18, 51) unquoted. “ reopens after a stanza break inside a quotation.
- **Castellio's *L.* … *G.* marks** (511: 507 by script, four printed with a comma) dropped, their words kept (draft fixes §1, §3), as
  decision 92; the printed text keeps them; the head note explains them.
- **Numbering maps** (`maps.md`): the Vulgate (151 rows), Brenton's Septuagint (233; chapters 30–36 in the Greek's order) and the WEB
  (232, replacing its KJV placeholder), mapped to 1738's ids; the WEB's rows corrected at 8:4–6, 11:14, 13:19–29 and 29:22 after the
  verse readers found them a verse late.
- **Proofread** (p1 0–25, p2 26–51): every word difference from 1738 an approved rule or a listed fix; no mark left; 115 forms rows
  (the *nē* + *-erīs* rule, future passives *-ēris*, fourth-declension *-ūs*, ablatives, *īdem*, wrong words). 490 forms rows in
  all (macrons and case decided in context), by the readers, the proofreaders and Claude.
- **Title** (to set on settling, as Ecclesiastes' *Ecclēsiastēs* / *hoc est, Cōntiōnātor*): `\mt1 Ecclēsiasticus`, `\mt2 sīve Sapientia
  Jōsuæ Sīrachī fīliī`, `\h`/`\toc2` *Ecclēsiasticus*, `\toc1` *Ecclēsiasticus, sīve Sapientia Jōsuæ Sīrachī fīliī*; `\ms Interpretis
  Græcī Præfātiō` above chapter 0 (1738: *ECCLESIASTICVS, SIVE SAPIENTIA IOSVAE SIRACHI FILII.*, *INTERPRETIS GRAECI PRAEFATIO.*).
  The builds must learn to show chapter 0 (decision 107; phase 3).

## Calls made (for Nathan's later reading)

1. **The edited text** (`sir1-51-draft-fixes.md` §2–7, under "Approved for now"):
   - misprints: 5:4 *sinet*, 11:7 *Priusquam*, 13:11 *stultitiam*, 14:21 *ejus*, 19:12 *stulti*, 24:27 *omnes*, 24:29 *sitiant*, 27:5
     *cribro*, 38:38 *tribunalibus*, 50:1 *Simon*, 27:20 *recepturus*, 4:22 *permittet* (1750, the Greek's future); words split or
     joined: 3:23, 15:1, 15:11, 16:1, 18:9, 28:3 *Homōne*, 47:27 *semine*; u/v and i/j slips of the draft: 0:8 *Euergetæ*, 7:30
     *dēseruerīs*, 24:42, 27:29, 37:5, 41:15, 48:25 *Ēsāiās*;
   - **5:7 *in nocentes* kept** (upon the guilty, the Greek ἐπὶ ἁμαρτωλούς; §2's *innocentes* was wrong and undone);
   - **long ſ read as f**, seen on 1738's page by Claude: 29:15 *adseret* (1554, 1573 *aſſeret*, it will set you free), 28:28 *serās*
     (bolts beside doors), 36:27 *trānssilientī* (1738's double *s* kept);
   - **17:30 *dēficit* in Castellio's place**: 1738's order does not construe; 1554 and 1573 have *atquī hæc quoque dēficit, nēdum ut
     nēquiter cōgitāns carō et sanguis nōn refellātur*, as the Greek. The printed text keeps 1738's order (decision 58).
   - Kept as printed: 1:11 *Hāc* (the ablative), 50:28 *montis* (1573; 1750 *montibus*), 10:16 *dēturpat*, 12:17 *ibi*, 40:5 *nocturnus*,
     41:13 *nōminis*.
2. **Rules** (decision 30's standing rule, under approved decisions 37, 42, 51, 89): *temptābit*, *intellegentis*, *contemptim*,
   *ēmptiōnem*, *redēmptiōnēs*, *causābitur*, *aspexerit*, *tē ipsō*, *accubāns*, *accumbe*, *accumbitō*, *neglege*, *neglegitō*,
   *apparātus*, *promptū*. **One approved rule narrowed**: *dexteri → dextri* was a stem rule and also shortened *dexteritāte* (49:3) to
   *dextritāte*; it is now two word rows, *dexteri*, *dexteris*, which is what its note (*dextrī, dextrīs*) said. No settled book used
   the word. **Code**: `macronize.JV_KEEP_NAMES` keeps *Euergetae* (Εὐεργέτης) from the u/v rule, with a test.
3. **The *nē* + *-erīs* rule** (p1, p2): the perfect subjunctive *-erīs* after *nē*/*nēve*/*numquam*, the future perfect *-eris* after
   *sī*, as the settled books mark them (12 of 14 and 48 of 52 in p2's count; 33 : 5 in p1's).
4. **The readers' calls** (`STATUS.md`): 38:37–38 Castellio's bracket taken out (1554 prints two critical brackets there, which 1738
   merged; the words are needed in the *nec* series); 50:31–32 its bracket kept as printed (the longer Greek doxology), *Etiam atque
   etiam.* on its own line with a capital, as 1554 and 1573 set it; 42:1–2 the colon moved after *peccāveris* (Greek περὶ τούτων);
   49:13–15 and 48:4–10 one question each; 50:5–13 one exclamation; `?` → `!` for *quam*/*quantus* exclamations (46:3, 47:16, 48:4);
   39:20 *Quid hoc? Quōrsum hoc?* as 39:25 (1738 punctuates the two differently); 44:24 *ĭdem* neuter (the same oath), the masculine
   *īdem* elsewhere; personified *sapientia* lower case throughout, as 1738, Proverbs and Wisdom; *cherubōrum* lower case (49:10);
   41:6 *Dītem*.
5. **Edition history** (`docs/editions.md`, "Ecclesiasticus in 1554 and 1573"): 1738's 144 footnotes are Castellio's own margins
   (five checked in 1573, one in 1554); his notice on the parentheses (*non in omnibus exstant Graecis exemplaribus*) in all three; one
   annotation (15:8), which 1738 drops, keeping its asterisk; 10:9's margin *id transposuimus*; 3:5's *H.* a 1738 misprint for *G.*;
   1573 prints an *Argumentum* 1738 omits.

## For Nathan

1. **Two notes** (`sir1-51-phase2/notes.md` items 1–2): 1:1 the head note (the marks in 234 verses, his notice on the parentheses,
   the Latin order of chapters 30–36); 45:31 his own margin, that he pieced the passage together from the Greek and the Latin because
   it is badly corrupted (as Judith 7:17). **Recommended: accept both.** Left out near the bar: 24:41, 38:37–38, 50:31–32, 10:9, the
   famous places (24:5, 15:14, 17:1, 25:30, 44:1). Would you like 15:8's annotation printed as a note, in Castellio's words?
2. **The printed text** (`sir-orig-fixes.md` items 1–3): 29:15 *adseret*, 28:28 *seras*, 36:27 *transsilienti*, all long ſ read as f,
   seen on the page. **Recommended: accept** (as Isaiah's, Daniel's and Wisdom's).
3. **Names**: 48:19 *Sennacheribus* (1738) or the settled *Senacheribus* (11× in 2 Kings, 2 Chronicles, Isaiah, Tobit)? **Recommended:
   *Senacheribus*.** 44:16 *Nōē*, Castellio's Greek form, against Genesis' *Nōa*: **recommended: keep *Nōē***. *Sīrachī* takes its long
   vowels from the Greek Σειράχ only; *Oniae* (50:1) unmarked, with no source.
4. **13:8 *irrīdeat* or *inrīdeat*?** No approved rule covers *irr-*: the settled books keep *irrevoc-*, *irrequi-*, *irreligiōs-* and
   write *inrig-*, *inrog-*, *inrit-*. **Recommended: keep *irrīdeat*** until the assimilation survey takes *irrīd-*.
5. **1573's *Argumentum in Ecclesiasticum***: **recommended: leave it to the front matter for now**, as the other books'.
6. **Settle Sirach** (the notes applied, the title as above; gold rebuilt; the draft and preview removed; ledger `settled`; a site
   build, which must show chapter 0)? **Recommended.**

**Decision:** Nathan, 2026-12-13: "Yes, as recommended". Both notes accepted; `sir-orig-fixes.md` items 1–3 applied; 48:19 *Senacheribus*; *Nōē* and *irrīdeat* kept; the *Argumentum* left to the front matter; 15:8's annotation not printed (no answer asked for it); the book settled → `text/SIR.usfm` (decision 109).
