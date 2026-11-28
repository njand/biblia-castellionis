# 1 Chronicles 13–29: one form per person, place and people (names reader N3, 2026-11-27)

Every capitalized word of chapters 13–29 in `text/draft/1CH.preview.usfm` (the draft with r6–r10's rows merged in
`data/decisions/1Chr.forms.tsv`, and N1's and N2's rows applied by script for the comparison) that is not also a common
word was grouped by its unmarked stem (about 380 groups) and checked against the settled text (every `text/*.usfm`
through `data/gold/`: chiefly 2 Sam 5–24, 1 Sam 31, Exod 6, Num 3, 26, Josh 21 and 2 Kings) and against the same stem
in chapters 1–12, then the Hebrew (WLC), in N1's, N2's and 2 Kings' order (`names1.md`, `names2.md`,
`2kgs1-25-phase2/names.md`): settled form, the Hebrew vowel (qamets, tsere, holem, shureq, hireq-yod long; decision
52), gentile adjectives with the founder's marks and the suffix's quantity, unsettled nominatives in *-as* with *-ās*
(1 Kings call 2), names on the Hebrew alone marked only where Castellio's vowel is the Hebrew's (2 Kings call 4).
N1's and N2's notes for N3 were followed (*Michāēlis* 27:18, *Eliāsībō* 24:12; *Sabadiās* 26:2, *Suphīmō* 26:16,
*Hacmōnis* 27:32, *Ahōhīta* 27:4 looked up in 1554, below).

**1554 read on the page.** As N1 and N2 did, the 1554 pages (MDZ bsb10196330) were read for the whole of chapters
13–29: canvas 230 (column 432, 12:39–13:14), 231 (433–434, 14:1–16:5), 232 (435–436, 16:5–17:20), 233 (437–438,
17:21–20:1), 234 (439–440, 20:1–22:8), 235 (441–442, 22:8–24:6), 236 (443–444, 24:6–26:22), 237 (445–446,
26:23–28:5), 238 (447–448, 28:5–29:19) and 239 (449, 29:20–30), on the cached 1200-px pages
(`sources/mdz-1554/t230.jpg` … `t239.jpg`), with zoomed crops from the IIIF image service (saved only in the session's
scratchpad) of 14:1–11, 15:1–11, 15:17–21, 18:8, 19:18, 23:7–11, 23:16–20, 24:1–5, 24:7–18, 24:20–27, 25:1–4,
25:9–20, 26:1–7, 26:10–11, 26:14–17, 27:2–10 and 27:25–30. The rest was read on the 1200-px page only (*overview*
below). Where 1554 has the spelling 1738 prints, it is Castellio's own and is kept (decision 58). Where 1738 changes a
letter against 1554 and the Hebrew (or the settled form), a draft fix is proposed; where 1738's change gives the
Hebrew or the settled form, 1738 is kept, as N2 did.

**Output**: `names3-forms.tsv`, **16 rows**, only where the decided form differs from the preview: 7 replace preview
forms (5:7, 16:37, 21:22, 24:26, 24:27, 27:18, 27:21); 2 override merged rows by the merge itself (the same letters:
r9's *Eliasībō* 24:12, r10's *Ammizābādō* 27:6); 7 replace merged rows whose letters a draft fix changes, so those
merged rows are to be dropped by hand (r6's *Elīphālethus* 14:5, 14:7, *Baalpharazīmum* 14:11, *Jejēlem* 15:18,
*Jejēl* 15:21, 16:5; r9's *Happisēfō* 24:15). One row (5:7 *Jeīēl*) lies in N1's
chapters: the same name as 15:18–16:5, written there so the book has one form; drop it with fix 3 if fix 3 is not
taken. Every row's form, unmarked (case-, j/i- and æ-blind), spells a word of its verse in `text/draft/1CH.usfm`
(checked by script), except the three that need a letter the draft lacks: 14:5, 14:7 *Elīphāletus* (fix 1) and 24:15
*Happisēsō* (fix 5). Five more need their fix for the right letters though the check passes: 14:11 *Baalpharasīmum*
(the first copy already matches; fix 2 brings the second to it) and the *Jeīēl* rows 5:7, 15:18, 15:21, 16:5 (fix 3:
`propose` keeps the draft's *j*, so without the fix the rows would mark *Jejel*). **Apply the fixes before merging
these rows.** No other file written.

The printed text (`text/orig/1CH.usfm`) keeps 1738's spellings whatever is decided here.

## Proposed draft fixes

Each old string was checked by script to occur once in its verse of `text/draft/1CH.usfm` (on one line of the file).
Fixes 1, 2, 4 and 5 restore 1554's letters (1738 departs, `text/orig/1CH.usfm`); fix 3 is the draft's *i/j* only.

1. **14:5, 14:7** *Eliphalethus* → *Eliphaletus*: the son of 2 Sam 5:16. 1554 prints *Eliphaletus* at 14:5 and
   *Eli-/phaletus* at 14:7 (canvas 231, column 433, zoomed); the settled *Elīphāletus* (2 Sam 5:16) and r2's
   *Elīphāletum* (3:6, 3:8). 1738's *-th-* twice is its own. Then the forms rows *Elīphāletus* ×2; r6's
   *Elīphālethus* rows (14:5, 14:7) can be dropped. (Castellio gives 14:5's Elpalet the same name as 14:7's Eliphelet,
   1554 too: kept, as r6 left it.)
    **Apply:** `1Chr.14.5` la: `Elisua, Eliphalethus,` → `Elisua, Eliphaletus,`
    **Apply:** `1Chr.14.7` la: `Beeliada et Eliphalethus.` → `Beeliada et Eliphaletus.`
2. **14:11** the second *Baalpharazimum* → *Baalpharasimum*: 1554 prints *Baalpharasimum* both times (canvas 231,
   column 433, zoomed: *ad Baalpharasimum profectos … locus ille Baalpharasimum est appellatus*), as the settled
   2 Sam 5:20 (twice). Then the forms row *Baalpharasīmum*; r6's *Baalpharazīmum* row can be dropped.
    **Apply:** `1Chr.14.11` la: `locus ille Baalpharazimum est` → `locus ille Baalpharasimum est`
3. **5:7, 15:18, 15:21, 16:5** *Jejel(em)* → *Jeiel(em)* (low priority; the draft's *i/j*, not a word): Jeiel
   (יְעִיאֵל, *ye-ʿî-ʾēl*, three syllables, the hireq-yod a vowel). Castellio prints *Ieiel* (1738 and 1554 alike,
   canvas 231, columns 433–434), which the draft's *i → j* step made *Jejel*, as if two syllables. The settled books
   write a vowel *i* between vowels as *ī*, not *j* (*Jāīr*, *Jāīris*, Deut 3:14, Judg 10:3; this book's *Jāīrem* 2:22,
   *Jāīris* 20:5). Then the forms rows *Jeīēl*, *Jeīēlem*; r6's *Jejēlem*, *Jejēl* (15:18, 15:21, 16:5) can be
   dropped. Drop this fix (and my four rows) to keep r6's reading of Castellio's *-iel* as *-jēl*.
    **Apply:** `1Chr.5.7` la: `princeps Jejel et` → `princeps Jeiel et`
    **Apply:** `1Chr.15.18` la: `Obededomum et Jejelem` → `Obededomum et Jeielem`
    **Apply:** `1Chr.15.21` la: `Obededomus, Jejel et Azazias` → `Obededomus, Jeiel et Azazias`
    **Apply:** `1Chr.16.5` la: `ab eo. Jejel autem,` → `ab eo. Jeiel autem,`
    **Apply:** `1Chr.16.5` la: `et Jejel instrumentis` → `et Jeiel instrumentis`
4. **18:8** *Thebatha* → *Tebatha* (low priority): Tibhath (טִבְחַת, tet). 1554 prints *ex Tebatha, & Chune* (canvas
   233, column 437, zoomed); 1738's *Th* is its own and has no ground in the Hebrew's *ṭ*. No forms row needed (unmarked,
   as r7 left it).
    **Apply:** `1Chr.18.8` la: `Tum ex Thebatha et Chune,` → `Tum ex Tebatha et Chune,`
5. **24:15** *Happisefo* → *Happiseso*: Happizzez (הַפִּצֵּץ, tsade). 1554 prints *Happiſeſo* with two long s
   (canvas 236, column 443, zoomed); 1738's *f* is the long *ſ* misread, against the Hebrew. Then the forms row
   *Happisēsō*; r9's *Happisēfō* row can be dropped.
    **Apply:** `1Chr.24.15` la: `decima octava Happisefo,` → `decima octava Happiseso,`

## 1738 against 1554 in chapters 13–29 (for `docs/editions.md`)

Read on zoomed crops unless marked *(overview)*.

- **1738 departs, a fix proposed** (above): 14:5, 14:7 *Eliphalethus* (1554 *Eliphaletus*); 14:11 the second
  *Baalpharazimum* (*Baalpharasimum*); 18:8 *Thebatha* (*Tebatha*); 24:15 *Happisefo* (*Happiseso*).
- **1738 departs and is kept** (its form is the Hebrew's or the settled books', or one form for one man where 1554 has
  two): 15:7 *Gersomiis* (1554 *Gersonijs*; Gershom, גֵּרְשׁוֹם); 15:8, 15:11 *Semaiam, Semaia* (*Semeiam, Semeia*;
  Shemaiah, שְׁמַעְיָה, patah: hard call 2); 15:21 *Macneias* (*Machneias*, beside 15:18 *Macneiam* in both editions);
  19:18 *Sophacumque* (*Sophachumque*, beside 19:16 *Sophacus* in both: one form for the man); 24:1, 24:2 *Ithamarus*
  (*Ithamar*), 24:3, 24:5 *Ithamaro* (*Ithamare*), 24:4 *Ithamari* (*Ithamaris*), 24:6 *Ithamaro* (*Ithamari*): the
  settled *Īthāmārus, Īthāmārō* (Num 3:4, Lev 10:16); 24:3, 24:6 *Achimelechus* (*Abimelechus*; Ahimelech, אֲחִימֶלֶךְ,
  the settled *Achīmelechus*, 1 Sam 21–22; 18:16 *Abimelechō* is Abimelech in the Hebrew too and both editions); 26:3
  *Ioannes* (*Iohãnes*; *Jōhannēs* either way, decision 37); 26:7 *Obed* (*Obedus*; the settled *Ōbēd*); 27:19
  *Nephthalensis* (*Nephthaliensis* *(overview)*, as N2's 12:34, 12:40); 27:29 *Saphatus* (*Sophatus*, zoomed;
  Shaphat, שָׁפָט, the settled *Sāphātus*, Num 13:5, and this book's 3:22, 5:12).
- **Capitals**: 1554 prints *Leedaniarum* (23:9) and *Leuitica* (23:14) with capitals where 1738 has lower case; r8's
  capitals agree.
- **The same in both, so Castellio's own** (kept, decision 58): 13:5 *Cariathiarimo*, 13:7 *Haione*, 13:9 *Chidonis*
  *(overview)*; 14:4–7 *Sammua, Sobabus, Iebahar, Elisua, Noga, Naphegus, Iaphia, Elisama, Beeliada*; 15:17 *Cusaiæ*;
  15:18 *Iaazielis, Semiramothum, Iehielem, Vnnim, Maaseiam, Mathathiam, Eliphaleum, Macneiam*; 15:20 *Oziel*; 15:24
  *Sechenias, Iosaphatus, Amasæus, Iehias*; 16:5–6 *Ieiel, Iaziel* *(overview)*; 18:9–10 *Thous, Thoo*, 18:16 *Susa*,
  19:16 *Sophacus*, 19:6–7 *ex Syria Maacham … rege Maacha*, *Medabam* *(overview)*; 20:4–5 *Sobocheus Husathensis
  Saphaim*, *Goliæ fratrem Gethæum* *(overview)*; 21 *Ornan, Ornanis, Ornani* *(overview)*; 23:7–11 *Leedan, Zethamus,
  Solomithus, Haziel, Iahathus, Ziza, Iaus, Baria*; 23:16–20 *Sabuel, Rohobias, Ierias, Iahaziel, Iecameamus, Micha,
  Iesia* (nominative without *-s*); 24:7–18 every name (*Ioiaribo … Mijamini, Hacozo, Eliasibo, Iesebeabo, Emmero,
  Heziro, Phethaiæ, Hezecheli, Gamuli, Maaziæ*); 24:20–27 *Subael, Iehedeias, Solomothus, Solomothi, Samir, Iaaziæ
  Beno, Sohamus, Hebris*; 24:30 *Ierimothus* *(overview)*; 25:2–4 and 25:9–31 every name (*Asarela, Seris, Boccias,
  Ieremothus, Hananis, Eliatha, Giddalthis, Romamthiezer, Iosbecassa, Mallothis, Hothir, Mahaziothus; Isaari, Azareli,
  Subaeli, Ieremotho, Romamthiezero*); 26:1–7 *Coranis, Meselemias, Iediael, Sabadias, Iathniel, Elioenais, Iosabadus,
  Ioa, Sachar, Phollethais, Othnis, Raphael, Elzabadus, Elius, Samachias*; 26:10–11 *Hosa, Semrim, Tebaliam*; 26:16
  *Suphimo*; 26:21 *Leedane Gersonita*; 26:24 *Sebuel*, 26:25 *Rahabias, Zechris* *(overview)*; 26:31–32 *Iedias,
  Iediæ* *(overview)*; 27:2–15 the heroes (*Iasobeamus Zabdielis, Phare, Dodais Ahohita, Macelotho, Ammizabado, Zabadia,
  Samahothus Iazeraensis, Accis, Phalloniensis*; *Sobachais Husathita Zaranus, Iemini, Netophathita, Banaas
  Pharathonius, Heldais, Othonielinus* *(overview)*); 27:16–22 *Zichris, Camuelis, Amris, Iesmaias, Ieremothus,
  Azrielis, Hosea, Iaddo, Iasiel, Azarel* *(overview)*; 27:25–31 *Asmothus Adielis, Ezris, Chelubi, Siphmius, Gederiensis,
  Setrais Saronius, Adlais, Obil, Iadias Meronothensis*, *Iazis Hagarenus* *(overview)*; 27:32–33 *Hacmonis, Chusæus
  Arachius* *(overview)*; 29:4 *ophiriensis* lower case *(overview)*.

## The readers' questions

| Name | Hebrew | Decided | Why |
|---|---|---|---|
| *Baalpharazīmum* 14:11 (r6) | בַּעַל פְּרָצִים | ***Baalpharasīmum*** | fix 2: 1554 *Baalpharasimum* both times, as the settled 2 Sam 5:20 |
| *Elīphālethus* 14:5 (r6) | אֶלְפָּלֶט, אֱלִיפָלֶט | ***Elīphāletus*** both | fix 1: 1554 *Eliphaletus* both times; one name for both sons is Castellio's (1554), kept; the settled 2 Sam 5:16 form |
| *Secheniās* 15:24 (r6) | שְׁבַנְיָהוּ | **kept** | 1554 *Sechenias*: Castellio's spelling (as for Shecaniah 3:21, 24:11) |
| *Jejēl* 15:18–16:5 (r6) | יְעִיאֵל | ***Jeīēl, Jeīēlem*** (fix 3, low) | Castellio's *Ieiel* is three syllables with the Hebrew's hireq-yod; the draft's *j* goes (as the settled *Jāīr*); or keep r6's *Jejēl* by dropping fix 3 |
| *Āsāphus* (r6) | אָסָף | **marked** throughout; 16:37 ***Āsāphum*** | the settled *Āsāphī* (2 Kgs 18:18); 16:37 the only one left unmarked |
| *Thōus/Thōō* 18:9–10 (r7) | תֹּעוּ | **kept** | 1554 *Thous, Thoo*: Castellio's Chronicles name beside 2 Samuel's *Thōis*; the *ō* the same |
| *Sōphacus* 19:16, 19:18 (r7) | שׁוֹפַךְ | **kept** | 1554 *Sophacus* (19:16), *Sophachumque* (19:18); 1738 made the two one (*Sophacumque*), kept: one form for the man. Beside 2 Sam 10:16 *Sōbachus*: Castellio's spelling here |
| *Sobocheus* 20:4 (r7) | סִבְּכַי | **kept** unmarked | 1554 *Sobocheus*; beside the settled *Sobochæus* (2 Sam 21:18), as printed |
| *Saphaim*, *Goliæ* 20:4–5 (r7) | | **kept** | 1554 *Saphaim*, *Goliæ fratrem Gethæum* *(overview)*: Castellio's Chronicles spellings |
| *Chūne* 18:8 (r7) | כּוּן | **kept** | shureq; 1554 *Chune* |
| *Thebatha* 18:8 | טִבְחַת | ***Tebatha*** (fix 4, low) | 1554 *Tebatha* |
| *Jaūs* 23:10–11 (r8) | יְעוּשׁ | **kept** | 1554 *Iaus* twice; read *Ja-ūs* with the Hebrew's shureq, as N2 kept r4's *Jeūsum* (8:39); undeclined |
| *Jesia* 23:20 (r8) | יִשִּׁיָּה | **kept** unmarked | 1554 *secundus Iesia.* (zoomed): Castellio's first-declension nominative here beside *Jesiās* (24:21, 24:25) |
| *Ornan* (r8) | אָרְנָן | **kept** unmarked | 1554 *Ornan, Ornanis, Ornani* *(overview)*; the final qamets left short as the settled *Nāthan*; qamets hatuf first |
| *Leedan* (r8) | לַעְדָּן | **kept** unmarked | 1554 *Leedã, Leedanis, Leedaniarum* (zoomed); patah, and the final qamets short as *Ornan* |
| *Jedias, Jediæ* 26:31–32 (r9) | יְרִיָּה | **kept** | 1554 *Iedias … Iediæ* *(overview)*: Castellio's own *d* (or his first printer's), not 1738's; *Jeriās* 23:19, 24:23 for the same man, as printed. For the notes readers if wanted |
| *Solomothus/Solomithus* (r9) | שְׁלֹמוֹת, שְׁלוֹמִית | **kept** | 1554 *Solomothus, Solomothi* (24:22) and *Solomithus* (23:9, 23:18; 26:25–28 *(overview)*); each marked by its spelling (r8, r9) |
| *Rahabias/Rohobias* (r9) | רְחַבְיָה | **kept** | both in 1554 (23:17 zoomed, 24:21 zoomed, 26:25 *(overview)*) |
| *Jeremothus* 25:4 (r9) | יְרִימוֹת (25:22 יְרֵמוֹת) | **kept** *Jerēmōthus* | 1554 *Ieremothus*, *Ieremotho* (25:22); one form for the man, marked by 25:22 (r9) |
| *Isaari* 25:11 (r9) | יִצְרִי | **kept** *Isaārī* | 1554 *Isaari*: Castellio's name for Izri (25:3 *Seris*), spelled as *Isaar*, so marked as *Isaār* (r9) |
| *Emmero* 24:14 / *Immēris* 9:12 (r9) | אִמֵּר | **kept** | 1554 *Emmero*: Castellio's two spellings |
| *Sebuel* 26:24 / *Sabuel* 23:16, 25:4 (r9) | שְׁבֻאֵל / שְׁבוּאֵל | **kept** *Sebūēl* | 1554 *Se-/buel* *(overview)* and *Sabuel* (zoomed): Castellio's two spellings; 26:24's Hebrew writes the *u* defectively (qubbuts), but it is the same man as 23:16 (shureq), so r9's *ū* stays |
| the *-ān-* adjectives (r9) | | ***-ānus* long**; *Cōran-* short | the settled *-ānus* adjectives are long (*Issāchariānus*, *Isaāriāna*, *Gethānus*, *Jōvānus*, *Abīezeriānōrum*, *Zarāna*), so *Āsāphānōrum*, *Amrāmānīs*, *Ōbēdedōmānī*, *Eleāzariānīs* stand. The one exception is the settled *Cōranæ* (Exod 6:24), which r4, r5, r9 followed (*Cōranī*, *Cōranus*, *Cōranīs* 9:19, 9:31, 12:6, 26:1, 26:19): kept, as the settled form of this very word. Hard call 1 |
| *Camūēlis* 27:17 (r10) | קְמוּאֵל | **kept** | shureq; the settled *Camūēl* (Num 34:24); Gen 22:21 *Camuēlem* is the other settled spelling |
| *Jeremōthus* 27:19 / *Jerēmōthus* (r10) | יְרִימוֹת / יְרֵמוֹת | **kept** | different men: Castellio's *e* is the Hebrew's tsere only for Jeremoth; 27:19's Jerimoth gets the *ō* alone (call 4). The book's *Jerimōthus* (7:7, 12:5, 24:30) leave the *i* unmarked as the settled place *Jerimōth* |
| *Jemīnī* 27:12 (r10) | | **kept** | 1554 *Iemini prognatus*; the settled *Jemīne prōgnātī* (Judg 19:16), *Jemīnis* (Judg 3:15): the stem's *ī*; the ablative *-ī* r10's call |
| the heroes of ch. 27 as printed (r10) | | **kept** | every one in 1554 (27:2–10 zoomed, 27:11–15 *(overview)*): *Jasobeamus, Dōdais Ahōhīta, Samahothus, Accis, Phallōniēnsis, Sobachais, Banaas, Heldais, Netōphāthīta* |
| *Asmothus*, *Arachius* (r10) | עַזְמָוֶת, הָאַרְכִּי | **kept** unmarked | 1554 *Asmothus* (zoomed), *Arachius* *(overview)*; beside the settled *Azmavethus*, *Archīta* |

## Other calls

| Name | Hebrew | Decided | Why |
|---|---|---|---|
| *Michaēlis* 27:18 | מִיכָאֵל | ***Michāēlis*** | N1's and N2's note: one form with *Michāēl* (5:13, 7:3, 8:16, 12:20), *Michāēlis* (5:14, 6:40) |
| *Eliasībō* 24:12 | אֶלְיָשִׁיב | ***Eliāsībō*** | N1's *Eliāsībus* (3:24; N1's note) |
| *Ammizābādō* 27:6 | עַמִּיזָבָד | ***Ammīzābādō*** | *-mî-* is hireq-yod, long (decision 52), as the settled *Ammīnādābus* (עַמִּינָדָב) |
| *Beno* 24:26–27 | בְּנוֹ | ***Benō*** | holem; undeclined as N2's *Iddō* |
| *Jaddo* 27:21 | יִדּוֹ | ***Jaddō*** | holem; Castellio's *a* is not the Hebrew's hireq, so the *ō* only, as N2's *Iddō* |
| *cœrceātur* 21:22 | | ***coerceātur*** | not a name: the preview's ligature step joined *co-erceō* (the settled *coerceat*, *coercendum*); the only false join left in 13–29. The names readers' earlier rows (r6–r10: *Jōēlem*, *Jōēlis*, *Sūbāēl*, *Jedīaēl*, *Eliōēnais*, *Nathanaēlis*, *Jazeraēnsis*, *Ismaēlīta*) undid the others; the *-æus* adjectives (*Amāsæus*, *Gethæum*, *Chūsæus*, *Cerēthæōrum*, *Phelethæōrumque*) are Castellio's ligatures, rightly joined |
| *Sabadiās* 26:2 | זְבַדְיָהוּ | **kept** | N2's question: 1554 prints *Sabadias* here (canvas 236, column 444, zoomed), unlike 12:7's *Zabadias*: Castellio's own |
| *Suphīmō* 26:16 | שֻׁפִּים | **kept** | 1554 *Suphimo* (zoomed); hireq-yod in this verse (N2) |
| *Hacmōnis* 27:32 / *Hachmōnis* 11:11 | | **kept** | 1554 *Hacmonis* here *(overview)*, *Hachmonis* at 11:11 (N2); the settled *Hacmōnis* (2 Sam 23:8) |
| *Ahōhīta* 27:4 / *Achōīta* 11:12, *Ahōhēnsis* 11:29 | הָאֲחוֹחִי | **kept** | 1554 *Ahohita* (zoomed): a third coinage of Castellio's |
| *Semajam, Semajā* 15:8, 15:11 | שְׁמַעְיָה | **kept** (1738) | see hard call 2 |
| *Hajōne* 13:7 / settled *Ahiōne* (2 Sam 6:3) | אַחְיוֹ | **kept** | 1554 *Haione* *(overview)*: Castellio's spelling here; the *ō* the same |
| *Naphegus* 14:6 / settled *Nephegus* | | **kept** unmarked | 1554 *Naphegus* (zoomed) |
| *Beno*, *Jaddo* and the vowel before *j* | | | no row marks a vowel before *j*: `propose` leaves it unmarked (N2), and *Jeīēl* (fix 3) has no *j* |

## Hard calls (for Nathan)

1. **The *-ān-* adjectives.** Every settled *-ānus* adjective has a long *ā* except *Cōranæ* (Exod 6:24), so 1
   Chronicles has long *Āsāphānōrum*, *Amrāmānīs*, *Ōbēdedōmānī* beside short *Cōranī*, *Cōranus*, *Cōranīs* (9:19,
   9:31, 12:6, 26:1, 26:19), which follow Exod 6:24. One rule would mean a proposal against the settled Exod 6:24
   (*Cōranæ* → *Cōrānæ*) and five forms rows here (*Cōrānī*, *Cōrānus*, *Cōrānī*, *Cōrānīs* ×2). Not written: say if
   wanted.
2. **15:8, 15:11 *Semaiam, Semaia*** (1738) against 1554 *Semeiam, Semeia*: 1738's *a* is the Hebrew's patah, so it is
   kept as a correction, but the book spells other Shemaiahs both *Semej-* (3:22, 24:6, 26:4–7, as 1554 here and the
   settled *Semejæ*, 1 Kgs 12:22) and *Samaj-* (4:37, 5:4, 9:14, 9:16). Say if 1554's *Semeiam, Semeia* should come
   back (then draft fixes `1Chr.15.8` la: `Ex Elisaphaniis Semajam` → `Ex Elisaphaniis Semejam` and `1Chr.15.11` la:
   `Joele, Semaja,` → `Joele, Semeja,`; each old string checked to occur once in its verse).
3. **Fix 3, *Jeiel*.** The draft's *Jejel* reads Castellio's *Ieiel* as two syllables; the Hebrew and the settled
   *Jāīr* say three. Low priority: say if the draft's *j* should stand (then drop fix 3 and the four *Jeīēl* rows, and
   r6's *Jejēl* rows stay).
4. **Fix 4, *Tebatha*,** is low priority: 1738's *Th* is not wrong in itself, only not Castellio's.
5. **1738's corrections kept** (the list above: *Gersomiis*, *Ithamarus*, *Achimelechus*, *Obed*, *Saphatus*,
   *Sophacumque* …): as N2's call 1, where a later editor brought Castellio's spelling to the Hebrew or the settled form,
   1738 stands.

## Report

- **Rows**: 16 in `names3-forms.tsv`: 1 in ch. 5 (with fix 3), 3 in ch. 14, 2 in ch. 15, 2 in ch. 16, 1 in ch. 21,
  4 in ch. 24, 3 in ch. 27; none in 13, 17–20, 22–23, 25–26, 28–29. 7 replace preview forms, 2 override merged rows
  by the merge, 7 replace merged rows to be dropped by hand.
  Eight rows assume the draft fixes (14:5, 14:7, 14:11, 24:15; and 5:7, 15:18, 15:21, 16:5 with fix 3).
- **Draft fixes proposed**: *Eliphaletus* (14:5, 14:7), *Baalpharasimum* (14:11), *Jeiel* (5:7, 15:18, 15:21,
  16:5 ×2; low), *Tebatha* (18:8; low), *Happiseso* (24:15). All but fix 3 restore 1554's letters.
- **Merged rows to drop** once the fixes are applied: `1Chr.14.5 Elīphālethus`, `1Chr.14.7 Elīphālethus`,
  `1Chr.14.11 Baalpharazīmum`, `1Chr.15.18 Jejēlem`, `1Chr.15.21 Jejēl`, `1Chr.16.5 Jejēl` (r6), `1Chr.24.15
  Happisēfō` (r9). The overrides of `1Chr.24.12 Eliasībō` (r9) and `1Chr.27.6 Ammizābādō` (r10) happen by the merge.
- **For Nathan**: calls 1 (*-ān-* rule and Exod 6:24), 2 (*Semaia*), 3 (*Jeiel*), 4 (*Tebatha*), 5 (1738's
  corrections kept).
