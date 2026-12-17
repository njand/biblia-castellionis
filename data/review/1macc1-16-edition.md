# 1 Maccabees, phase 2: the edition

*2026-12-17. Decision 85's phase 2 (PLAN.md §4), after phase 1's approval (`1macc1-16-transcription.md`, decision 133). Gate 2:
the book settled → `text/1MA.usfm`. The work: `1macc1-16-phase2/` (`STATUS.md` every call; `MAPS-BRIEF.md`, `maps.md`;
`BRIEF.md`, `r1.md`–`r5.md`; `notes-brief.md`, `notes.md`; `PROOF.md`, `p1.md`, `p2.md`; `merge.py`, `claude-layout.tsv`,
`names-forms.tsv`), `1macc1-16-draft-fixes.md` (fixes 1–24, applied).*

## State

- **The edition** (`text/draft/1MA.preview.usfm` until settled; `data/decisions/1Macc.layout.tsv` 928 rows, `1Macc.forms.tsv` 435):
  1738's own numbering (decision 90; 928 verses). **Prose** throughout, as 1738 and the WEB set it: Castellio reports the lament for
  Judas (9:21) and writes the praise of Simon (14:4–15) as one chain of relative and *ut* clauses, so neither is set as verse.
  176 paragraphs: 1738's 27 indents, mostly the WEB's breaks, a change of speaker (9:9, 9:10, 13:7, 15:33), and breaks inside
  long passages to keep them under about 250 words (8:12, 14:35).
  - **Quoted**: speech given in the first person; the psalm at 7:17; the letters and decrees. **A letter of more than three or
    four verses is a paragraph of its own after its frame** (Claude's ruling of 2026-12-17, as the settled Ezra 4:11–22): the
    Romans' decree 8:23–32 (reopened at 8:31), Demetrius's letter 10:25–45 (paragraphs inside it at 10:34, 10:36, 10:38, each
    reopening with “), 11:30–37 (the copy to Lasthenes, 11:32–37, nested in ‘…’), 12:6–18, 13:36–40, 14:20–23, the decree for
    Simon 14:27–45 (closed at 14:45 as the WEB; 14:46–47 narration), 15:2–9, 15:16–21. Short ones stay in their frame's paragraph
    (5:10–13, 10:18–20, 10:52–54, 10:70–73, 12:20–23). A frame's full stop before its letter becomes a colon.
  - **Unquoted**: speech reported in the accusative and infinitive or with *ut* (oaths, messages, 1:42–52's decree, 11:9–10,
    11:42–43), where the Vulgate and the WEB quote.
  - **Senders' headings** in capitals as 1738 prints them (10:18 *RĒX ALEXANDER*, 10:25 the whole salutation, 11:30, 11:32 *RĒX*
    alone, 13:36), as the settled Esther's *RĒX MAGNUS ARTAXERXĒS*; 8:23's *QVOD*, the decree's opening word, set *Quod* (p2 would
    set all in ordinary case: question 5).
  - **Commas**: a participle phrase before its subject is closed by the comma, none standing between the subject and its verb
    (*Inde profectus, Jonathān exercitum … mōvit*), as the audited 2 Chr 13:19 and 1 Sam 16:21: 14 verses brought into line.
- **Castellio's eleven footnotes** (1738's *a)*, *b)* …) are all his own margins, at the same words in 1554 and 1573 (`notes.md` §H;
  1738 drops a twelfth, 9:62 *Bethalaga vocat Iosephus*). Kept in the read lines and the printed text's sources, not in the edited
  text; five become notes (below). No *G.*/*L.*/*H.* marks in the book.
- **Numbering maps** (`maps.md`): the Vulgate, Brenton and the WEB mapped to 1738's ids (`vulgate.map.tsv`, `lxx.map.tsv`,
  `web.map.tsv`, all monotonic). Each source drops only the wrath sentence (Vulgate 1:67, Greek and WEB 1:64). 1738 verses with no
  source verse of their own: 1:32, 4:15, 4:24, 5:69, 6:46, 11:12, 11:67, 11:70, 15:12, 16:12 (and 1:4, 1:47, 1:52, 12:54, 13:53 for
  Brenton and the WEB): all forced, the source verse holding them beginning in the verse before, except 11:12 and 15:12 (below).
- **Proofread** (p1 chapters 1–8, p2 9–16, every verse): every word difference from 1738 an approved rule or a listed fix; each
  chapter's first word checked; 35 forms rows and 8 layout rows; the names scanned across the book (no person or place marked two
  ways). `propose`'s quotation check flags 10:25, a false alarm: the paragraph inside 10:25 is counted as 10:26's (checked).
- **Title** (to set on settling): `\mt1 Māchabæōrum` / `\mt2 Liber Prior`, as Samuel, Kings and Chronicles (`\h Māchabæōrum I`,
  `\toc1 Māchabæōrum Liber Prior`, `\toc2 Māchabæōrum I`; the preview has `Machabaeorum liber 1`). Gaffiot *Māchăbæī*; the text's
  six *Māchabæus* marked the same (`names-forms.tsv`). 1554 heads it *LIBER PRIMVS*, 1738 *MACHABAEORVM LIBER I.* (question 3).

## Calls made (for Nathan's later reading)

1. **Draft fixes** (`1macc1-16-draft-fixes.md`, 24, each checked against the read lines and 1750, applied to `text/draft/1MA.usfm`):
   misprints (*adpetebet*, *ab ei*, *inquinnt*, *ugna*, *fugerun*, *dolorc*, *consalu arunt*, *v* for *ut*, *elocare*,
   *empestate*, *dexreram*, *adfigerentnr*, *ad cum*, *idue*, *suppellectile*, *occupavit.Deinde*); words split at a line end
   (*con venit*, *re ferre*); 2:1 *Matthathias* → *Mattathias* (the book's form everywhere else; 1750); 7:41 *Sennacheribo* →
   *Senacheribo* (the settled single n, as 4 Esdras 7:40); the draft's own u/v and i/j slips (*deserverant*, *detraxerintue*,
   *Ionathanenses* ×3, *Ionathanemque*, *transiordaninae*, *Iambris*, *Iambrinos*).
2. **Rules** (decision 30 under decisions 37, 42, 89): ten rows, siblings of approved ones: *appellārī*, *appetēns*, *appetere*,
   *appetēbat*, *appositīciōrum*, *approbantēs*, *appropinquāret*, *cōnsūmpserant*, *bēluīs*, *bēluās*. Not rules: 3:23 *irruit*
   stays (the classical survey assimilates the stem *irrui-*, 108 : 19); 5:19 *prælio* as printed (the settled books keep
   *prælium* five times beside *prœlium*).
3. **Forms** (readers and proofreaders): mostly first-declension ablatives and fourth-declension genitives (*exercitūs*) the
   preview missed; perfects it took for presents (*vēnit*, *convēnit*); words it chose wrongly (*pārēret*, *victum*, *regiō*,
   *ūtī*, *excīderet*, *coīrent*, *palūs*); the adverb *hīc*; *Nīcānoris* (Gaffiot *-ŏris*). Names marked from the Greek's long
   vowels where no dictionary has them (decision 52): *Mōdīnum*, *Jōaribō*, *Gennēsaram*, *Asōrem*.
4. **Names kept as printed** (1738 and 1750 agree; Castellio following his source at each place, not the printer): 7:45 *Gasera*,
   9:52 *Gazara* and 13:43–16:19 *Gaza* (all Gezer; the last after the Vulgate's 13:43 *Gazam*); 2:1 *Joaribo* and 14:29 *Jaribi*
   (the Vulgate's two forms); 5:15 *Ptolemāiēnsēs* and 12:48 *Ptolemāēnsēs*; 8:8 *Myliada* (question 1).
5. **Maps**: 15:11–12 Castellio's order reverses the sources' (his 11 is their 12, his 12 the second half of their 11); kept
   monotonic, his 12 without a source verse. 11:12 (*Ita patefactæ sunt eorum inimicitiæ*) is the tail of the sources' 11, so his
   11:12 has none either.
6. **Edition history** (`docs/editions.md`, "1 Maccabees in 1738" and "1 Maccabees in 1554 and 1573"): 1554 and 1573 set
   Castellio's history from Josephus (Ezra to the Maccabees) before this book, with a second part after 2 Maccabees, which 1738
   leaves out; all eleven footnotes his; 8:8 his correction from Livy, in every printing; 1573 begins 3:50 at *Quid his faciemus*
   (1738 at *conquerebantur*; decision 90 keeps 1738's). From the MDZ hOCR; no page image of 1554 or 1573 seen.

## For Nathan

1. **Seven notes** (`1macc1-16-phase2/notes.md`, 7 Apply lines ok against the preview):
   (1) a head note at 1:1: his *Admonitio* names the Maccabees among the books he translated from the Greek; his history from
   Josephus stood before this book in 1554 and 1573, not to be taken as Scripture in his words; (2) 8:8 *Lycāoniam, Myliada,
   Lȳdiam*: his correction of the Greek's and the Vulgate's *India and Media*, from Livy 38.39, his margin quoted; (3) 10:30
   *Trānsjordānīnæ*, the word he added from Josephus (his margin), against his own 10:38 and 11:34; (4) 12:50, his margin:
   Jonathan not yet dead (killed at 13:23); (5) 13:54, his margin: this John is Hyrcanus; (6) 8:5 his gloss *Citiōrum* =
   *Macedonum*; (7) 1:64, the sentence on the wrath that the Greek and the Vulgate end the chapter with, not in his text in 1554,
   1573 or 1738. **Recommended: accept all seven** (6 the weakest; the head note with both sentences).
2. **2:65 *Simeōn*** → ***Simōn***: Mattathias names his son *Simeōn* here only (1738 and 1750; the Greek Συμεών, the Vulgate
   *Simon*); *Simōn* in 62 other places. Decision 88 (one form per person), as 4 Esdras 7:40 *Senacheribī* on your approval:
   **Apply:** `1Macc.2.65` la: `Ecce Simeōn, frāter` → `Ecce Simōn, frāter`
   **Recommended: accept.**
3. **The title**: `\mt2 Liber Prior` as Samuel, Kings and Chronicles, or *Liber Prīmus* as 1554 and 1738 (*LIBER I.*)?
   **Recommended: *Prior*** (two books). And *Māchabæōrum* with Gaffiot's long a (the text marked the same). **Recommended.**
4. **8:8 *Myliada***: keep his spelling (Livy's *Milyada* with two letters swapped, the same in every printing), the note giving
   Livy's form. **Recommended: keep.**
5. **The senders' headings**: in capitals as printed (above; Esther's way), or in ordinary case as p2 recommends (1738 is not
   consistent: 11:32 capitalises *REX* only, and 12:6, 12:20, 14:20, 15:2, 15:16 are in ordinary case)? Either way only the case
   changes, in five layout rows. **Recommended: as printed**, matching the settled Esther.
6. **Settle** (notes applied, 2:65 and the title as decided; gold rebuilt; the draft and preview removed; ledger `settled`; a site
   build)? **Recommended.**

**Decision:** Nathan, 2026-12-17: "Yes, as recommended". All seven notes accepted (the head note with both sentences); 2:65 *Simōn* applied; the title `\mt1 Māchabæōrum` / `\mt2 Liber Prior`; 8:8 *Myliada* kept; the senders' headings in capitals as printed; the book settled → `text/1MA.usfm` (decision 134).
