# Sirach 0–51: light notes

**Progress (2026-12-13):** all parts written. **§A** the head note on Castellio's *L.* … *G.* and his parentheses (1:1); **§B** one
more proposed: 45:31, his own margin on the corrupt passage; **§C** two fixes to the text, not notes (29:15 *adseret*, long ſ; 17:30
1738's transposed *deficit*), for the next draft fixes; **§D** left out near the bar; **§E** 1738's footnotes and 1554's and 1573's
apparatus; **§F** `docs/editions.md`; the check.

Phase 2 of decision 85 (PLAN.md §4), under `notes-brief.md` here, on the model of `../wis1-19-phase2/notes.md` and
`../jdt1-16-phase2/notes.md`, with decision 88's bar. Verse ids are 1738's (decisions 90, 107). The Latin quoted is
`text/draft/SIR.preview.usfm` as it stood on 2026-12-13; the Apply lines are checked against it (each old text inside one line, no marker
in it) and must be checked again if the preview is rebuilt.

**Sources read:**
- `../sir-notes-candidates.md` (only to place marks), `maps.md`, `STATUS.md`, the readers' files `r1.md`–`r8.md` (grepped: r4 on 24:41,
  r5 on 29:15, r7 on 38:37–38, r8 on 50:28), `../sir1-51-transcription.md` items 3–10, `../sir1-51-draft-fixes.md` §1, the `%` rows of
  `data/witnesses/read-1738/Sir1-51.tsv`, and the phase 1 readers' footnote placings (`../sir1-51-readers/reader-03.md`, `-04`, `-05`,
  `-14`).
- The marks counted in `text/orig/SIR.usfm` by a scratch script: *L.* 256, *G.* 254, *H.* 1 (3:5); *L.* in **234 verses**, 1:2 to 51:27
  (= the draft fixes' 507 + §3's four). Parentheses in **68 verses**.
- The Clementine Vulgate, Brenton's Greek and the WEB through `parallel.aligned(key, 'Sir')` (1738's ids) at the verses named.
- **1573** (MDZ bsb10141277): hOCR of canvases **457–487** (Ecclesiasticus 457 to 484); search API (*concinnaui*, *duabus notis*,
  *exemplaribus*, *intelligo*). **Page images seen** (IIIF crops): 473 (29:15), 466 (17:30), 477 (38:37–38).
- **1554** (MDZ bsb10196330): hOCR of canvases **396–425** (Ecclesiasticus 396 to 420) and **840–846** (the annotations). **Page images
  seen**: 410 (29:15), 414 (38:37–38), 420 (50:31–32).
- **1738** page images (archive.org, `pipeline.archive`): leaf 799 (29:15), 798 (29:6, for comparison), 787 (17:30).
- One web search and one page (freely-given.org's parallel of Sirach 50:29) for the longer Greek text of 50:29.

## A. The head note: Castellio's *L.* … *G.* and his parentheses

**Decision:** accept (Nathan, 2026-12-13: "Yes, as recommended", on `../sir1-51-edition.md`).
1. **1:1, the marks and the parentheses.** The edited text drops the 511 *L.*, *G.* and *H.* marks (`../sir1-51-draft-fixes.md` §1 and
   §3; decision 92 as for Tobit, Judith and Wisdom). Castellio says what *L.* … *G.* mean in the *Ad lectores admonitio* (quoted in
   `../jdt1-16-phase2/notes.md` §A: *exceptis Iuditha, Sapientia, Ecclesiastico, tertio Esdræ … quæ cùm in Hebræo non extent, de Græco
   transtulimus*; *Atque idem fecimus in libris de Græco translatis, si quid in Latino amplius inuenimus*): Ecclesiasticus is from the
   Greek, *L.* opens what he added from the Latin, *G.* returns to the Greek. The marks stand in **234 verses, 1:2 to 51:27**; **1554
   and 1573 print them** where looked at (1:2–10 in both, 1554 canvases 396–397, 1573 canvas 457; 17:29–30, 24:41, 29:15 in both).
   The one *H.* (3:5 *exaudietur. H. Et qui matrem*) is 1738's misprint: **1554 (canvas 397) and 1573 (canvas 458) print *G.*** there
   (§E). The printed text (*As printed*) keeps every mark as 1738 prints it.
   **The parentheses.** Castellio adds a notice of his own, printed under the title before the translator's preface in all three:
   1738 *Quæ sunt inclusa his duabus notis (.) non in omnibus exstant græcis exemplaribus. Neque tamen id vbique notauimus, præsertim
   vbi eadem latine exstant.* (a `%` row, not in the printed text); **1573** (canvas 457, hOCR) the same, with *( . )*; **1554**
   (canvas 396, hOCR) the same with *[ ]*. So the brackets mark the longer Greek text's additions (the GII verses the WEB leaves as
   empty rows and Brenton lacks: `maps.md` "For the notes search", e.g. 1:26 *Domini metus peccata depellit*, 17:5, 22:9, 26:23–31,
   50:31–32). 1554 prints them as square brackets (canvases 397–404: *[ Domini metus … arcet ]*, *[ Sexto loco mentem … ]*); 1573 as a
   parenthesis with a point, *( . … . )* (canvases 458–466), and keeps the plain parenthesis for an ordinary aside (463 *A malefico (
   fabricatur enim mala ) caueto*); 1738 sets both as plain parentheses, so the 68 verses with parentheses in the edited text hold both
   kinds, and cannot be told apart from 1738. The head note therefore gives his notice in his words, and claims no more.
   **The order of 30–36**: 1738's chapters follow the Latin order; the Greek has the two blocks the other way (`maps.md`). Since 1738's
   numbering is kept (decision 90) and no reader can use another edition's numbers here anyway, a clause is enough.
   **Anchor 1:1, not 0:1**: the preface is the Greek translator's and has no marks or parentheses; the note is about Castellio's text,
   which begins at 1:1 (as Tobit's, Judith's and Wisdom's head notes, at their first verse).
   **Why it passes**: decision 92's model, as Tobit's 1:0, Judith's 1:1 and Wisdom's 1:1 (all accepted): a reader with the Vulgate or a
   modern Sirach meets clauses neither has, and parentheses that are not asides, with nothing to say why. **Recommendation (Claude):
   accept.**
   **Apply:** `Sir.1.1` la: `ā Dominō est,` → `ā Dominō est\f + \fr 1:1 \ft Castelliō in admonitiōne ad lēctōrēs hunc librum, quī Hebraicē nōn exstat, ex Græcō sē trānstulisse dīcit; quæ autem amplius in Latīnō invēnit, ea interseruit et litterā L notāvit, ūsque ad G, quā ad Græcum redītur. Notæ in ducentīs trīgintā quattuor versibus stant, ā 1:2 ad 51:27; hīc omittuntur, in textū, ut impressus est, servantur. Librō autem ipsī præmīsit: ‘Quæ sunt inclūsa hīs duābus notīs ( ), nōn in omnibus exstant Græcīs exemplāribus. Neque tamen id ubīque notāvimus, præsertim ubi eadem Latīnē exstant.’ Capita 30–36 ōrdine Latīnō sunt; Græcī aliter collocant.\f*,`

## B. One more proposed

**Decision:** accept (Nathan, 2026-12-13: "Yes, as recommended", on `../sir1-51-edition.md`).
2. **45:31 *Cēterum quī et Dāvīdī …*: his own word that he pieced the passage together.** 1738's footnote *i)* (leaf 813, its call before
   *Ceterum*, `../sir1-51-readers/reader-14.md`): *hanc totam verborum complexionem ex Græco simul et Latino concinnaui, vt potui: est
   enim valde deprauata.* It is **Castellio's margin**: 1573 canvas 481, right margin (hOCR *verború com- / … & Latino có- / cinnaui, ve
   … deprauata.*). His 45:31–32 follow neither text: the Greek (Brenton 45:25, aligned to 45:31) *κληρονομία βασιλέως υἱοῦ ἐξ υἱοῦ μόνου,
   κληρονομία Ἀαρὼν καὶ τῷ σπέρματι αὐτοῦ* (his *quæ ad sōlōs sōlīus posterōs pervenīret*), the Clementine *hæreditas ipsi et semini ejus:
   ut daret sapientiam in cor nostrum …* (his 45:32 *is nōbīs eam det animī sapientiam*, where the Greek has *Δῴη ὑμῖν*).
   **Why it passes**: as Judith 7:17 (accepted): a reader comparing either source finds a text that is neither, and Castellio's own margin
   says why, in one line. **Against it**: no doctrine turns on it. **Recommendation (Claude): accept**, short.
   **Apply:** `Sir.45.31` la: `Cēterum quī et` → `Cēterum\f + \fr 45:31 \ft Castelliō in margine: ‘hanc tōtam verbōrum complexiōnem ex Græcō simul et Latīnō concinnāvī, ut potuī: est enim valdē dēprāvāta’ (45:31–32).\f* quī et`

## C. Two fixes to the text (not notes), for the next draft fixes

These change words, so they belong in `../sir1-51-draft-fixes.md` (and 29:15 in a `sir-orig-fixes.md` for the printed text), not in
notes; the Apply lines are given against the preview so they can be moved there as they stand.

**Decision:** moved: both applied to the draft by `../sir1-51-draft-fixes.md` §5, 29:15 proposed for the printed text in `../sir-orig-fixes.md` (Claude, 2026-12-13, 1738's leaf 799 enlarged); not to be applied from here
3. **29:15 *adferet* → *adseret*: long ſ read as f.** On 1738's page (leaf 799, column 0, line 5, enlarged) the word is ***adſeret***:
   the letter after *ad* has the nub on the left only, no crossbar through the stem; the *f* of *adferet* at 29:6 (leaf 798, line 75)
   on the same enlargement has its crossbar on both sides. **1573** (canvas 473, image) prints ***aſſeret***, **1554** (canvas 410, image)
   ***aſſe-/ret***, both with the long-ſ ligature. So Castellio wrote *asseret* (*ea te ab omni malo asseret*: it will set you free from
   every evil), which is the Greek *ἐξελεῖταί σε ἐκ πάσης κακώσεως*; r5's *auferet* is not needed, and the doubt in `STATUS.md` (r5)
   is answered. Edited spelling *adseret* as 1738 (Nathan's ruling to keep *ad-* unassimilated, `data/rules/orthography.tsv`);
   the lexicon has *adsĕrō*. The read lines (`data/witnesses/read-1738/Sir1-51.tsv` row 2521) and `text/orig/SIR.usfm` should read
   *adseret* too (approved text: a proposal against `text/orig/`, as `wis-orig-fixes.md`). **Recommendation (Claude): accept.**
   **Apply:** `Sir.29.15` la: `ab omnī malō adferet.` → `ab omnī malō adseret.`
4. **17:30: 1738 transposes *dēficit*.** 1738 prints (leaf 787, lines 93–95, image seen) *atqui hæc quoque, / nedum vt nequiter
   cogitans deficit, / caro et sanguis L. non refellatur.*, which does not construe (r3: "hard to construe"). **1573** (canvas 466,
   image) *atqui hæc quoq; / deficit, nedum vt nequiter cogitans caro & sanguis / L. non refellatur,*; **1554** (canvas 404, hOCR) the
   same order (*atqui hæc quoque deficit, nedum ut nequiter cogitans caro & sanguis L. non refellatur*). That order is the Greek's *καὶ
   τοῦτο ἐκλείπει* (even the sun fails) and the Vulgate's *et hic deficiet … et hoc arguetur* (his *nōn refellātur*, marked *L.*): what
   is brighter than the sun? yet even it fails; much less shall flesh and blood that thinks evil go unrefuted. 1738's order is a later
   printer's (the 1738 OCR vote, 1750 beside it, the same), not Castellio's. The printed text keeps 1738 (decision 58); the edited text
   should take 1573's order, with the comma after *quoque* gone. Not a note: once the order is right the verse is clear.
   **Recommendation (Claude): accept.**
   **Apply:** `Sir.17.30` la: `Atquī hæc quoque, nēdum ut nēquiter cōgitāns dēficit, carō` → `Atquī hæc quoque dēficit, nēdum ut nēquiter cōgitāns carō`

## D. Left out near the bar

- **24:41 *Ego vērō (sapientia)*** (r4's open question, who speaks 24:41–47). *sapientia* is the Latin's: the Clementine (24:40, aligned
  to 24:41) *Ego sapientiam* [sic in `sources/parallel/vulgate/Sir.tsv`] *effudi flumina*; the Greek *Κᾀγὼ ὡς διῶρυξ ἀπὸ ποταμοῦ* names
  no one (modern readers take the speaker for Sirach). Castellio brackets it as his notice's kind: **1554** *[ sapientia , ]* (canvas
  408), **1573** *( . ſapientia . )* (canvas 470). So he took the speaker to be Wisdom, on the Latin's word, and said so in the text
  itself; the head note covers the bracket. That supports r4's quoting 24:41–47 as Wisdom's. **No** note.
- **38:37–38 the bracket r7 took out** (decision 101: commas where a parenthesis holds a clause the sentence needs). **1554** (canvas 414,
  image) has **two** brackets of his notice's kind: *[uerùm nec sententiam rogantur in consultatione populi,]* and *[nec pro tribunalibus
  sedent,]*, with *nec in concione emicant* outside both; **1573** (canvas 477, image) opens *( verùm …* and prints *populi,.* where 1554
  closes; 1738 runs one parenthesis from *verum* to *sedent,* across the verse number. So 1738's parenthesis is a merging of 1554's two
  critical brackets, not an aside; the Greek at hand (Brenton 38:33) has both clauses. **The call stands**: the edited text drops
  Castellio's critical marks anyway, his notice itself says he did not mark everywhere, and the merged bracket is neither his nor
  readable. Say so in the edition summary.
- **50:31–32 *(quī sapientiā piōs imbuit. Prædicētur Deus in perpetuum) etiam atque etiam*.** The longer Greek text's ending of 50:29:
  the KJV of 1611 (from the Greek, freely-given.org's parallel) has *who giueth wisedome to the godly: blessed be the Lord for euer.
  Amen. Amen.*, and the Revised Version's note (as quoted there) says the rest of the verse "is omitted by the best authorities";
  Brenton and the Clementine lack it. So *etiam atque etiam* is Castellio's *Amen, amen*. **1554** (canvas 420, image) *[qui sapientia
  pios imbuit, Prædicetur Deus in perpetuum.]* and then, centred on a line of its own, *Etiam atque etiam.*; **1573** (canvas 484,
  hOCR) the same, *( . qui sapientia pios / imbuit . / 32 Prædicetur Deus in perpetuum . )* and *Etiam atque etiam.* on its own line. The
  bracket is the notice's kind and the head note covers it. **No** note; but the layout is a question (questions, 2).
- **15:8, his annotation.** 1738 prints an asterisk at 15:8 with no footnote (taken out in phase 1). It is the call of **Castellio's
  one annotation on the book**: **1573** prints an *ANNOTATIO* below the text (canvas 465): *At veraces per eam tantùm consequuntur, &c.)
  Hæc sententia in Latina translatione (nam Græcè versus hic non extat) ita legitur: Et viri veraces inuenientur in illa, & successum
  habebunt vsque ad inspectionem Dei: quam sententiam ita fuisse scriptam puto, εὑρεθήσονται ἐν αὐτῇ: quod verbum etiam Græcè adipisci
  consequi significat, sicut Hebraicè מצא: atque ita positum est Philip. 3.*; **1554** the same among the annotations, *IN
  ECCLESIASTICVM. EX CAP. XV.* (canvas 842). The clause is marked *L.* (the head note covers it); the annotation explains his
  *cōnsequuntur* for the Vulgate's *invenientur*. A reader loses nothing of the sense. **No**; Nathan may want it as his own word
  (questions, 3).
- **10:9 his transposition, footnote *o)*** *Quod hic interpositum erat, quid terra superbit et cinis, id transposuimus* (1554 margin,
  canvas 400 *interpositú*; 1573 canvas 462 *id transpo-/suimus*): the clause both the Greek (WEB 10:9) and the Vulgate (10:9) have here
  stands at his 10:13 (`maps.md`, the WEB's one crossing). A departure, with his reason, but only the place of a clause, and with 1738's
  own numbering a reader cannot look it up by number anyway. **No**; near the bar (questions, 3).
- **His other textual margins**, all Castellio's (§E): 10:10 *p) G. intestina aut viscera sua: locum puto deprauatum*; 13:11 *c) Hanc
  sententiam non intelligo*; 13:15 *d) in Græco est, non obseruans, sed malui Latinum sequi*; 16:4 *k) Latinus sic, a tribus impiis
  desolatur*; and the *Lat.*/*G.*/*alias* readings (*f) Lat. amicum verum*, *m) G. possessionem tuam*, *o) Lat. frænos rectos*, *s)–y)
  alias …* on leaf 804). Each a word or a variant beside a clear text; decision 67 (1738's footnotes are not printed as such). **No.**
- **29:15** and **17:30**: fixes, §C, not notes.
- **50:28 *montis Samariæ*** (1750 *montibus*): **1573** (canvas 484) *incolis montis Samariæ* as 1738, and the Greek *ἐν ὄρει Σαμαρείας*
  (r8). 1750's change. **No.**
- **The preface (chapter 0)**: printed as text with its own heading (`\c 0`); the Vulgate's *Prologus* is the same piece. Nothing a
  reader would misread. **No.**
- **The famous places** (decision 88), read against both sources: none departs from the Vulgate's familiar sense in a way a reader
  would want told.
  - 24:5 *ego ex ōre Suprēmī prōdiī, ante omnem rērum nātūram genita*: the second half marked *L.*, the Vulgate's *primogenita ante omnem
    creaturam*. **No.**
  - 15:14 *Ipse Deus, prīncipiō cum creāsset hominem, eum arbitriō suī cōnsiliī permīsit*: the Greek's *ἀφῆκεν αὐτὸν ἐν χειρὶ διαβουλίου
    αὐτοῦ* and the Vulgate's *reliquit illum in manu consilii sui*, in other words, the same freedom (*Deus* marked *L.*). **No.**
  - 17:1 *Dominus ex terra creāvit hominem, rūrsumque redēgit in eandem*: the Greek; the Vulgate's *secundum imaginem suam fecit illum*
    absent, not contradicted. **No.**
  - 25:30 (the Vulgate's 25:33, the Greek's 25:24) *A fēminā initium peccātī, per eamque morimur omnēs*: = both. **No.**
  - 44:1 *Laudēmus sānē nōbilēs virōs et nostrī generis parentēs*: = the Greek (*δή*), the Vulgate's sense. **No.**

## E. 1738's footnotes; 1554's and 1573's apparatus

- **The 144 footnotes are Castellio's margins**, not the Leipzig editors': checked in 1573 at 10:9 *o)* (canvas 462 *id transpo-/suimus*),
  10:10 *p)* (462 *b G. intesti-/na aut visce-/ra sua: locum/puto depra-/uatum*), 13:5 *b)* (464 *…co, de quo su-/pra cap. 6*), 13:11 *c)*
  (464 *b Hanc sen-/tentiam non/intelligo.*), 45:31 *i)* (481), and in 1554 at 10:9 (canvas 400). 1573's letters differ (*b* for 1738's
  *p*, *c*): 1738 reletters by leaf. 1750 prints none (transcription item 9). Not compared note by note.
- **One annotation**, on 15:8 (§D): 1554 *IN ECCLESIASTICVM. EX CAP. XV.* (canvas 842, between *IN ECCLESIASTEM* and *IN ESAIAM*); 1573
  *ANNOTATIO* under the text (canvas 465), the only one in canvases 457–484. 1738 keeps its asterisk and drops the annotation. 43:26's
  asterisk in 1738 has no annotation in 1573 (none found on canvases 457–484).
- **The notice** on the brackets in all three (§A): 1554 *[ ]*, 1573 *( . )*, 1738 *(.)*.
- **Place and apparatus.** 1554: *ECCLESIASTICVS, SIVE SAPIENTIA IOSVAE SIRACHI FILII*, the notice and *Interpretis Græci Præfatio* after
  Wisdom's end in the same column (canvas 396), chapter 51 from canvas 420; no argument. 1573: the same title (canvas 457), then *IN
  ECCLESIASTICVM Argumentum.* (*Sapientia unde. In parentes pietas, benignitas, lenitas … Patrum priscorum amplitudo.*; 1738 does not
  print it), the notice, the preface numbered 2–9 in the text, a summary under each *CAPVT* (*Origo Sapientiæ. Qui ea donentur.
  Simulationis detestatio.*) and cross-references in the margin (*3 Reg. 3.12*, *Iacobi 1.5*, *Rom. 11.34*, *Num. 25.13*,
  *1. Mach. 2.54*), which 1738 drops. The book ends on 484 (*Etiam atque etiam.*, *CAPVT LI.*, 51 to the foot); *VATES. ESAIAS.* on 485.
- **3:5**: 1554 *G. Et qui matrem* (canvas 397), 1573 *5 G. Et qui matrem* (canvas 458): 1738's *H.* is a misprint (kept in the printed
  text, decision 58; dropped with the marks in the edited text).
- **29:15** *aſſeret* in 1554 and 1573, 1738 *adſeret* (§C); **17:30** 1554's and 1573's order (§C).
- **50:31–32** in both: the bracket closes after *in perpetuum*, and *Etiam atque etiam.* stands on its own line (§D).
- **Verse numbers**: 1573's where looked at are 1738's (1:2–13, 3:4–7, 17:29–31, 24:39–43, 29:14–16, 38:34–38, 50:27–32); 1554 prints
  none.

## F. `docs/editions.md`

Added a section "Ecclesiasticus in 1554 and 1573 (phase 2 notes search, 2026-12-13)" after "Sirach in 1738": the notice in its three
forms (*[ ]*, *( . )*, *(.)*) and what 1573's point distinguishes, the marks in both and 3:5's *G.*, the footnotes as his margins, the
one annotation (15:8), the *Argumentum* and margins, the place, 29:15 *asseret*, 17:30's order, 38:37–38's two brackets, 50:31–32 and
*Etiam atque etiam*, the verse numbers. The 1738 section's "not checked" on the footnotes answered there. Marked unverified: what is
from the hOCR only.

## Questions for the edition summary

1. **§C** 29:15 *adseret* and 17:30's order: fixes to move into the draft fixes (and 29:15 into the printed text by an orig fix).
2. **50:32 *etiam atque etiam***: 1554 and 1573 set *Etiam atque etiam.* as a line of its own after the bracket (Castellio's *Amen,
   amen*); 1738 runs it on in lower case. The edited text could follow them (*… in perpetuum.)* and *Etiam atque etiam.* on its own
   line), a layout call for the proofreader.
3. **His own word**: 15:8's annotation (his one on the book) and 10:9's transposition margin: left out; Nathan may want either as a
   note, as Judith 7:17.
4. **1573's *Argumentum in Ecclesiasticum***: as Wisdom's and Judith's, 1738 omits it; whether to print it is Nathan's (not a note).

## Check

`python -m pipeline review check data/review/sir1-51-phase2/notes.md --to text/draft/SIR.preview.usfm` (2026-12-13): 4 items, 4 Apply
lines, **4 ok** (two notes, two text fixes). Proposed Latin through `python -m pipeline latin macron-check`: *Hebraicē*, *ūsque* as the
settled notes; the unknowns are *Castelliō*, *Græcō*, *Græcum*, *Græcī*, *Græcīs* (as the settled text), *interseruit* (as Judith's and
Wisdom's head notes), *præmīsit*, *præsertim* (the lexicon does not take *æ*; spelt with *ae* it gives *praemīsit* and *praesertim*, no macron on the
latter). *adseret*: the lexicon's *adsĕrō*.
