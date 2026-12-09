# Hosea 1–14: light notes (Old Testament search)

**Progress (2026-12-09):** all parts written. **§A** kind A (13:14, 14:2, 4:7, 7:14); **§B** 12:4, who wept; **§C** the candidates and the NRSVue's notes, no note; **§D** the brief's named
candidates; **§E** Castellio's annotations *IN OSEAM* (19 lemmas = 1738's 19 asterisks); **§F** 1738's lettered footnotes (12:14's *1. edit.*); **§G** `docs/editions.md`; questions; the check.
**Five notes proposed**: 13:14, 14:2, 4:7, 12:4 recommended; 7:14 left to Nathan.

Built in phase 2 of decision 85 (PLAN.md §4), beside `propose`, by the process in `../ot-notes-process.md` (decisions 1A–4A) with decision 88's bar, on the model of
`../dan1-12-phase2/notes.md`, under `notes-brief.md`. Verse ids are the KJV's (the versified draft's and the preview's). **I did not rebuild the preview**: the Latin quoted is
`text/draft/HOS.preview.usfm` as it stood on 2026-12-09, macrons and all; the Apply lines are checked against it and **must be checked again when the preview is rebuilt at the merge**.

**Sources read:**
- `../hos-notes-candidates.md` (8 BSB notes naming a version: against MT 4:7, 7:14, 11:2, 12:4, 14:2; with MT 2:23; other 3:2, 13:14; numerals 8:12, 10:10; no marks, no short verses). The WLC, KJV, BSB (with its
  footnotes, `sources/parallel/bsb/files/29-HOSengbsb.usfm`), Clementine Vulgate and Brenton's LXX (`parallel.aligned`, the KJV's numbering) at each verse named.
- **The NRSVue** (Bible Gateway, read 2026-12-09, not stored): the footnotes of **chapters 1–14** (read 1–4, 5–9, 10–14). **The NET was not read.**
- 1738: `data/witnesses/read-1738/Hos1-14.tsv`, the `%` rows (the 70 lettered footnotes of leaves 1022–1029, §E), `../hos1-14-transcription.md`, `../hos1-14-readers/reader-01.md`–`reader-05.md`
  (the word each note hangs on; the 19 asterisks with no note). No page image seen.
- **1554** (MDZ bsb10196330): hOCR of canvases **862** (*IN OSEAM*, the annotations), **529–533** (the text of Hosea: found by the search API, *Immiserandam* 529, *depsititius* 531, *Salman* 532,
  *labrorum* 533), fetched to the scratchpad. No page image seen.
- **1573** (bsb10141277): hOCR of canvases **614–620** (Hosea = 614 foot to 620 head; *IN TOTVM OSEAM* on 614, Joel from 620), fetched to the scratchpad: the text, the margins and the
  *ANNOTATIO.* / *ANNOTATIONES.* blocks under chapters 5, 6, 7, 8, 9, 10, 12, 13, 14. No page image seen.
- `text/orig/HOS.usfm` (1738's numbering) for the printed words; the settled `text/1KI.usfm` 18:28, `text/1CO.usfm` 15:55, `text/HEB.usfm` 13:15, `text/MAT.usfm` 2:15, `text/ROM.usfm` 9:25 for the cross-references.

## A. The modern Bibles follow a version, Castellio keeps the Hebrew (kind A)

**Decision:** accept 1, 2; items 3 (4:7) and 4 (7:14) left out, below decision 88's bar: one clause in a chapter of indictments, and a hard verb with the NRSVue marking no departure (Claude, 2026-12-09, under Nathan's standing order of 2026-12-09 to adopt the best recommendation)

The test (decision 2A): the NRSVue and the BSB both leave the Hebrew for the same reading, Castellio keeps the Hebrew, and the sense changes. Four verses meet it.

1. **13:14** *erō tua pestis, ō mors: erō tua luēs, ō orce*. The Hebrew אֱהִי דְבָרֶיךָ מָוֶת אֱהִי קָטָבְךָ שְׁאוֹל, "I will be your plagues, O death; I will be your destruction, O Sheol" (the KJV; the Vulgate *Ero mors tua, o mors! morsus tuus ero, inferne*).
   The Septuagint reads אַיֵּה, "where": *ποῦ ἡ δίκη σου θάνατε; ποῦ τὸ κέντρον σου ᾅδη;* (Brenton, read). **The BSB** "Where, O Death, are your plagues? Where, O Sheol, is your sting?" (its note: "LXX … Cited in 1 Corinthians 15:55"); **the NRSVue** "O Death, where are your plagues? O Sheol, where is your destruction?" (notes
   "Gk Syr: Heb *I will be*", twice). Paul quotes the line in the Greek's form, and Castellio's own 1 Cor 15:55 reads *Ubi est tuus, ō mors, stimulus?*; 1573 sets *1.Cor.15.55* and *Heb.2.14* in the margin here (canvas 619, hOCR). **Why it passes**: kind A, both moderns,
   and the one verse of Hosea a reader knows from the New Testament: in Castellio's Latin it is God's threat to death, in the moderns' (and Paul's) a taunt *where is your sting?*; the reader comparing finds two texts. **Against it**: the sense (death overcome) is close in both.
   **Recommendation (Claude): accept.**
   **Apply:** `Hos.13.14` la: `erō tua luēs, ō orce: \q1 sōlātiō` → `erō tua luēs, ō orce\f + \fr 13:14 \ft Versiōnēs antīquæ habent ‘ubi est pestis tua, ō mors? ubi luēs tua, ō orce?’, quod Paulus sequitur (Cor. I 15:55).\f*: \q1 sōlātiō`
2. **14:2** *et nōs labrōrum nostrōrum taurōs solvēmus*. The Hebrew וּנְשַׁלְּמָה פָרִים שְׂפָתֵינוּ, "we will render bulls, our lips" (the KJV "the calves of our lips", the Vulgate *vitulos labiorum nostrorum*); the Septuagint *καρπὸν χειλέων ἡμῶν*, "the fruit of our lips" (reading פְּרִי).
   **The BSB** "the fruit of our lips" (note: "LXX and Syriac; Hebrew that we may present our lips as sacrificial bulls"); **the NRSVue** the same (note "Gk Syr: Heb *bulls*"). Hebrews 13:15 has the Greek's phrase (Castellio's *labiōrum frūctum*). **Castellio's annotation** (1554 canvas 862; 1573 canvas 619, on his 14:3 = our 14:2)
   says what he means: *Accipe bonum. ) Bonas gratasque victimas: hoc est, gratiarum actionem, quam tibi nos pro tauris libabimus*: thanks offered instead of bulls. **Why it passes**: kind A, both moderns, the New Testament's phrase; and *labrōrum taurōs* is opaque without his annotation. **Against it**: his sense, by the
   annotation, is the moderns' (praise as the offering). **Recommendation (Claude): accept**, the note giving the versions' words and his own sense.
   **Apply:** `Hos.14.2` la: `et nōs labrōrum nostrōrum taurōs solvēmus.` → `et nōs labrōrum nostrōrum taurōs solvēmus\f + \fr 14:2 \ft Versiōnēs antīquæ habent ‘frūctum labrōrum nostrōrum’ prō ‘taurīs’, ut Hebr. 13:15; Castelliō in annotātiōnibus grātiārum āctiōnem intellegit, quam nōs prō taurīs lībēmus.\f*.`
3. **4:7** *eōrum ego glōriam convertam in dēdecus*. The Hebrew כְּבוֹדָם בְּקָלוֹן אָמִיר, "I will change their glory into shame" (the KJV; the Vulgate *commutabo*; the Septuagint *θήσομαι*, "I will set"). **The BSB** "they exchanged their Glory for a thing of disgrace" (note: "Or *they exchanged their glorious God* (Syriac); MT *I will exchange their glory*");
   **the NRSVue** "they changed their glory into shame" (note "Tg Syr: MT *I will change*"; the scribes' tradition has *they exchanged my glory*, my knowledge, not read here). **Why it passes**: kind A, both moderns, and what the verse says changes: in Castellio God punishes, in the moderns the people trade their Glory (God, the BSB's capital) for an idol (Ps 106:20, Jer 2:11). **Against it**: one clause, in a chapter of
   indictments either way; the Septuagint, which the moderns do not follow here, is with the Hebrew. **Recommendation (Claude): accept**, the weakest of the four.
   **Apply:** `Hos.4.7` la: `eōrum ego glōriam convertam in dēdecus.` → `eōrum ego glōriam convertam in dēdecus\f + \fr 4:7 \ft Versiōnēs antīquæ habent ‘glōriam suam in dēdecus mūtāvērunt’.\f*.`
4. **7:14** *et ob frūmentum mustumque frementēs, ā mē recēdunt*. The Hebrew יִתְגּוֹרָרוּ, "they assemble themselves" (the KJV; Castellio's *frementēs*, "raging", and the Vulgate *ruminabant* read it otherwise); some Hebrew manuscripts and the Septuagint (*κατετέμνοντο*, Brenton, read) יִתְגֹּדָדוּ, "they gash themselves".
   **The BSB** "They slash themselves for grain and new wine" (note: "Some Hebrew manuscripts and LXX; see 1 Kings 18:28. Most Hebrew manuscripts *They gather together*"); **the NRSVue** "they gash themselves for grain and wine" (**no note** in its list for 7:14, read). **Why it passes**: both moderns, and the act is a different one: a rite of the Baal priests (1 Kgs 18:28, Castellio's
   *sē … gladiīs jaculīsque secābant*), the idolatry the chapter condemns. **Against it**: the NRSVue does not mark its reading as a departure; Castellio's *frementēs* is his own reading of a hard verb, no plot. **Recommendation (Claude): leave to Nathan**; if accepted, as here.
   **Apply:** `Hos.7.14` la: `mustumque frementēs, ā mē recēdunt:` → `mustumque frementēs,\f + \fr 7:14 \ft Versiōnēs antīquæ habent ‘sē secant’, ut sacerdōtēs Baalis (Rēg. I 18:28).\f* ā mē recēdunt:`

## B. His reading: who wept at Bethel (12:4, kind B)

**Decision:** accept (Claude, 2026-12-09, under Nathan's standing order)

5. **12:4** *et angelum dīmicandō vīcit, sibi flēbiliter supplicantem, Bēthēle nactus eum*. The Hebrew וַיָּשַׂר אֶל־מַלְאָךְ וַיֻּכָל בָּכָה וַיִּתְחַנֶּן־לוֹ, "he strove with the angel and prevailed; he wept and sought his favour": the subject of *wept* is not named. **Castellio makes the angel weep and beg Jacob**
   (*sibi … supplicantem*, "begging him"; 1554 *sibi flebiliter supplicantem* canvas 532, 1573 the same canvas 618, hOCR). **The BSB** "he wept and sought His favor", **the NRSVue** "he wept and sought his favor", the KJV "he wept, and made supplication unto him": Jacob weeps (the Vulgate *flevit, et rogavit eum*, the same). Brenton's Greek has the plural *ἔκλαυσαν, καὶ ἐδεήθησάν μου*.
   Castellio's reading is an old one (the angel asking to be let go, Gen 32:26; my knowledge, no commentary read; the NET not read), and **no annotation of his explains it** (his 12:4 lemma, §D, is about *with him*). **Why it passes**: decision 88, confusion over who is who: the reader of any modern Bible finds Jacob in tears, Castellio's the angel. **Against it**: the Hebrew leaves the subject open; Genesis 32 has no tears from either.
   **Recommendation (Claude): accept**, short.
   **Apply:** `Hos.12.4` la: `sibi flēbiliter supplicantem, \q1 Bēthēle` → `sibi flēbiliter supplicantem,\f + \fr 12:4 \ft Hebraicē בָּכָה וַיִּתְחַנֶּן־לוֹ, ‘flēvit et eī supplicāvit’: interpretēs nostræ ætātis Jācōbum flentem intellegunt, Castelliō angelum.\f* Bēthēle`

**12:4's *et ibi cum eō conlocūtus*** (the Hebrew עִמָּנוּ, "with us"): Castellio's annotation (1554 canvas 862, 1573 canvas 619) reads עמנו as עמו with the inserted *nun*, as in Ps 5, *nam ita postulat haec historia*, and cites the Greek's plural for the same person.
The BSB ("LXX and Syriac") and the NRSVue ("Gk Syr: Heb *us*") read *with him* too. **Castellio with the moderns: no note** (as Gen 4:8).

## C. The candidates and the NRSVue's notes read: no note

**Decision:** no note (Claude, 2026-12-09, as recommended)

**The BSB's version notes (8).** 4:7, 7:14, 14:2, 13:14 §A; 12:4 §B. **11:2** *Quō magis vocantur, eō magis abeunt ē cōnspectū*: the BSB and the NRSVue "the more I called them … from me" (Gk); the Hebrew "they called them … from them"; Castellio's passive names no caller and says what both say (they were called and went away): **no**.
**2:23** (the BSB with MT, *Lo-ruhamah*): Castellio *immiserandæ miserēbor*, the name translated as at 1:6 (*Immiserandam*) and 1:9; the Hebrew's sense, **no**. **3:2** *hordeīque corō, et dīmidiō hordeī corō*: the Hebrew's homer and lethech; the NRSVue follows the Greek's wine ("Gk: Heb *a homer of barley and a lethek of barley*"), the BSB keeps the Hebrew: not both, **no**.
**Numerals (2):** **8:12** *legis meæ magnificentiam* for the Hebrew's רבו (ketiv *ten thousand*; "the great things", KJV, BSB): the same sense; **10:10** *suīs utrīque crīminibus* for "their two iniquities": Castellio's *utrīque* are the two parties (his annotation on 10:9–10, §E: the Benjamites and the rest of Israel, both guilty at Gibeah): **no**.

**The NRSVue's other textual notes (read, chapters 1–14).** Where it leaves the Hebrew and the BSB marks no version, or Castellio is already with it: **2:6** ("Gk Syr: Heb *your*"; Castellio *viās tuās … sēmitās suās* with the Hebrew's change of person); **4:4, 4:18, 5:2, 6:9, 7:12, 7:16, 8:1, 8:13, 9:6, 9:13, 11:7, 11:9, 12:8** ("meaning of Heb uncertain": disputed, the process §3); **4:19** (Gk Syr *altars*), **5:11** (Gk);
**6:5** ("Gk Syr: Heb *your*": Castellio *ut oriātur æquitātis tuæ lūx* with the Hebrew's *your*, and his margin, 1738's *s) iustus piusque fias*, reads it as Israel's own justice; the BSB "My judgments" with no version note): **near the bar, left out**, not kind A by the BSB's notes;
**6:7** ("Cn: Heb *like*": the NRSVue's *at Adam* a place; the BSB "like Adam" = Castellio's *ut Ādamus* = the Vulgate; the KJV "like men"): the moderns divided, **no**; **6:9** (Syr), **7:6, 8:2, 9:1** (Gk), **10:5** (Gk Syr *calf*: Castellio's *vitulās* the Hebrew's plural), **10:6** ("Cn: Heb *plan*": Castellio's *suī cōnsiliī* the Hebrew's, the BSB's "Or *of its own counsel*"), **10:10, 10:13** (Gk), **11:3** (Gk Syr Vg *my* arms: Castellio's *prehēnsōs bracchiīs* names no one), **12:11** (Syr),
**13:2** ("Cn Compare Gk": Castellio's *quī hominem immolāverint, vitulōs ōsculābuntur* is the Hebrew's and the BSB's sense, with his annotation), **14:5, 14:7** (Cn): a word or a clause, no plot, the BSB keeping the Hebrew. **13:5** *quī tē … cūrāvī* ("fed", the Greek's) and **13:10** *Ubi nunc est tuus rēx* (the versions' *where*): Castellio with the versions and both moderns: **no**.

## D. The brief's named candidates

**Decision:** no note (Claude, 2026-12-09, as recommended)

- **1:2–3** *uxōrem meretrīcem, līberōs … meretrīciōs*; *Gomeram Diblami fīliam*: the Hebrew's *wife of whoredoms* (the BSB "a prostitute", the NRSVue "a wife of prostitution"). The old question (a harlot when married or after; a real marriage or a figure) is a commentator's, not a departure of the Latin; 1554 and 1573 have no annotation on chapters 1–4. **No.**
- **1:7** *per Jōvam ipsōrum Deum nōn arcū, nōn ēnse …*: the Hebrew's, the Septuagint's (*ἐν Κυρίῳ Θεῷ αὐτῶν*), the moderns'. **No.**
- **1:10–2:1** (the Hebrew's 2:1–3; the NRSVue's notes "2.1 in Heb", "2.3 in Heb"): the edition has the KJV's numbering, and 1738 prints chapter 1 with eleven verses as the KJV (`../hos1-14-transcription.md` item 3). A numbering, not a note. The seams 11:12/12:1 and 13:16/14:1 ("12.1 in Heb", "14.1 in Heb") the same. **No.**
  **1:10** and **2:23** are quoted at Rom 9:25–26 (Castellio's *Quemadmodum et in Ōsēā dīcit*); his text is the Hebrew's; 1573's margin at 1:10 has a reference the OCR reads *Rom.9.28* (presumably 9:25–26; unverified). **No.**
- **2:15** *Achōrisque vallem, ad speī ingressum*: the Hebrew's "valley of Achor for a door of hope" (KJV, BSB, NRSVue). **No.**
- **2:16–17** *tū mē virum tuum, nōn Dominum, deinceps appellābis … Baalum nōmen*: *Ishi*/*Baali* translated, as the BSB ("my Husband … my Master"); the NRSVue "my Baal" keeps the pun with 2:17. **No.**
- **4:7** §A item 3. **7:14** §A item 4.
- **5:13 and 10:6 *Jarebum rēgem*, *rēgī Jarebo***: the Hebrew מֶלֶךְ יָרֵב as a name, the KJV's *king Jareb*. The NRSVue "the great king" ("Cn: Heb *to a king who will contend*", at both), the BSB "the great king" ("Or *to King Jareb*"); the Vulgate *regem ultorem*, the Septuagint *Ἰαρείμ*. **Near the bar, left out**: a title read as a name, both moderns against it, but the king is Assyria's in either reading and no one is confused about who acts (Nathan, 2026-11-19: a name without plot).
- **6:7** §C (the moderns divided). **No.**
- **10:14** *ut vāstāvit Salman Betharbel*: the Hebrew's *Shalman* and *Beth-arbel*, names as in the KJV, the BSB and the NRSVue. **No.**
- **11:1** *et ex Ægyptō fīlium meum ēvocāvī*: the Hebrew's, quoted by Matthew 2:15 (Castellio's *Ex Ægyptō ēvocāvī fīlium meum*); the Septuagint *τὰ τέκνα αὐτοῦ*, "his children", which the moderns do not follow. Castellio with the Hebrew and Matthew. **No.**
- **12:3–5** (Jacob and the angel): §B, and *with him* §B. **12:5** *Jōva Deus armipotēns erat* (his annotation: *Iouam in memoria habebat, colebatque*, §E): the Hebrew's *the LORD is his memorial* read as Jacob's remembrance of God: a construal, no plot. **No.**
- **13:14** §A item 1. **13:16/14:1** the seam, above. **14:2** §A item 2.

## E. Castellio's 1554 annotations *IN OSEAM* (= 1573's *ANNOTATIO.*) and 1738's asterisks

**Decision:** no note; the asterisks stay out of the edition, as Daniel's (Claude, 2026-12-09, as recommended)

**Found**: 1554 prints ***IN OSEAM*** on canvas **862** (after *IN DANIELEM*'s end, before *IN IOELEM*; hOCR). **1573** prints the same lemmas under the chapters (canvas 616 after chapter 6, 617 after 7, 8 and 9, 618 after 10, 619 after 12, 13 and 14; hOCR; the wording matches 1554's where compared, no word-by-word collation).
**Nineteen lemmas**, 1738's numbering (the KJV's in brackets where it differs): **5:9** *Ostendente me, an sit in Israelitarum tribubus fidelitas* (*ad verbum* "showing faithfulness": a participle for a verb, with Ps 69:5); **6:11** *Tu quoque Iudaee, compara tibi messem* (Judah too will sin and reap; the imperative for the future, as Christ's *Implete mensuram*); **7:8** *Ephraimita panis est depsititius, non inversus* (the hearth-cake burned on one side); **8:12, 8:13** *Scripserim ei*, *Libandarum mihi*;
**9:4, 9:5, 9:8, 9:13** *Eorum daps*, *Quid facietis solenni die*, *Apud Deum meum vates*, *Ad interfectorem* (*In Aegyptum, ubi interficiantur*); **10:9** *Ubi steterunt illi non attingendi* (Gibeah: Israel punishing Benjamin, both guilty; with 10:10), **10:11** *Equitans in Ephraimita*; **12:1** [11:12] *Iudaeo adhuc dominante cum Deo*, **12:2** [12:1] *Portatur*, **12:5** [12:4] *Et ibi cum eo collocutus* (§B), **12:6** [12:5] *Ioua Deus armipotens erat*, **12:10** [12:9] *Te in tabernaculis collocabo*;
**13:2** *Qui hominem immolauerint* (*Tantum tribuunt suis fictis vitulis, ut ad eorum oscula eos demum admittant, qui suos filios immolant*), **13:13** *In angustia natorum*; **14:3** [14:2] *Accipe bonum* (§A item 2).
**1738's nineteen asterisks without a note** (`../hos1-14-transcription.md` item 6: 5:9; 6:11, 7:8, 8:12, 8:13, 9:4, 9:5, 9:8; 9:13, 10:9, 10:11, 12:1, 12:2, 12:5, 12:6, 12:10; 13:2, 13:13, 14:3) **stand at exactly these nineteen lemmas**, as Daniel's did: they mark Castellio's annotations, which 1738 does not print.

**None is a note of its own** beyond §A item 2 (14:2, cited there): they explain a construction (5:9, 6:11), a figure (7:8), a sense (8:12–9:13, 10:11, 12:1–2, 12:6–10) or a history (10:9: Gibeah, Judges 19–20); **12:5**'s is his reason for *with him*, where the moderns agree (§B). No admission of the Daniel 11:17 kind.

## F. 1738's lettered footnotes (leaves 1022–1029)

**Decision:** no note; the Christian readings in the margin left out (Claude, 2026-12-09, as recommended)

The `%` rows with a letter in `data/witnesses/read-1738/Hos1-14.tsv`: **b)–e)** (1022; there is no *a)*: 1573's margin there begins *a Christiani*, so 1738's *b)* is 1573's *a*): **1:10** *b) Christiani.* on *Isrāēlītæ*, **1:11** *c) Messiam.* on *caput*, *d) scilicet captiuitatis.* on *terra*, *e) christianitatis, nam Iezrael diuinum semen significat.* on *jezrælitica*;
**f)–i)** (1023, 4:2–12), **k)–r)** (1024, 4:16–6:4: *n) apud Maspham et Taborem retinetis homines ad simulacrorum cultum …* 5:1; *p) scilicet Ieroboami de colendo vitulo.* 5:11; ***q) cum Christo, qui tertio die reuixit.*** on **6:2** *post biduum*), **s)–ff)** (1025, 6:5–7:16: *s) iustus piusque fias.* 6:5; *f) scilicet in Aegyptum, Ier. 43. Confer autem hunc locum cum capite 9.* 7:16), **g)–t)** (1026, 8:1–9:9: *t) Iudic. 19, 16.* 9:9), **u)–f)** (1027, 9:10–10:11), **g)–o)** (1028, 11:4–12:9: *m) hoc dicit, quoniam Chanaan significat etiam mercatorem.* 12:7), **p)–s)** (1029: ***p) itaque eum ipsius sanguine perfundet, eique reddet ipsius probrum eius Dominus. 1. edit.*** on *itaque ille*, **12:14**; *q) non dormiam, quin hoc fecero.* on *sōlātiō*, 13:14; *r) defectioni.* 14:4; *s) suauis et honesta.* 14:7).
**Castellio's?** A word search of 1573's hOCR (canvases 614–620) finds about twenty of the seventy as its margins, among them **all four Christian readings**: *a Christiani*, *b Messiam*, *c scilicet captiuitatis*, *Christianitatis, nam Iezrael diuinum semen significat* (canvas 614), *a cum Christo* (canvas 616); and *Ier.43* and *Iudic* (617), *sibimet*, *perierit*, *mannam*, *reuocat* (618), *defectioni* and *q)*'s *hoc fecero* (619). **1554 has them too** where looked for: *a. Christi[ani]*, *d. Christia[nitatis]* (canvas 529), *a cum Christo* (canvas 531; hOCR). The rest are not found in the OCR (unverified, not absent).
**12:14's *p)* is not Castellio's margin**: *perfundet* is in neither 1573 nor 1554 (search API, no hit), and **both print the text 1738 prints**, *itaque ille eum capitaliter fœdeque puniet, ac remunerabitur, ut dignus est* (1554 canvas 533, 1573 canvas 619, hOCR). So *1. edit.* gives the first edition's wording, presumably 1551, as Isaiah's three *1. ed.* notes (`docs/editions.md`): 1738's editor had it (1551 not checked). The early wording is the Hebrew's literal *his blood upon him … his reproach shall his Lord return to him* (the KJV; the Vulgate *sanguis ejus super eum veniet, et opprobrium ejus restituet ei Dominus suus*); the later is Castellio's paraphrase of the same sense. **No note** (the sense the same; a printing's history, for `docs/editions.md`).

**None meets the bar as a note of its own**: glosses of a word or a figure, cross-references (*Ier. 43*, *Iudic. 19, 16*), and Christian readings in the margin. **The Christian readings, near the bar, left out (for Nathan):** **1:10–11** *Christiani*, *Messiam*, *christianitatis* (the reunited Israel and Judah's *one head* as the Messiah; Paul applies 1:10 and 2:23 to the Gentiles, Rom 9:25–26) and **6:2** *cum Christo, qui tertio die revixit* (*post bīduum … diē tertiō suscitābit nōs*): his text is the Hebrew's, the readings in his margin, as Daniel 9:25 *Christum* and Ezekiel 16:61 were; the edition does not print 1738's footnotes (decision 67). **Recommendation (Claude): leave out.**

## G. For `docs/editions.md` (written there, 2026-12-09)

A section *Hosea in 1554 and 1573 (phase 2 notes search, 2026-12-09)* after Daniel's: the annotations *IN OSEAM* (1554 canvas 862; 1573 under the chapters, canvases 616–619), the nineteen lemmas and 1738's nineteen asterisks at the same places; the Christian margins in 1554 and 1573; 12:14's *1. edit.* footnote against 1554's and 1573's text; 12:4 *sibi flebiliter supplicantem* in 1554 and 1573.

## For the edition summary (questions for Nathan)

- **13:14 and 14:2 (items 1–2):** kind A, both moderns with the Greek, and both lines quoted in the New Testament (1 Cor 15:55, Heb 13:15): recommended. **New citation forms** *Cor. I* and *Hebr.* (the `\h` titles *Ad Corinthiōs I*, *Ad Hebræōs*), first used here: to confirm.
- **4:7 (item 3):** kind A, recommended, the weakest; **7:14 (item 4):** kind A by the BSB, the NRSVue's reading unmarked: yours.
- **12:4 (item 5):** the angel weeps in Castellio, Jacob in the moderns: decision 88's who is who; recommended.
- **Left out near the bar:** **5:13 / 10:6 *Jarebus*** (both moderns "the great king"); **6:5** *æquitātis tuæ lūx* (the moderns' *my judgment*); **6:7** *ut Ādamus* (the moderns divided); the Christian margins **1:10–11** and **6:2** (§F); **12:14**'s first-edition wording (§F).
- **For the proofreader and the merge (not notes):** 1738's nineteen asterisks are Castellio's annotations (§E); none is in `text/orig/HOS.usfm`, as in Daniel.

## Check

`python -m pipeline review check data/review/hos1-14-phase2/notes.md --to text/draft/HOS.preview.usfm` (run 2026-12-09: 5 items, 5 Apply lines, 5 ok); the proposed Latin checked with `python -m pipeline latin macron-check` (nothing to change; *Hebraicē* as the settled notes write it).
