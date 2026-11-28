# 1 Chronicles 6–12: one form per person, place and people (names reader N2, 2026-11-27)

Every capitalized word of chapters 6–12 in `text/draft/1CH.preview.usfm` (the draft with r3's, r4's and r5's rows merged
in `data/decisions/1Chr.forms.tsv`) that is not also a common word was grouped by its unmarked key and checked against
the settled text (every `text/*.usfm`: chiefly Exod 6, Num 3 and 26, Josh 16–21, 1 Sam 1, 14, 31, 2 Sam 23, 2 Kgs) and
against the same key in the rest of the preview, then the Hebrew (WLC) and the Greek (Brenton), in N1's and 2 Kings'
order (`names1.md`, `2kgs1-25-phase2/names.md`): settled form, the Hebrew vowel (qamets, tsere, holem, shureq,
hireq-yod long; decision 52; nothing read from an unpointed Kethiv), gentile adjectives with the founder's marks and the
suffix's quantity, unsettled nominatives in *-as* with *-ās* (1 Kings call 2), names on the Hebrew alone marked only
where Castellio's vowel is the Hebrew's (2 Kings call 4). N1's rows and notes for N2 followed (*Michāēlis* 6:40).

**1554 read on the page.** As N1 did for 1–5, the 1554 pages (MDZ bsb10196330, `sources/mdz-1554/`) were read for the
whole of chapters 6–12, with zoomed crops from the IIIF image service of every list of names: canvas 225 (column 422,
6:1–8), 224 (columns 423–424, 6:9–7:2), 227 (columns 425–426, 7:3–8:39), 228 (columns 427–428, 8:39–10:9), 229
(columns 429–430, 10:9–12:4) and 230 (column 431, 12:4–40). Where 1554 has the spelling 1738 prints, it is Castellio's
own and is kept (decision 58). Where 1738 drops or changes a letter against 1554 and the Hebrew, a draft fix is
proposed below; where 1738's change gives the Hebrew or the settled form, 1738 is kept.

**Output**: `names2-forms.tsv`, **31 rows**, only where the decided form differs from the preview: 19 replace preview
forms, 12 override merged readers' rows (r3's *Malūchī*, *Ānēman*, *Mēphāatam*; r4's *Jadīæl*, *Jedīælis* ×2,
*Abigabaōn*; r5's *Mechērātēnsis*, *Hezrō*, *Anāthōtēnsēs*, *Sabadiās*, *Gedudā*). Every row's form, unmarked, spells a word of its verse in `text/draft/1CH.usfm` (checked by script), except the
eleven that assume the draft fixes below (6:21 *Jeāthrais*, 6:44 *Mallūchī*, 6:72 *Dābratham*, 6:73 *Ānēmam*, 6:79
*Mēphāatham*, 7:32 *Japhlētum*, 11:36 *Mechērāthēnsis*, 11:37 *Hesrō*, 12:3 *Anāthōthēnsēs*, 12:7 *Zabadiās*,
*Gedulā*): **apply the fixes before merging these rows.** Once they are applied, the merged rows `1Chr.6.44 Malūchī`,
`1Chr.6.73 Ānēman`, `1Chr.6.79 Mēphāatam` (r3), `1Chr.11.36 Mechērātēnsis`, `1Chr.11.37 Hezrō`, `1Chr.12.3
Anāthōtēnsēs`, `1Chr.12.7 Sabadiās`, `1Chr.12.7 Gedudā` (r5) no longer match a word and can be dropped. No other file
written.

The printed text (`text/orig/1CH.usfm`) keeps 1738's spellings whatever is decided here.

## Proposed draft fixes (1738's departures from Castellio's 1554)

Each is 1738's own spelling (`text/orig/1CH.usfm`), against 1554 read on the page (zoomed crops). Each old string was
checked to occur once in its verse of `text/draft/1CH.usfm`.

1. **6:21** *Jeahtrais* → *Jeathrais*: Jeatherai (יְאָתְרַי). 1554 prints *Zeræ Ieathrais* (canvas 224, column 423);
   1738's *-aht-* is the transposition r3 suspected. Then the forms row *Jeāthrais*.
    **Apply:** `1Chr.6.21` la: `Zerae Jeahtrais.` → `Zerae Jeathrais.`
2. **6:44** *Maluchi* → *Malluchi*: Malluch (מַלּוּךְ, the *l* doubled). 1554 prints *Mallu-/chi* (canvas 224, column
   423). Then the forms row *Mallūchī*. Low priority.
    **Apply:** `1Chr.6.44` la: `Abdis filii, Maluchi filii,` → `Abdis filii, Malluchi filii,`
3. **6:72** *Debratam* → *Dabratham*: Daberath (דָּבְרַת). 1554 prints *Dabratham* (canvas 224, column 424); the
   settled *Dābereth* (Josh 19:12, 21:28, the same town) has the *a* and the *th*. Then the forms row *Dābratham*.
    **Apply:** `1Chr.6.72` la: `Cadem, Debratam,` → `Cadem, Dabratham,`
4. **6:73** *Aneman* → *Anemam*: Anem (עָנֵם). 1554 prints *& Anemam* (canvas 224, column 424): the accusative of the
   list; 1738's *n* is the same slip as 7:35. Then the forms row *Ānēmam*.
    **Apply:** `1Chr.6.73` la: `Ramotha et Aneman,` → `Ramotha et Anemam,`
5. **6:79** *Mephaatam* → *Mephaatham*: Mephaath (מֵפַעַת). 1554 prints *Mephaathã* (canvas 224, column 424); the
   settled *Mēphāath, Mēphāatha* (Josh 21:37, 13:18). Then the forms row *Mēphāatham*.
    **Apply:** `1Chr.6.79` la: `Cedemotha et Mephaatam cum` → `Cedemotha et Mephaatham cum`
6. **7:32** *Japhlethum* → *Japhletum*: Japhlet (יַפְלֵט). 1554 prints *Iaphletum* here and *Iaphletus* at 7:33 (canvas
   227, columns 425–426); 1738 has *Iaphlethum* beside its own *Iaphletus* in the next verse. Then the forms rows
   *Japhlētum*, *Japhlētus*. Low priority.
    **Apply:** `1Chr.7.32` la: `Heber genuit Japhlethum,` → `Heber genuit Japhletum,`
7. **7:35** *Jemnan* → *Jemnam*: Imna (יִמְנָע), accusative in a list of accusatives. 1554 prints *Iemnam* (canvas 227,
   column 426). No forms row needed (unmarked: Castellio's *e* is not the hireq, and the accusative *-am* is short).
    **Apply:** `1Chr.7.35` la: `Sopham, Jemnan, Selem` → `Sopham, Jemnam, Selem`
8. **8:36** *Azmatum* → *Azmotum*: Azmaveth (עַזְמָוֶת). 1554 prints *Azmotum* (canvas 227, column 426); 1738 itself
   has *Azmothum* (9:42), *Azmothus* (11:33), *Azmothi* (12:3) for the name. No forms row needed (unmarked, as r4 left
   it). Low priority. (1554's *Azmotum* against 9:42's *Azmothum* in both editions is Castellio's own and kept.)
    **Apply:** `1Chr.8.36` la: `Alemethum, Azmatum et Zamrim` → `Alemethum, Azmotum et Zamrim`
9. **11:36** *Mecheratensis* → *Mecherathensis*: the Mecherathite (הַמְּכֵרָתִי). 1554 prints *Mecherathensis*
   (canvas 229, column 430). Then the forms row *Mechērāthēnsis*. Low priority.
    **Apply:** `1Chr.11.36` la: `Hepher Mecheratensis,` → `Hepher Mecherathensis,`
10. **11:37** *Hezro* → *Hesro*: Hezro (חֶצְרוֹ). 1554 prints *Hesro Carmelita* (canvas 229, column 430); the settled
    2 Sam 23:35 calls the same hero *Hesrais*, and Castellio writes *s* for tsade in *Hesrōn*. Then the forms row
    *Hesrō*. Low priority: 1738's *z* is a deliberate spelling, not a slip (as 11:45 *Tiziensis*, not proposed).
     **Apply:** `1Chr.11.37` la: `Hezro Carmelita,` → `Hesro Carmelita,`
11. **12:3** *Anathotenses* → *Anathothenses*: the Anathothites. 1554 prints *Anathothenses* (canvas 229, column 430);
    the settled *Anāthōthēnsis* (2 Sam 23:27) and this book's *Anāthōthānus* (11:28), *Anāthōthēnsis* (27:12). Then
    the forms row *Anāthōthēnsēs*.
     **Apply:** `1Chr.12.3` la: `et Jehus Anathotenses,` → `et Jehus Anathothenses,`
12. **12:7** *Sabadias* → *Zabadias* and *Geduda* → *Gedula*: Zebadiah (זְבַדְיָה) and Gedor (הַגְּדוֹר). 1554 prints
    *Ioela & Zabadias Ierohami filij, ex Gedula.* (canvas 230, column 431). *Zabadias* is the Hebrew's *z* and the
    book's spelling of the other Zebadiahs (8:15, 8:17). *Gedula* has no better claim to the Hebrew's *r* than 1738's
    *Geduda*, but it is Castellio's; drop that half if 1738's is preferred. Then the forms rows *Zabadiās*, *Gedulā*.
     **Apply:** `1Chr.12.7` la: `Joela et Sabadias Jerohami filii, ex Geduda.` → `Joela et Zabadias Jerohami filii, ex Gedula.`

## 1738 against 1554 in chapters 6–12 (for `docs/editions.md`)

Read on zoomed crops unless marked *(overview)* (the 1200-px canvas image only).

- **1738 departs, a fix proposed** (above): 6:21 *Ieahtrais* (1554 *Ieathrais*), 6:44 *Maluchi* (*Malluchi*), 6:72
  *Debratam* (*Dabratham*), 6:73 *Aneman* (*Anemam*), 6:79 *Mephaatam* (*Mephaathã*), 7:32 *Iaphlethum* (*Iaphletum*),
  7:35 *Iemnan* (*Iemnam*), 8:36 *Azmatum* (*Azmotum*), 11:36 *Mecheratensis* (*Mecherathensis*), 11:37 *Hezro*
  (*Hesro*), 12:3 *Anathotenses* (*Anathothenses*), 12:7 *Sabadias* (*Zabadias*), *Geduda* (*Gedula*).
- **1738 departs and is kept** (its form is the Hebrew's or the settled books'; a later editor's correction, not a slip):
  7:3 and 8:38 *Obadias* (1554 *Abadias*, *Abdias*; also 9:16, 9:44, 12:9 *Abdias* *(overview)*): Obadiah, עֹבַדְיָה;
  7:10 *Ahisahar* (*Abisahar*); 7:13 *Gunis* (*Gonis*, the Greek's Γωνί; 1738 the Hebrew's shureq, the settled *Cūnī*);
  7:37 *Beserem* (*Seserem*; Bezer, בֶּצֶר) and *Sammam* (*Samman*); 8:24 *Anthothias* (*Antothias*); 8:30 *Nadabus*
  (*Nadadus*); 10:11 *Iabenses* (*Iabesani*; the settled *Jābēnsēs*, 1 Sam 31:11); 11:33 *Eliaba* (*Eliabba*; the
  settled *Eliaba*, 2 Sam 23:32); 11:44 *Astarothensis* (*Astharothensis*; the settled *Astarōtha*); 11:45 *Tiziensis*
  (*Tisiensis*); 12:3 *Phalethus* (*Phaletus*; this book's *Phalethum, Phalethus* 2:33, 2:47); 6:62, 6:76
  *nephthalensi* (*Nephthaliensi*; also 12:34 *Nephthalensibus*, 12:40 *Nephthalenses* against *Nephthaliens-*
  *(overview)*; the settled *Nephthālēnsī*, Josh 20:7); 6:9–10 *Ioannem, Ioannes* (*Iohannem, Iohannes*; the edition's
  *Jōhannēs* either way, decision 37).
- **Wording**: 12:29 1738 *saulinæ domus curam agentibus*, 1554 *Saulini generis curam agentibus*. Not a slip; a
  change of wording between the editions (which edition made it is not known from these two).
- **The same in both, so Castellio's own** (kept, decision 58): 6:51 *Rahias* (6:6 *Zaraias*); 6:27, 6:34 *Ioramus,
  Iorami* (Jeroham); 6:34 *Toæ*; 6:52 *Meraiotus* beside *Meraiothum*; 6:57 *Esthemea*; 6:58 *Hilen*; 6:59
  *Bethsames*; 6:68 *Iochmaam*; 6:71 *Gaulanem*; 6:74 *Masal*; 6:78 *Iazam*; 7:13 *Iaziel*; 7:15 *Salphadus*; 7:23,
  7:30 *Baria*; 7:27 *Nonem, Non*; 7:32 *Somerum* (one word, as draft fix §3.3); 8:33, 9:39 *Cim*; 8:33, 10:2
  *Melchisuam* beside 9:39 *Malchisuam*; 8:35 *Pithonem, Ahazum* beside 9:41 *Phithonem, Achazum*; 8:36 *Mozam*
  beside 9:42 *Mosam*; 8:37 *Banam* beside 9:43 *Banaam*; 8:38 *Bochris* beside 9:44 *Bochrus*; 9:42 *Azmothum*; 10:12
  *Iabesam, Iabesæ*; 11:11 *Hachmonis*; 11:12 *Achoita*; 11:15 *Odolla[m]*; 11:22 *Capselensis*; 11:27–29 *Sammothus
  Harorius, Phalonius, Iccis, Sobbochais*; 11:30 *Heledus*; 11:40 no *Gareb* (as the locating pass found); 12:4, 12:20
  *Iozabadus* beside 12:20 *Iosabadus*; 12:18 *Amasæus*.

## The readers' questions

| Name | Hebrew · Greek | Decided | Why |
|---|---|---|---|
| *Rahias* 6:51 / *Zarajas* 6:6 (r3) | זְרַחְיָה | **kept** *Rahiās* | 1554 prints *Rahi-/as* too: Castellio's, though the name is 6:6's |
| *Jeahtrais* 6:21 (r3) | יְאָתְרַי | ***Jeāthrais*** | draft fix 1: 1554 *Ieathrais*; the qamets on the *a* |
| *Joramus, Jorāmī* 6:27, 6:34 / *Jerōhāmī* (r3) | יְרֹחָם | **kept** (r3's *Jorām-*) | 1554 *Ioramus, Iorami*: Castellio's other spelling of Jeroham (as N1's *Talmais*/*Thomais*); the marks the king's *Jorām-*, the same Latin name |
| *Tōæ* 6:34 / *Thōhī* (r3) | תּוֹחַ | **kept** | 1554 *Toæ*; holem |
| *Bēthsames* 6:59, *Hīlēn* 6:58, *Gaulānem* 6:71, *Māsāl* 6:74, *Jazam* 6:78 (r3) | | **kept** | every one in 1554: Castellio's spellings in this book, beside Joshua 21's *Bēthsemem*, *Hōlōnem*, *Gaulōn*, *Messāl*, *Jāsa* (2 Kings' *Bethsamem* fix was 1738's own spelling; these are not) |
| *Nōnem, Nōn* 7:27 / *Nūnis* (r4) | נוֹן (holem, here only) | **kept** (r4) | 1554 *Nonem. Non*; the Hebrew of this verse has holem, so the *ō* is the Hebrew's |
| *Salphādus* 7:15 / *Salphaādus* (r4) | צְלָפְחָד | **kept** | 1554 *Salphadus* twice: Castellio's; the *ā* the qamets of *-chād*, as the settled stem's |
| *Gūnis* 7:13 / *Cūnī* (r4) | גּוּנִי · Γωνί | **kept** | 1554 *Gonis* (the Greek's ω); 1738's *Gunis* is the Hebrew's shureq and the settled *Cūnī*'s vowel: 1738 kept |
| *Jazīēl* 7:13 / *Jaseēl-* (r4) | יַחְצִיאֵל | **kept** | 1554 *Iaziel*; this verse's Hebrew has hireq-yod (Genesis's יַחְצְאֵל has not) |
| *Barīa* / *Berīa* (r4) | בְּרִיעָה | **kept** | 1554 *Baria* (7:23, 7:30, 8:13): Castellio's spelling here |
| *Suphimus, Huphimus* 7:12 (r4) | שֻׁפִּם, חֻפִּם | **kept unmarked**; 7:15 dative ***Suphimō, Huphimō*** | qubbuts, hireq: no long vowel (Num 26:39's *Sūphāmō* is another Hebrew form); the datives take *-ō* |
| *Bōchris* 8:38 / *Bochris* (r4) | בֹּכְרוּ | **kept** | another man and another Hebrew name than 2 Sam 20's Bichri (בִּכְרִי); 1554 *Bochris* here, *Bochrus* 9:44 |
| *Cīm* 8:33, 9:39 (r4, brief) | | **kept** | Castellio's accusative (1554 both times), as r4 |
| *Jeūsum* 8:39 / *Jeus* 1:35, 7:10 (N1) | יְעוּשׁ; 7:10 Kethiv יעיש | **kept** | three men; 8:39's Hebrew is pointed (shureq), 7:10's is an unpointed Kethiv (nothing read from it, as N1's *Odujās*), 1:35 follows Gen 36:18 |
| *Somerum* 7:32 (the row r4 never wrote) | שׁוֹמֵר | ***Sōmērum***, 7:34 ***Sōmēr*** | the settled *Sōmēris* (2 Kgs 12:21); 7:34's *Somer* is the same man (Castellio's one spelling, 1554 too), so one form, though the Hebrew there writes שָׁמֶר: hard call 2 |
| *Melchīsūam* 8:33, 10:2 / *Malchīsūam* (r5) | מַלְכִּישׁוּעַ | **kept** | 1554 *Melchisuam* both times and *Malchisuam* 9:39: Castellio's two spellings, as N1's *Esron*/*Hesron* |
| the heroes against 2 Sam 23 (r5) | | **kept as printed** | *Odollam, Capselensis, Hachmonis, Sammothus Harorius, Phalonius, Iccis, Heledus, Sobbochais*: all in 1554. Only 11:36 *Mecheratensis*, 11:37 *Hezro* (1554 *Hesro*, as 2 Sam's *Hesrais*) and 12:3 *Anathotenses* are 1738's: draft fixes 9–11 |
| *Achōīta* 11:12 / *Ahōhēnsis* 11:29 (r5) | הָאֲחוֹחִי | **kept** | both in 1554: two coinages of Castellio's, *-īta* long as *Bēthlehemīta*, *Netōphātīta* |
| *Jōzābādus* 12:4, 12:20 / *Jōsābādus* 12:20 (r5) | יוֹזָבָד | **kept** | 1554 has both, the second Jozabad of 12:20 spelled with *s*: Castellio tells the two men apart |
| *Gadītīs* / *Gadīnī* (r5) | | **kept** | 1554 *Gaditis*; the book's *Gadītæ, -ārum, -ās* (5:11–26) |
| *Gedudā* 12:7 (r5) | הַגְּדוֹר | ***Gedulā*** | draft fix 12: 1554 *Gedula* |
| *Jābēsam, Jābēsæ* 10:12 (r5) | יָבֵשׁ | **kept** | 1554 *Iabesam, Iabesæ*: Castellio's first declension here beside the settled *Jābe*; the marks Jabesh's |
| the œ/æ step (brief) | | 7:6 ***Jadīaēl***, 7:10, 7:11 ***Jedīaēlis*** | Jediael, *Jedi-a-ēl*: the only false joins left in 6–12 (r3, r5 undid *Jōēlis*, *Arōērēnsis*, *Jedīaēl* 11:45, *Jōezer*, *Jōēla*; r4 *Eliōēnais*, *Elioēnais*). *Jethræus, Salathæus, Amāsæus, Hettæus* are Castellio's *-æus* adjectives, rightly joined |

## Other calls

| Name | Hebrew | Decided | Why |
|---|---|---|---|
| *Zarajas* 6:6 | זְרַחְיָה | ***Zarajās*** | unsettled nominative: call 2, as N1's *Phadajās* |
| *Nathanias* 9:15 | מַתַּנְיָה | ***Nathaniās*** | the same; as 25:2 *Nathaniās* (r9) |
| *Iddo, Iddonis* 6:21 | עִדּוֹ (holem) | ***Iddō, Iddōnis*** | Castellio's *-o, -ōnis* declension, long as *Solomō, -ōnis* and *Mellōne* |
| *Amasais* 6:25, 6:35 | עֲמָשַׂי (qamets) | ***Amāsais*** | the same Hebrew name as r5's *Amāsæus* (12:18) and the settled *Amāsa*; *-ais* unmarked |
| *Michaēlis* 6:40 | מִיכָאֵל | ***Michāēlis*** | N1's note: one form with *Michāēl* (7:3, 8:16, 12:20) and N1's 5:14 |
| *Gabāæ* 8:6 | גֶבַע | ***Gabaæ*** | Geba, not Gibeah; unmarked as r3's *Gabaa* 6:60 (the preview took Gibeah's settled marks) |
| *Abigabaōn* 8:29 | אֲבִי גִבְעוֹן | ***Abīgabaōn*** | *Abī-* as every settled *Abī-* name (r4 marked only the *-ōn*) |
| *Meribbaal(em)* 8:34, 9:40 | מְרִיב בַּעַל | ***Merībbaal, Merībbaalem*** | hireq-yod on Castellio's *i*; *-baal* unmarked as the settled *Baal*. *Esbaalem* (אֶשְׁבַּעַל, segol, patah) rightly unmarked (r4's question) |
| *Ahazus* 8:35–36 / *Achazus* 9:41–42 | אָחָז | kept unmarked | 1554 both; unmarked as the settled king *Achazus* (2 Kgs 16) |
| *Arādus* 8:15 / settled *Aradus* (Num 21:1) | עֲרָד | kept (r4) | a man, not the town; the town's settled form is from Numbers, unmarked |
| *Merājōth-*, *Baasējæ*, *Barājās*, *Jōjārībus* (merged rows of r3, r4) | | the preview's *Merajōth-*, *Baasejæ*, *Barajās*, *Jojārībus* | propose leaves the vowel before *j* unmarked (`macronize.finish`, as the settled *Banajas*, *Ajālōnem*, *ejus*), so seven merged rows (6:6, 6:7, 6:40, 6:52, 8:21, 9:10, 9:11) never reach the preview. The preview is right; the rows can be dropped at the merge. No row written |

## Hard calls (for Nathan)

1. **1738's corrections of 1554 kept** (the list above: *Obadias* for *Abdias*, *Gunis*, *Beserem*, *Nadabus*,
   *Iabenses*, *Eliaba*, *Tiziensis* …): where a later editor brought Castellio's spelling to the Hebrew or to the
   settled form, 1738 stands, as N1 kept *Hesron*, *Mesechus*. Only 11:37 *Hezro* is proposed back to 1554's *Hesro*,
   because the settled 2 Sam 23:35 has *Hesrais* for the same man; drop fix 10 to keep 1738's *z* (as 11:45
   *Tiziensis* is kept).
2. **7:34 *Sōmēr*** follows the man (7:32 *Sōmērum*, שׁוֹמֵר) where the Hebrew of 7:34 writes him שָׁמֶר (qamets,
   segol). Say if the verse's own Hebrew should win (then 7:34 stays *Somer*).
3. **Fixes 6, 8, 9, 10, 12 (*Gedula*) are low priority**: 1738's letters there are not wrong in themselves; each
   restores Castellio's 1554 spelling for one form in the book. *Gedula* in particular is no nearer the Hebrew
   (Gedor) than 1738's *Geduda*.
4. **12:29 *saulinæ domus*** (1738) against 1554 *Saulini generis*: a change of wording, not of a name, left as
   printed; for `docs/editions.md`.

## For the names reader N3 (13–29)

- *Michaēlis* 27:18 → *Michāēlis* (N1's 5:14 and this 6:40).
- *Sabadiās* 26:2 (another Zebadiah): look at 1554 (canvas 236–237) for *Zabadias*, as 12:7.
- *Suphīmō* 26:16 (Shuppim, שֻׁפִּים, hireq-yod there) against this book's *Suphimus, Suphimō* 7:12, 7:15 (שֻׁפִּם
  without yod): both follow their verse's Hebrew.
- *Hacmōnis* 27:32 against 11:11 *Hachmōnis* (1554 *Hachmonis* here); *Ahōhīta* 27:4 against 11:12 *Achōīta*, 11:29
  *Ahōhēnsis*; *Anāthōthēnsis* 27:12 matches fix 11; *Jōsābādus* 26:4.
- No merged row with a macron before *j* reaches the preview (above): leave such vowels unmarked.

## Report

- **Rows**: 31 in `names2-forms.tsv`: 11 in ch. 6, 9 in ch. 7, 3 in ch. 8, 3 in ch. 9, none in ch. 10, 2 in ch. 11, 3
  in ch. 12; 12 override merged rows, 19 replace preview forms. Eleven rows assume the draft fixes.
- **Draft fixes proposed** (each against 1554 read on the page): *Jeathrais* (6:21), *Malluchi* (6:44, low),
  *Dabratham* (6:72), *Anemam* (6:73), *Mephaatham* (6:79), *Japhletum* (7:32, low), *Jemnam* (7:35), *Azmotum*
  (8:36, low), *Mecherathensis* (11:36, low), *Hesro* (11:37, low), *Anathothenses* (12:3), *Zabadias* and *Gedula*
  (12:7; *Gedula* low).
- **For Nathan**: calls 1 (1738's corrections kept; *Hesro*), 2 (*Sōmēr* 7:34), 3 (the low-priority fixes), 4 (12:29
  wording).
