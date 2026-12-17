# 1 Maccabees 1–16: light notes

**Progress (2026-12-16):** all parts written. **§A** the head note (1:1: from the Greek, by his *Admonitio*; the history from Josephus that stood before the book and 1738 drops); **§B** six more proposed: 8:8 (*Lycaoniam, Myliada, Lydiam*, his margin and Livy), 10:30 (*transiordaninæ*, his addition from Josephus), 12:50 (his margin: Jonathan not yet dead), 13:54 (his margin: Hyrcanus), 8:5 (his margin: *Macedonum*), 1:64 (the wrath sentence his text lacks); **§D** the title; **§E** fixes and calls; **§F** left out; **§G** place and apparatus in 1554 and 1573; **§H** the eleven footnotes, all Castellio's; questions; the check.

Phase 2 of decision 85, under `notes-brief.md` here (which follows `../2esd1-16-phase2/notes-brief.md` and
`../sir1-51-phase2/notes-brief.md`), models `../2esd1-16-phase2/notes.md` and `../1esd1-9-phase2/notes.md`, decision 88's bar. Verse
ids are 1738's (decisions 90, 133). The Latin quoted is `text/draft/1MA.preview.usfm` as it stood on 2026-12-16.

**Sources read:**
- `../1macc-notes-candidates.md` (empty: no BSB notes, no Hebrew, no marks), `maps.md` ("For the notes search"), `STATUS.md`,
  `../1macc1-16-transcription.md`, the `%` rows of `data/witnesses/read-1738/1Macc1-16.tsv`, `text/orig/1MA.usfm`, the preview.
- **1573** (MDZ bsb10141277): hOCR of canvases **16** (the *Admonitio*), **22** (contents), **662–689** (the end of the Josephus history,
  1 Maccabees on 669–688); the search API.
- **1554** (MDZ bsb10196330): hOCR of canvases **5** (title), **7** (the *Admonitio*), **10** (contents), **566–600** (4 Esdras's end, the
  Josephus history, 1 Maccabees from 575) and **860–870** (annotations); the search API.
- Brenton's Greek, the Clementine Vulgate and the WEB through `parallel.aligned(key, '1Macc')`; Livy books 37–38 (The Latin Library,
  fetched 2026-12-16) for 8:8.
- **No page image seen** unless said: everything from 1554 and 1573 is from the hOCR.

## A. The head note

**Decision:** accepted, both sentences (Nathan, 2026-12-17, "Yes, as recommended", on `1macc1-16-edition.md`)
1. **1:1: the book from the Greek, and the history from Josephus around it.**
   - **His *Admonitio*.** Castellio's *Ad lectores admonitio* (1573 canvas 16, 1554 canvas 7, hOCR, the same words) names the
     Maccabees among the Old Testament books he translated from the Greek: *Vetus de Hebræo, exceptis Iuditha, Sapientia,
     Ecclesiastico, tertio Esdræ, epistola Ieremiæ, Barucho, Machabæis, & parte Esteræ & Danielis: quæ cum in Hebræo non extent, de
     Græco transtulimus.* Every settled book of that list has a head note saying so (Judith, Wisdom, Sirach, Baruch, the Letter,
     Susanna, Bel), most of them for the *G.*/*L.* marks as well. 1 Maccabees has **no *G.*, *L.* or *H.* mark** in 1554, 1573 or 1738
     (none in the hOCR of 1573's 669–688 or 1554's 575–596; `../1macc1-16-transcription.md` for 1738), so the note has only the source
     to say.
   - **The history from Josephus.** The same *Admonitio* goes on: *Et quoniam Bibliorum historia mutila est (quippe quæ nihil contineat
     earum rerum, quæ ab Esdræ temporibus usque ad Machabæos, itemque à Machabæis usque ad CHRISTVM gestæ sunt) eam suppleui ex Iosepho,
     scriptore Iudæo, qui Græcè scripsit … Neque verò id feci, quò supplementum hoc pro sacris literis habeatur: sed vt ijs satisfacerem,
     qui temporum illorum gesta libenter cognituri sint … Quòd si cui tamen displicebit hoc supplementum, licebit non legere.* He
     shortened Josephus and drew at places on the *Jewish War*. 1554's title says the same (canvas 5: *adiecit ex Flauio Iosepho
     historiæ supplementum ab Esdræ temporibus usq; ad Machabæos, itemq; à Machabæis usq; ad CHRISTVM*).
   - **Where it stands**: in both editions the first part comes **directly before 1 Maccabees**, after 4 Esdras: *HISTORIAE CONTINVATIO
     EX IOSEPHO. EX FLAVII IOSEPHI LIBRO IVDAICARVM ANTIQVITATVM Vndecimo: CAPVT VII.* (Bagoses), 1554 canvases 568–575, 1573 661–669.
     It ends with Antiochus Epiphanes driven from Egypt by the Romans, and *MACHABAEORVM LIBER PRIMVS* (1554, canvas 575) or
     *MACHABAEORVM / LIBER I.* (1573, canvas 669) follows on the same page. The second part follows 2 Maccabees (running heads
     *HISTORIAE CONTINVATIO* on 1554's 608–648, 1573's 704–742, by the search API; not read).
   - **1738 prints neither part**: 1 Maccabees begins on leaf 1096 under 4 Esdras's last lines; neither 1738's nor 1750's OCR has
     *CONTINVATIO* or *Bagoses*.

   **Why it passes**: decision 92's model and the uniform practice of the deuterocanonical books (the source language, from his
   *Admonitio*). The second sentence tells the reader what stood before this book in Castellio's Bible and why, in his words; the
   front matter's "the history from Josephus that he set between the Testaments" is the edition-wide statement (`docs/front-matter.md`;
   see §E). **Against it**: the Josephus sentence is about the Bible as a whole, not this book's text; it could stay in the front
   matter alone. **Recommendation (Claude): accept both sentences**; the second is Nathan's to drop.
   **Apply:** `1Macc.1.1` la: `ejus occupātō rēgnō,` → `ejus occupātō rēgnō\f + \fr 1:1 \ft Castelliō in admonitiōne ad lēctōrēs Machabæōrum librōs, quī Hebraicē nōn exstant, ex Græcō sē trānstulisse dīcit. Quæ ab Esdræ temporibus ūsque ad Machabæōs, et inde ūsque ad Chrīstum gesta sunt, ex Jōsēphō supplēvit, nōn ut prō sacrīs litterīs habērentur; quæ ante hunc librum et post alterum impressit, ēditiō Lipsiēnsis omittit, nec hīc habentur.\f*,`

## B. Notes proposed

**Decision:** all six accepted (Nathan, 2026-12-17, "Yes, as recommended", on `1macc1-16-edition.md`)
2. **8:8 *Lycāoniam, Myliada, Lȳdiam*: his correction of India and Media, from Livy.**
   - The Greek (Brenton) has *χώραν τὴν Ἰνδικὴν, καὶ Μήδειαν, καὶ Αυδίαν*, the Vulgate *regionem Indorum, et Medos, et Lydos*, the
     WEB *the countries of India, Media, and Lydia*: what the Romans took from Antiochus the Great and gave to Eumenes.
   - Castellio prints *& Lycaoniam, Myliada, Lydiam* in **1554** (canvas 583) and **1573** (canvas 677), as 1738 does, with his margin
     beside it in both: 1554 *b Et in Græco, & in Latino legitur Indiam & Mediam, sed est locus alioqui corruptus, & hoc cùm omnes, tum
     Liuij refellit historia.*; 1573 the same words (hOCR broken). 1738's footnote *e)* is that margin.
   - **Livy 38.39** (the settlement of Apamea; The Latin Library's text, fetched 2026-12-16) gives Eumenes *in Asia Phrygiam utramque …
     et Mysiam … et Lycaoniam et Milyada et Lydiam*: Castellio's three names, in his order. So *Myliada* is Livy's *Milyada* (Milyas)
     with two letters transposed. It stands so in all three printings, so it is his (or his first printer's) and the printed text keeps
     it. The edited text: see §E.

   **Why it passes**: Castellio's text departs from every source (and every modern version) on what Rome gave Eumenes, and says why in
   his own margin; a reader with any other Bible finds India and Media. As 3 Esdras 8:5 and 9:50 and 4 Esdras 9:20 (accepted): his
   own apparatus at a reading that is his. **Recommendation (Claude): accept.**
   **Apply:** `1Macc.8.8` la: `Myliada, Lȳdiam aliāsque` → `Myliada, Lȳdiam\f + \fr 8:8 \ft Græcē et in Vulgātā ‘Indiam et Mēdiam’; Castelliō in margine: ‘Et in Græcō et in Latīnō legitur Indiam et Mēdiam: sed est locus aliōquī corruptus, et hoc cum omnēs, tum Līviī refellit historia.’ Apud Līvium (38, 39) Eumenī dantur Lycāonia, Milyas, Lȳdia.\f* aliāsque`

3. **10:30 *Samarīæ, Galilææ et transiordaninæ*: a word he added from Josephus.**
   - 1738's footnote *a) Hoc verbum ex Iosepho adiecimus.* is his margin. The call stands before *transiordaninæ* in **1573** (canvas
     680, *Samariæ, Galilææ, a & transiordaninæ*, margin *a Hoc verb[um …] adiecimus.*) and **1554** (canvas 586, *Samariæ, Galilææ,
     & a transiordaninæ*, margin *a Hoc uer[bum …]*). So the added word is *transiordaninæ*.
   - The Greek and the Vulgate: the three districts *added to it from Samaria and Galilee* (*τῶν τριῶν νομῶν τῶν προστιθεμένων αὐτῇ
     ἀπὸ τῆς Σαμαρείτιδος καὶ Γαλιλαίας*; *a tribus civitatibus quæ additæ sunt illi ex Samaria et Galilæa*). Castellio makes the three
     districts Samaria, Galilee and the land beyond the Jordan.
   - His own text then disagrees with itself: 10:38 *trēs præfectūræ, quæ Jūdææ ex Samarīa contribūtæ sunt*, and 11:34 names them,
     *trēs præfectūrās, Aphærema, Lyddam, et Rāmātham, quæ Jūdææ ex Samarīa additæ sunt*.
   - Josephus's own words not seen here; the note says only what Castellio says.

   **Why it passes**: his own addition, marked by him, that changes what the king grants and makes 10:30 contradict 10:38 and 11:34
   (decision 88: "where it contradicts itself"). As 3 Esdras 8:5 (*Hoc ( ) … adieci*, accepted). **Recommendation (Claude): accept.**
   **Apply:** `1Macc.10.30` la: `Galilææ et Trānsjordānīnæ,` → `Galilææ et Trānsjordānīnæ\f + \fr 10:30 \ft Castelliō in margine sē hoc verbum (‘Trānsjordānīnæ’) ex Jōsēphō adjēcisse dīcit. Græcē et in Vulgātā trēs præfectūræ sunt Jūdææ ‘ex Samarīa et Galilæa’ additæ, quās 11:34 nōminat Aphærema, Lyddam, Rāmātham.\f*,`

4. **12:50 *cum cognōvissent, Jonathānem … interiisse*: Jonathan is not yet dead.**
   - The verse says Jonathan's men learnt that he had been taken *atque interiisse*; he is killed only at 13:23 (*Jonathānem interfēcit*).
     The Greek (*ἀπόλωλε*) and the Vulgate (*et periit*) say the same.
   - Castellio's margin, 1738's footnote *b)*: **1573** canvas 684 (*cùm a cognouissent*, margin *a hoc est au[]diuissent, nec [enim]
     erat adhuc mortu[us] Ionathan.*), **1554** canvas 590 (the same).

   **Why it passes**: decision 88, a contradiction in the book itself (12:50 against 13:23), which he resolves in three words: they
   *heard* it, a false report. **Recommendation (Claude): accept.**
   **Apply:** `1Macc.12.50` la: `Sed illī, cum cognōvissent Jonathānem` → `Sed illī, cum cognōvissent\f + \fr 12:50 \ft Castelliō in margine: ‘Hoc est audīvissent; nec enim erat adhūc mortuus Jonathān’ (interficitur 13:23).\f* Jonathānem`

5. **13:54 *Jōhannem fīlium suum*: John Hyrcanus.**
   - Castellio's margin, 1738's footnote *c)*: **1573** canvas 685 (*Tum b Iohannem*, margin *b hic etiam Hyrcanus di[ctus est]*), **1554**
     canvas 591 (*b hic etiam Hircanus dictus est, autore Iosepho.*).
   - The book has several Johns: Mattathias's father (2:1), his eldest son *Jōhannēs cognōmine Gaddis* (2:2), killed by the sons of Jambri
     (9:36–38), and Simon's son, who carries chapters 13–16 and closes the book (16:23 *dē reliquīs … Jōhannis rēbus*). The text never
     gives the last his surname, the name he is known by.

   **Why it passes (narrowly)**: decision 88, who is who, with his own margin; as 4 Esdras 12:13 (*Octāvius Augustus*, accepted).
   **Against it**: the context says whose son he is. **Recommendation (Claude): accept, short.**
   **Apply:** `1Macc.13.54` la: `Tum Jōhannem fīlium suum` → `Tum Jōhannem\f + \fr 13:54 \ft Castelliō in margine: ‘Hic etiam Hyrcānus dictus est, auctōre Jōsēphō.’ Alius est quam Jōhannēs Jūdæ frāter (2:2, 9:36).\f* fīlium suum`

6. **8:5 *Persēm Citiorum rēgēs*: the Macedonians.**
   - Castellio's margin, 1738's footnote *d)*: **1573** canvas 677 (*Persem a Citiorum re[ges]*, margin *Macedo[num]*), **1554** canvas
     583 (margin *a Macedonum.*). The Greek *Κιτιέων*, the Vulgate *Ceteorum*, the WEB *Chittim*.
   - A reader of classical Latin takes *Citiī* for the people of Citium in Cyprus; Philip and Perseus were kings of Macedon. 1:1 calls
     Alexander's land *Chethim* without a gloss.

   **Why it passes (narrowly)**: decision 88, "anything that could confuse … who or where"; one word of his. **Against it**: the
   names Philip and Perseus tell an informed reader. **Recommendation (Claude): accept, short**; the weakest of the six.
   **Apply:** `1Macc.8.5` la: `Persēm, Citiōrum rēgēs,` → `Persēm, Citiōrum\f + \fr 8:5 \ft Castelliō in margine: ‘Macedonum’.\f* rēgēs,`

7. **1:64 *atque ita interiērunt*: the sentence on the wrath, not in his text.**
   - The Greek ends the chapter *καὶ ἐγένετο ὀργὴ μεγάλη ἐπὶ Ἰσραὴλ σφόδρα* (its 1:64; the WEB *There was exceedingly great wrath upon
     Israel*), the Vulgate *Et facta est ira magna super populum valde* (its 1:67).
   - Castellio has no such words in **1554** (canvas 576, *& sacrum uiolare fœdus: atque ita interierunt.* and *CAPVT II.*) or **1573**
     (canvas 670, *64 … atq; ita interierunt.*, then *CAPVT II.*). So the omission is his, not 1738's (`maps.md`: the only sentence of
     either source with no place in 1738).
   - His verse count hides it: 1738 and 1573 still number 64, having divided otherwise earlier in the chapter.

   **Why it passes**: a whole sentence of every source and every modern version missing, and one that says how the persecution is
   to be read (as wrath upon Israel, as 2 Maccabees reads it). As Esther's accepted notes on what his text lacks. **Against it**:
   it adds no event, and the Greek does not say whose wrath. **Recommendation (Claude): accept**; for Nathan if in doubt.
   **Apply:** `1Macc.1.64` la: `atque ita interiērunt.` → `atque ita interiērunt\f + \fr 1:64 \ft Hīc additur Græcē et in Vulgātā: ‘Et facta est īra magna super populum valdē’ (Græcē ‘super Isrāēl’).\f*.`

## D. The edited title

The preview has `\mt1 Machabaeorum liber 1` (and `\h`, `\toc1`–`2` the same); the printed text `\mt1 MACHABAEORVM` / `\mt2 LIBER I.`
(1738, leaf 1096). Castellio's own heads: 1554 *MACHABAEORVM / LIBER PRIMVS.* (canvas 575), 1573 *MACHABAEORVM / LIBER I.* (canvas 669;
its *Argumentum* headed *IN I. LIB. MACHABAEORVM*). In the settled style of the two-book sets (Samuel, Kings, Chronicles: 1738 prints
*LIBER I.* or *PRIMVS* there too, and the edition writes *Liber Prior*), I propose:

```
\h Machabæōrum I
\toc1 Machabæōrum Liber Prior
\toc2 Machabæōrum I
\mt1 Machabæōrum
\mt2 Liber Prior
```

`python -m pipeline latin macron Machabaeorum` gives *Machabaeōrum* (M; the edition writes æ, as the preview's *Machabæus*); `macron-check` adds Gaffiot's *Māchăbæōrum*, with a long first *a*, which the preview's *Machabæus* (r1: unmarked, the Greek *Μακκαβαῖος*) does not follow: one form for the title, the head note and the text, Claude's call; *liber*
(book) short; *prior* unmarked. If Nathan prefers 1554's word, `\mt2 Liber Prīmus` (*prīmus*, W M). 2 Maccabees would then be
*Liber Posterior*.

## E. Fixes and calls (not notes), for Claude

1. **8:8 *Myliada***: Livy 38.39's form is *Milyada* (Milyas, Gaffiot *Milўăs, ădis*). Castellio's *Myliada* is in 1554 (canvas 583),
   1573 (canvas 677), 1738 and 1750 (OCR line 145467), so it is his spelling, not 1738's misprint. **Recommendation: keep it** in
   the edited text, as his other name forms are kept; the 8:8 note gives Livy's *Milyas*. (If Nathan wants it corrected, a draft fix
   *Myliada* → *Milyada*, and the note's last clause shortened.)
2. **The title** (§D): replace the preview's `Machabaeorum liber 1` lines.
3. Seen in passing, not looked into: 1:11 *tricesimoseptimo* has no macrons in the preview (*trīcēsimō septimō*? the number word's
   form for the readers); 10:30 *transiordaninæ* likewise unmarked and lower case.
4. **3:50's verse start**: 1573 (canvas 672) begins its 50 at *Quid his faciemus?*, with *conquerebantur:* ending 49; 1738's read
   lines begin 50 at *conquerebantur* (a start the transcription lists among those placed with least certainty). Not changed (decision
   90 keeps 1738's numbering); the 3:50 footnote is not proposed, so nothing hangs on it.
5. **The front matter** (`docs/front-matter.md`, "the history from Josephus that he set between the Testaments"): accurate for the
   block from Malachi to Matthew; strictly, the first part stands between 4 Esdras and 1 Maccabees, the second between 2 Maccabees
   and the New Testament (1573 canvases 661–669, 704–742; NT from 747). No change needed unless Nathan wants it exact.
6. No word of the text found wrong while comparing 1554 and 1573 at the verses above (1:1–25, 1:62–64, 2:1–2, 2:65, 3:46–55,
   7:1–2, 7:8, 8:1–11, 9:15, 9:34–39, 9:62, 10:30, 12:48–52, 13:52–54, 14:1–2, 14:28), apart from spelling and 1738's misprints
   already listed in the transcription (1554 9:36 *egressi* against 1573's and 1738's *ingressi*: not looked into).

## F. Left out near the bar

- **7:1 footnote *b)*** *videlicet Tripolim, vt est apud Iosephum* (on *in urbem maritimam*, 7:2): his margin names the unnamed city.
  Nobody's text names it here; a place, no plot. **No.**
- **1:20 *l)*** *videlicet regni Græcorum* (the era of the year: 1:11 already says *rēgnī Græcōrum*), **3:50 *a)*** *scilicet
  Nazaræis* (the referent of *hīs*, the Nazirites of 3:49), **7:8 *c)*** *Mesopotamiæ* (*trāns fluvium*): glosses on a clear text
  (decision 67). **No.**
- **9:15 *f)*** *Aram vocat Iosephus* (*Azōtum montem*) and **9:37 *g)*** *Latinus habet Medaba, Iosephus Gadaba* (his *Nadabatha* is
  the Greek's *Ναδαβάθ*): place names as other witnesses give them. **No.**
- **2:65 *Simeōn frāter vester*** for Simon (r1): his, from the Greek *Συμεών*: 1554 canvas 577 *Ecce Simeon frater ue[ster]*, 1573
  canvas 671 *65 Ecce Simeon frater vester*. *frāter vester* and *locō patris* say who he is; whether to make it *Simōn* is r1's draft
  call for Claude. **No note.**
- **Names and places from `maps.md`**: 4:15 *Assaremotha* (1573 canvas 673, so his), 14:28 *Hierosolymis* for *Asaramel* (1554
  canvas 591, 1573 686, his), 6:43 *Eleazarus Abaran*, 9:66, 11:69; *Gaza* for Gazara from 13:43 to 16:19 (his, and consistent; 9:52
  *Gazara*, 11:61 the real Gaza): places and surnames, no plot (`ot-notes-process.md` §2). **No.**
- **15:11–12** in the reverse order: a numbering matter (`maps.md`, for Claude), not a note.
- **His other margins** (§G): side-heads and cross-references; 9:62 *Bethalaga vocat Iosephus*, a place. **No.**

## G. Place and apparatus in 1554 and 1573

- **Place**: Malachi, 4 Esdras, the *HISTORIAE CONTINVATIO EX IOSEPHO* (1554 canvases 568–575, 1573 661–669), then 1 Maccabees on the
  same page (1554 575–about 596, 1573 669–688), 2 Maccabees (1573 from 688), the second part of the history (1554 608–648, 1573
  704–742), then the New Testament (1573 747). 1738: 1 Maccabees directly under 4 Esdras (leaf 1096), no history.
- **1573's *IN I. LIB. MACHABAEORVM Argumentum*** (canvas 669: *Magnus Alexander. Antiochus Hierosolymæ vastator. Mattathiæ pietas
  constans, obitusque. Iudas Apollonium necans. …*) and an italic summary under each *CAPVT*. 1738 does not print the *Argumentum*.
  1554's not seen in the hOCR of 575.
- **No annotations**: 1554's annotations at the end of the volume go from *IN ESDRAE LIB. IIII.* straight to *IN SAPIENTIAM* (canvas
  864); 1573 has no *ANNOTATIO* block in 669–688.
- **Margins**: the eleven notes (§H); side-heads (1573 canvas 669 *Alexander Magnus*, *Antiochus Epiphanes Aegyptum depopulatur*,
  *Antiochus Hierosolymitanum fanum depeculatur*; 1554 the same on 575–576); cross-references in Mattathias's speech (1573 canvas 671
  *Eccl. 45.28*, *Iosue 1.1*, *Iosue 14.13*, *2. Reg. 2.4*, *4. Reg. 2.11*, *Dan. 3.16*, *6.12*); and one more Josephus margin that 1738
  does not print: 9:62, by *Bethbasim*, 1573 canvas 679 *Bethalaga vocat Iosep[hus]*, 1554 canvas 585 *Bethala[ga …] Iosephus.*
- **Verse numbers**: 1573 numbers the verses as 1738 where looked at (1:12–25, 1:62–64, 2:1–2, 2:65, 3:46–55 except 50 (§E 4),
  8:3–11, 9:15, 9:34–39, 12:48–52, 13:52–54, 14:28). 1554 has none, only marginal line counts (10, 20, …).

## H. The 11 footnotes: whose are they?

| 1738 verse, letter | Text (1738) | 1573 (canvas, hOCR) | 1554 (canvas, hOCR) |
|---|---|---|---|
| 1:20 *l)* | *videlicet regni Græcorum.* (on *annō … tertiō*) | 669, margin *a videlicet regni Græ[corum]* beside *redijt a anno* | 576, margin *a uidelicet regni Græcorum* beside *rediit anno* |
| 3:50 *a)* | *scilicet Nazaræis.* (on *quid hīs faciēmus*) | 672, margin *a scilicet Nazaræis.* | 578, margin *a scilice[t] Nazaræis* beside *Quid his faciemus* |
| 7:1 *b)* | *videlicet Tripolim, vt est apud Iosephum.* | 676 foot, margin *a videlicet Tripolim, vt* (continued on 677, not read) | 582, margin *[a uidelicet] Tripolim, ut est apud Iosephum.* |
| 7:8 *c)* | *Mesopotamiæ, vt scribit Iosephus.* (on *trāns fluvium*) | 676, call *regis b trans fluuium*, margin *b Mesopota[miæ] … [scri]bit Iosephus* | 582, margin *b Mesopo[tamiæ]* beside *trans fluuium* |
| 8:5 *d)* | *Macedonum.* (on *Citiorum*) | 677, *Persem a Citiorum*, margin *Macedo[num]* | 583, margin *a Macedonum.* |
| 8:8 *e)* | *Et in Græco, et in Latino legitur, Indiam et Mediam: sed est locus alioqui corruptus, et hoc quum omnes, tum Liuii refellit historia.* | 677, margin *Et in Græco, & in Latino legit, Indiam & Mediam: sed est locus alioqui corruptus, & hoc cùm omnes, cum Li[uij re]fellit [hist]oria* (hOCR broken) beside 8:6–8 | 583, margin *b Et in Græco, & in Latino legitur Indiam & Mediam, sed est locus alioqui corruptus, & hoc cùm omnes, tum Liuij refellit historia.* |
| 9:15 *f)* | *Aram vocat Iosephus.* (on *Azōtum montem*) | 678, *vsque ad Azotum a*, margin *a Aram vocat Iosephus* | 584, margin *a Aram u[ocat Iose]phu[s]* beside *Azotum montem* |
| 9:37 *g)* | *Latinus habet Medaba, Iosephus Gadaba.* (on *ex Nadabatha*) | 679, margin *a Latinus habet Medaba, Iosephus Gadaba.* | 585, margin *b Latinus habet Medaba, Iosephus Gadaba* (hOCR in pieces) |
| 10:30 *a)* | *Hoc verbum ex Iosepho adiecimus.* | 680, call *Galilææ, a & transiordaninæ*, margin *a Hoc verb[um ex Iosepho] adiecimus.* | 586, call *Galilææ, & a transiordaninæ*, margin *a Hoc uer[bum …]* |
| 12:50 *b)* | *hoc est audiuissent, nec enim erat adhuc mortuus Ionathan.* (on *cognōvissent*) | 684, *cùm a cognouissent*, margin *a hoc est au[]diuissent, nec [enim] erat adhuc mortu[us] Ionathan.* | 590, *cum a cognouissent*, margin *a hoc est au[]diuissent: nec enim erat adhuc mortuus Ionathan.* |
| 13:54 *c)* | *hic etiam Hyrcanus dictus est, auctore Iosepho,* (on *Jōhannem*) | 685, *Tum b Iohannem*, margin *b hic etiam Hyrcanus di[ctus est …]* | 591, *Tum b Iohannem*, margin *b hic etiam Hircanus dictus est, autore Iosepho.* |

**All eleven are Castellio's margins**, in 1554 and in 1573 at the same words, lettered afresh on each page (*a*, *b*). None is the
Leipzig editors'. The first person plural of 10:30 (*adiecimus*) is his. 1738 keeps them as footnotes; 1750 prints none
(`docs/editions.md`). 1554's and 1573's other margins (side-heads, cross-references, one more on Josephus) are in §G.

## Questions for the edition summary

1. **The head note** (§A): both sentences (recommended), or the source sentence only, leaving the Josephus history to the front matter?
2. **1:64** (§B 7): a note on the wrath sentence his text lacks (recommended), or none?
3. **The title** (§D): `\mt1 Machabæōrum` / `\mt2 Liber Prior` (recommended), or *Liber Prīmus* as 1554; and *Machabæ-* or Gaffiot's *Māchabæ-*.
4. **8:8 *Myliada***: keep his spelling (recommended), or Livy's *Milyada*.

## Check

`python -m pipeline review check data/review/1macc1-16-phase2/notes.md --to text/draft/1MA.preview.usfm` (2026-12-16): 7 items, 7 Apply
lines, **7 ok**. The proposed Latin went through `python -m pipeline latin macron-check`: five words to check, all as the settled notes
spell them (*Hebraicē*, *ūsque*, *Lipsiēnsis*) or the title's call (*Machabæōrum*, §D); the unknowns are names and forms spelt as the
settled notes (*Castelliō*, *Esdræ*, *Græcē*, *Græcō*, *additæ*), *Machabæōs*, *Milyas* (Gaffiot *Milўăs*), and *Rāmātham*,
*transiordaninæ* as the preview prints them.

**Where I stopped:** finished (2026-12-16): notes.md complete; `docs/editions.md` section "1 Maccabees in 1554 and 1573 (phase 2 notes search, 2026-12-16)" added after "1 Maccabees in 1738", whose two "not yet examined/checked" lines now point to it.


*Claude, 2026-12-17: items 2, 3, 4 and 6's Apply lines re-anchored on the preview rebuilt after the merge (its commas and 10:30's draft fix changed the words around them); the notes themselves unchanged.*