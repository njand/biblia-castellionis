# 3 Esdras 1–9: light notes

**Progress (2026-12-10):** all parts written. **§A** the head note on Castellio's *G. L.* (1:1); **§B** five more proposed: 1:38
Joachaz into Egypt (his harmonizing with 2 Chronicles 36:4), 2:12 Sasbasar's three forms (decision 88), 5:9 the list's parallels (as
Ezra 2:2), 8:5 and 9:50 his two margins (1738's footnotes); **§C** left out near the bar; **§D** the numerals; **§E** 1738's footnotes and
1554's and 1573's apparatus; **§F** `docs/editions.md`; the check.

Phase 2 of decision 85 (PLAN.md §4), under `notes-brief.md` here, on the model of `../tob1-14-phase2/notes.md` and
`../esth1-10-phase2/notes.md`, with decision 88's bar. Verse ids are 1738's (decision 90). The Latin quoted is
`text/draft/1ES.preview.usfm` as it stood on 2026-12-10; the Apply lines are checked against it (each old text inside one line, no marker
in it) and must be checked again if the preview is rebuilt.

**Sources read:**
- `../1esd-notes-candidates.md` (one mark, 1:1; no BSB notes, no Hebrew, no numerals), `maps.md` ("Seen in passing") and `STATUS.md` here,
  the verse readers' "for the notes search" lists (`r1.md`–`r4.md`), `../1esd1-9-transcription.md` items 6–7.
- The preview and `text/orig/1ES.usfm`; Brenton's Greek and the WEB through `parallel.aligned(key, '1Esd')` (1738's ids) at the verses
  named; the settled `text/2CH.usfm` 36:1–4, `text/EZR.usfm` (1:8, 1:11, 2:2 note, 2:37–41, 2:63, 2:66, 5:14–16, 7:8–9),
  `text/NEH.usfm` (7:44, 8:9).
- **1573** (MDZ bsb10141277): hOCR of canvases **320, 321, 324, 326, 328, 329** (fetched to the scratchpad), and the search API's hits on
  canvases 322 (the annotation on 3:7) and 321; **1554** (MDZ bsb10196330): hOCR of canvases **273, 274, 282, 835**. **No page image
  seen**; everything from the hOCR.

## A. The head note: Castellio's *G. L.*

**Decision:** accept (Nathan, 2026-12-11: "Yes, as recommended")
1. **1:1, *G. L.*** 1738 prints *G. L.* as a line of its own between chapter 1's summary and 1:1, with no *H.* anywhere after it
   (`../1esd1-9-transcription.md` item 7); it is in neither the printed text nor the preview. It is Castellio's: **1554** has *G. L.* beside
   *CAPVT I.* above the drop capital *EGIT* (canvas 273, hOCR), **1573** *G.* and *L.* on the line above *GIT autem Iosias* (canvas 320).
   His rule (the *Ad lectores admonitio*, 1573 canvas 16, as `../dan1-12-phase2/notes.md` cites it; Tobit's preface the same): *G.* marks
   what he took from the Greek, *L.* from the Latin, ūsque ad *H.* With no *H.* to close it, the mark heads the whole book: it exists in
   Greek and Latin, not in Hebrew. He says more in his one annotation on the book, at 3:7 (*Darii familiaris diceretur*): **1573** (canvas
   322, search API) *συγγενὴς est in Græco, quod cognatum quidem significat: sed videtur ex* [a Hebrew word, garbled in the OCR] *translatum
   (nam hunc librum ex Hebræo Græcum factum iudico, tametsi Hebræus interciderit) quod verbum etiam familiarem notat, & amicum …*;
   **1554** the same (canvas 835, hOCR, *IN ESDRAE LIB. III.*, *EX CAP. III.*; its lemma not legible in the OCR). So: translated from the Greek
   (and the Latin), the Greek being in his judgment a translation of a lost Hebrew.
   **Why it passes**: decision 92's model (Tobit's head note: the marks the edition drops are explained once). A reader meets a book no
   Hebrew Bible has, with no word of where it comes from. **Recommendation (Claude): accept.**
   **Apply:** `1Esd.1.1` la: `mēnsis immolāvit,` → `mēnsis immolāvit\f + \fr 1:1 \ft Castelliō tōtī librō notam G. L. præposuit: Græcē et Latīnē exstat, nōn Hebraicē. In annotātiōnibus ad 3:7 eum ex Hebræō Græcum factum jūdicat, tametsī Hebræus intercidit. Hīc nota omittitur.\f*,`

## B. Five more proposed

**Decision:** accept (Nathan, 2026-12-11: "Yes, as recommended")
2. **1:38 *Jōāchazum abdūxit in Ægyptum*: Castellio follows Chronicles against the Greek.** The Greek (Brenton 1:38): *Καὶ ἔδησεν Ἰωακὶμ
   τοὺς μεγιστᾶνας, Ζαράκην δὲ τὸν ἀδελφὸν αὐτοῦ συλλαβὼν ἀνήγαγεν ἐξ Αἰγύπτου* (WEB: Joakim imprisoned the nobles, seized his brother
   Zarakes and brought him up out of Egypt). Castellio: *vīnctōsque prīmātēs et ejus frātrem Jōāchazum abdūxit in Ægyptum*, the king of
   Egypt the subject, Joachaz taken *into* Egypt: the settled 2 Chronicles 36:4 (*captumque Jōāchazum ejus frātrem abdūxit in Ægyptum*)
   word for word, and 2 Kings 23:34. In **1554** (canvas 274, *primates & eius fratrem Ioachazum abduxit in Aegyptum*) and **1573** (canvas
   321, 1:38) the same, with margins *4.Reg.23*, *2.Par.35* at 1:1 (1554 canvas 273). So the change is his, not the Leipzig editors'.
   **Why it passes**: a departure from the Greek that changes the event (who is taken, by whom, which way), silently; a reader with the
   Greek, the Vulgate's 3 Esdras or a modern 1 Esdras finds a different story. As Esther's accepted kind-C notes (Castellio's text against
   his source). **Against it**: it agrees with the canonical history, and the Greek is itself confused. **Recommendation (Claude): accept.**
   **Apply:** `1Esd.1.38` la: `Jōāchazum abdūxit in Ægyptum.` → `Jōāchazum abdūxit in Ægyptum\f + \fr 1:38 \ft Græcē Jōācimus prīmātēs vīnxit et frātrem Zaracēn comprehēnsum ex Ægyptō redūxit; Castelliō ut Paral. II 36:4.\f*.`

3. **2:12 *Abassarō*: one man, three forms (decision 88).** *Abassarō Jūdææ prætōrī* (2:12), *ā Sannabassarō* (2:15), *Sanabassarō prætōrī*
   (6:18), *Sanabassarus ille* (6:20); the Greek *Σαμανασσάρῳ*, *-ον* (2:12, 2:15), *Σαβανασσάρῳ*, *Σαβανάσσαρος* (6:18, 6:20). He is the
   settled Ezra's *Sasbasar* (1:8 *Sasbasari Jūdææ præsidī*, 1:11, 5:14 *Sasbasari … quem prætōrem fēcerat*, 5:16 *Sasbasar ille …
   fundāmenta jēcit*, the same act as 6:20 here). **1554** prints *Abaſſaro* at 2:12 (canvas 274) and *Sannabaſſaro* at 2:15 (same canvas),
   as 1738 and 1750 do, so *Abassaro* is not a Leipzig misprint (it may be 1554's own; 1573's 2:12 not looked at). **Recommendation:** keep
   the three forms as printed (Castellio's Greek-derived names run through the book: *Sisinnēs* for Ezra's *Thathanai*, r3's table), and
   say once who he is. **Why it passes**: decision 88, who is who; three spellings in one book, none the reader knows from Ezra. As Tobit
   14:14 (accepted). **Recommendation (Claude): accept**; whether to unify the forms instead is for Nathan (questions, 1).
   **Apply:** `1Esd.2.12` la: `per quem Abassarō` → `per quem Abassarō\f + \fr 2:12 \ft Īdem est quī 2:15 Sannabassarus, 6:18 et 6:20 Sanabassarus, Esdr. 1:8 et 5:14 Sasbasar.\f*`

4. **5:9 the list of the returned: its parallels.** 5:9–41 is the list of Ezra 2:2–67 and Nehemiah 7:7–69, with many names and numbers
   different (the Greek's, and some Castellio's own: §C, §D). The settled Ezra 2:2 and Nehemiah 7:7 notes point each list to the other
   (*Eadem recēnsiō Neh. 7:7–69 repetitur, nōminibus numerīsque nōnnūllīs dīversīs; sīc Hebraicē.*). The same note here, at the same place
   (after *numerus hic est.*), keeps the three together and answers in advance every number a reader finds different (5:17, 5:25, 5:27,
   5:41). **Against it**: a cross-reference only; the book's whole parallel (2 Chronicles 35–36, Ezra, Nehemiah 8) is not noted elsewhere.
   **Recommendation (Claude): accept**, for consistency with Ezra 2:2 and Nehemiah 7:7.
   **Apply:** `1Esd.5.9` la: `numerus hic est.` → `numerus hic est\f + \fr 5:9 \ft Eadem recēnsiō est Esdr. 2:2–67 et Neh. 7:7–69, nōminibus numerīsque multīs dīversīs.\f*.`

5. **8:5 *(prīmō diē mēnsis quīntī)*: his own addition, from Ezra 7:9.** 1738's footnote *a) Hoc ( ) ex 1.Esd.7,9. adieci.* (leaf 565) is
   Castellio's margin: **1573** canvas 326, beside the line *rosolymam ( primo die mensis quinti ) peruenerunt*, margin *Hoc ( ) ex 1. Esd.
   7. adieci* (hOCR; search API *Esd.7. adieci*); 1554's 8:5 not looked at. The Greek here (8:6) has
   the fifth month but no day (*ἐν τῷ πέμπτῳ μηνί*, and 8:4 *mēnse quīntō* in the preview); Castellio adds the day from Ezra 7:9 (settled
   *Pervēnit autem Hierosolymam prīmō diē mēnsis quīntī*), and his parentheses, kept in the preview, mark it. **Why it passes**: his own
   printed apparatus, short; without it the parentheses read as an aside of the author's and the date as the Greek's. **Against it**: the
   added words change nothing of substance (the month is the Greek's). **Recommendation (Claude): accept, short**; the weakest of the six.
   **Apply:** `1Esd.8.5` la: `(prīmō diē mēnsis quīntī)` → `(prīmō diē mēnsis quīntī)\f + \fr 8:5 \ft Castelliō in margine sē hoc ex Esdr. 7:9 adjēcisse dīcit; Græcē nōn est.\f*`

6. **9:50 *Attharatēs et Esdrās … et Lēvītæ*: his correction from Nehemiah 8:9.** The Greek (Brenton 9:49): *Καὶ εἶπεν Ἀτθαράτης Ἔσδρᾳ τῷ
   ἀρχιερεῖ καὶ ἀναγνώστῃ, καὶ τοῖς Λευίταις* (Attharates said *to* Esdras and the Levites). Castellio makes the three the speakers
   (*Deinde Attharatēs et Esdrās pontifex atque professor et Lēvītæ, quī vulgum docēbant, omnēs monuērunt …*), as the settled Nehemiah 8:9
   (*Nehemīās, quī īdem est Atersātha, et Esdrās sacerdōs professor, et Lēvītæ … omnem populum ita monuērunt*). 1738's footnote *a) hoc
   correximus ex 2, Esdr. 8, 9.* (leaf 570) is his margin: **1554** canvas 282 (*a hoc cor- / reximus ex / 2. Esdr. 8*, beside *Deinde
   Attharates*), **1573** canvas 329 (*a hoc corre- / ximus ex …*, the call after *Attharates*). And *Attharatēs* is the Greek's rendering
   of the title *Atersātha* (Tirshatha), Nehemiah's; 5:39 has *Nehemīās et Attarīās* where Ezra 2:63 has *ab Atersāthā* alone.
   **Why it passes**: a change of who speaks, which he himself marked; and decision 88: nothing tells the reader that *Attharatēs* is
   Nehemiah. **Recommendation (Claude): accept.**
   **Apply:** `1Esd.9.50` la: `Deinde Attharatēs et` → `Deinde Attharatēs\f + \fr 9:50 \ft Græcē Attharatēs Esdræ et Lēvītīs dīcit; Castelliō in margine sē hoc ex Neh. 8:9 corrēxisse dīcit, ubi Nehemīās, quī īdem est Atersātha, et Esdrās et Lēvītæ populum monent.\f* et`

## C. Left out near the bar

- **3:7 *Dārīīque familiāris dīcerētur***, his annotation (§A): the Greek's *συγγενής* (kinsman) made *familiāris*, as again 4:42, because
  wisdom cannot make a man a kinsman; a rendering explained, no plot. Its substance (the lost Hebrew) is in the head note. **No.**
- **3:1–5:6, the three guards' contest** (wine, the king, women, truth; Zorobabel wins): the one passage no canonical book has, but the
  book is the text; Esther's accepted notes mark additions against a Hebrew that has a shorter book, and here there is none. The head note
  says the whole is from the Greek. **No.**
- **Numbers against the Greek** (r3): 5:17 *Ab Aromō ex Bassā 323* (Greek Arom 32, Bassai 323, two families made one); 5:25 *Merūthō 1502*
  (Brenton 252, the WEB 1052; Ezra 2:37 Emmer 1052); 5:27 Asaph *148* (the Greek 128, Ezra 2:41 128, **Nehemiah 7:44 148**); 5:41 horses
  *736* (the Greek 7036, **Ezra 2:66 736**); 5:20 *Pirani 700* (in neither). Some agree with Ezra or Nehemiah against Brenton, so they may
  be his harmonizing or the Greek printing he used (not identified); 1573 prints the same figures (canvas 324: *A Merutho 1502*, *Asapho
  prognati 148*, *equi 736*). The 5:9 note covers them. **No** notes of their own.
- **Names with the Greek preposition** (r3; 5:18–21 *Ecbethlomone*, *Ecnetopha*, *Exanabotho*, *Ecbethsamo*, *Ecciramani*; 5:15
  *Aterezecia*): Castellio's words, the places plain from the context and from Ezra 2; decision 88 concerns persons. **No.**
- **9:14 *Jonathān, Azaēl et Ezechīās*** (three men; the Greek *Jonathan son of Azael*, the settled Ezra 10:15 *Jonathāne Asaēlis*) and
  **9:32 *Simmon, Chosameus*** (two; the Greek one): 1573 the same (canvas 328: *Ionathan , Azael , & Ezechias Thocanæ filius*; canvas 329: *Simmon ,
  Choſameus*). Names in a list, no plot. **No.**
- **7:11 *cōnsanguineīs suīs Lēvītīs*** (the Greek and the settled Ezra 6:20: the priests): one word, the act the same. **No.**
- **9:35 *Ex Ethmæ*** (the WEB *Nooma*), **9:44 *Analabone*** (the Greek *Zacharias*), **8:42 *Daddæum*** (the Greek *Loddaeus*), **1:15
  *Idythune*** (the Greek's Eddinus), **4:29 *Bartaci***, **3:9 *Persiæ summātēs***: names and readings in lists or asides. **No.**
- **5:39 *clāritāte et integritāte*** (Urim and Thummim): as the settled Ezra 2:63 (*pontifex clāritātis et integritātis*), which has no
  note. **No.**
- **2:14 *5469*** (r1, `maps.md`): Brenton's number; the WEB's 5479 is another text. **No.**

## D. The Arabic numerals (report only)

Castellio prints figures in the lists of 3 Esdras where the canonical lists have words: **1573** (canvas 324) *Ab Hierichone 345. Ab
Annaa 3330.*, *A Merutho 1502. A Phassarone 1047. A Carme mille septemdecim.*, *cameli 435. equi 736. muli 245. asini 5525.*, mixing figures
and words as 1738 does (5:9–16 in words, from 5:17 figures, *mille septemdecim* in words again at 5:25); 1738's chapter 8 (8:30–49) the
same. The settled Ezra and Nehemiah have none: `text/orig/EZR.usfm`, `text/orig/NEH.usfm`, `text/EZR.usfm` and `text/NEH.usfm` contain no
figure of three digits or more (1738 prints Ezra 2 and Nehemiah 7 in words: *A Pharoso orti, duo millia centum …*, and the settled text
keeps them). The preview keeps 1738's figures. Writing them out would be an edition-wide spelling call, not a note; left to Nathan
(questions, 2).

## E. 1738's footnotes; 1554's and 1573's apparatus

- **Both footnotes are Castellio's margins** (1554 and 1573), not the Leipzig editors': 8:5 (§B 5) and 9:50 (§B 6). The first person
  (*adieci*, *correximus*) is his.
- **The asterisk with no footnote** (`../1esd1-9-transcription.md` item 6, "3:8, row 407", taken out) stands in the read lines right
  after *familiaris diceretur.*, the end of 3:7 (leaf 558 col. 0 line 48; the voted OCR *que familiaris diceretur. \* Igitur*): the lemma
  of his only annotation on the book (§A). So it is the annotation's call, kept without the note, as Tobit's two asterisks are.
- **1573's margins** besides: summaries (*Iosias agit Pascha*), cross-references (1554 canvas 273 *4.Reg.23*, *2.Par.35* at 1:1; 1573
  canvas 324 *1. Esdr.2.61* at 5:38; 1573 canvas 328 *2.Edr.13.23* (OCR) in chapter 9); 1738 drops them. None is a note.
- **1573's verse numbers** where looked at are 1738's (4:58–63, 5:23–38 on canvas 324; 8:5–9 on 326; 9:13–22 on 328; 9:23–52 on 329), and 1573
  prints an *ARGVMENTVM IN TERTIVM librum Esdræ* before chapter 1's summary (canvas 320), which 1738 does not print.

## F. `docs/editions.md`

Added a section "3 Esdras in 1554 and 1573 (phase 2 notes search, 2026-12-10)" after "3 Esdras in 1738": the *G. L.* at 1:1 in both, the
3:7 annotation and its judgment of a lost Hebrew, the two footnotes as his margins, 1:38 as his harmonizing, *Abassaro* in 1554, the
numerals and verse numbers in 1573, the 1573 *ARGVMENTVM*, and the place after Nehemiah in both; the 1738 section's "may be Castellio's or
the Leipzig editors'" answered. Marked unverified: no page image seen.

## Questions for the edition summary

1. **Sasbasar** (§B 3): keep Castellio's three forms (*Abassarō*, *Sannabassarō*, *Sanabassar-*) with the 2:12 note (recommended), or
   unify them (to *Sannabassarus*, the Greek's double *n* aside) as a draft fix under decision 88? *Abassaro* is 1554's, 1738's and 1750's.
2. **The numerals** (§D): keep the figures (1573's and 1738's), or write them out as Ezra 2 and Nehemiah 7 are? An edition-wide call.
3. **1573's *ARGVMENTVM***: as Tobit's preface, 1738 omits it; whether to print it is Nathan's (not a note).

## Check

`python -m pipeline review check 1esd1-9-phase2/notes.md --to text/draft/1ES.preview.usfm` (2026-12-10): 6 items, 6 Apply lines,
**6 ok**. Proposed Latin
through `python -m pipeline latin macron-check`: one word to check, *Hebraicē*, as the settled notes spell it; the unknowns are names and
Greek-derived forms spelt as the settled text (*Hebræō*, *Græcē*, *Ægyptō*, *Lēvītæ*, *Nehemīās*, *Atersātha*, *Jōācimus*) or as Castellio
(*Sannabassarus*, *Sanabassarus*, *Attharatēs*), *Zaracēn* from the Greek *Ζαράκην*, and *præposuit* (the æ).
