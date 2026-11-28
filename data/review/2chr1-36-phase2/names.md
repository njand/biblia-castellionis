# 2 Chronicles: one form per person, place and people (names reader, 2026-11-26)

Every capitalized word of `text/draft/2CH.preview.usfm` (the draft with r1–r11's rows merged in
`data/decisions/2Chr.forms.tsv`) that is a name or a name's adjective was grouped by its unmarked key (598 keys; the
common words that open a sentence set aside) and checked against the settled text (`data/gold/`, every settled book
through 2 Kings and the NT), then Gaffiot (`pipeline latin macron`), the Greek (Brenton) and the Hebrew (WLC; OSHB's
proper-noun tags to find the names, Qere where it has one), in 2 Kings' order (`2kgs1-25-phase2/names.md`): settled
form, Gaffiot, the Greek's η/ω, the Hebrew vowel (qamets, tsere, holem, shureq, hireq-yod long; decision 52). 2 Chronicles
retells Kings, so a person or place of Kings takes Kings' settled form. Gentile adjectives take the founder's marks and
the suffix's quantity. Unsettled nominatives in *-ias* take *-ās* (1 Kings call 2); a settled person or Latin name keeps
its settled form (*Banajas* 31:13, as 1 Kings' *Banajas*). The OT's *j* between vowels leaves the vowel before it
unmarked (*Maasejam*, *Michajam*, *Semejās*, as 2 Kings' *Ēsajās* and the settled *Sarajam*). Where Castellio's vowel is
not the Hebrew's, it is left unmarked (*Jeremōthī*, as 2 Kings' *Gihezis*). 353 keys already agree with the settled
form; 29 more agree but for the case ending (checked in context: *Maachā* 11:22, *Jojādā* 24:6, 24:22 etc. are right).

**Output**: `names-forms.tsv`, **107 rows**, only where the decided form differs from the preview. Each note says what
it replaces (`replaces the preview's …`: 103) or which merged row it overrides (`overrides the merged …`: 4, r4's
*Gabaēnsem* → *Gabāēnsem*, r8's *Gurbaalēnsēs* → *Gūrbaalēnsēs*, *Opheliō* → *Ōpheliō*, *Jecheliā* → *Jecholiā*).
Built by a script in the scratch folder (`…/scratchpad/nm/rows.py`); every row's form, unmarked, spells a word of its
verse in `text/draft/2CH.usfm` (checked by script), except the eight rows that assume the draft fixes below (18:25
*Āmōnem*, 22:2 *Ambrī*, 34:20 *Ahīchāmō*, 25:21, 25:23, 28:18 *Bēthsemem*, 20:2 *Ēngaddī*, 26:3 *Jecholiā*): **apply
the fixes before merging these rows.** Three more rows (15:1, 15:8, 23:1 *Ōbēdī*) spell the draft's word but take
effect only once the approved stem rule *obedi → oboedi* is kept off the name (call 1). No other file written.

The printed text (`text/orig/draft/2CH.usfm`) keeps 1738's spellings whatever is decided here.

## Proposed draft fixes (names brought to one form)

Each is 1738's own spelling of the same person or place elsewhere (checked in `text/orig/`), the kind Nathan accepted
for 2 Kings (*Amris → Ambris*, *Bethsamem → Bethsemem*, *Chamoso → Chamosso*; `2kgs1-25-draft-fixes.md` §4). Each old
context occurs once in its verse of `text/draft/2CH.usfm` (checked by script). The spellings Nathan kept in 2 Kings'
manner (a *th* or *h*, another transliteration) are not proposed: see *Not proposed* below.

1. **18:25** *Ammonem* → *Amonem*: Amon, the governor of Samaria, in the same scene as 1 Kgs 22:26, where 1738 prints
   *Amonem* (`text/orig/1KI.usfm`; settled *Āmōnem*); this book's King Amon, the same Hebrew name אָמוֹן, is *Amon*
   (33:20–25). 1738 prints *Ammonem* here (`text/orig/draft/2CH.usfm`), which reads as Ammon (the Ammonites', Gaffiot's
   *Ammōn*). A doubled letter, as 2 Kings' *Chamoso → Chamosso*; recommended, but Nathan's call (call 2).
    **Apply:** `2Chr.18.25` la: `ad Ammonem praetorem` → `ad Amonem praetorem`
2. **22:2** *Amri* → *Ambri*: Athaliah's grandfather Omri, the settled *Ambrī* (1 Kgs 16:28, the same ablative), *Ambris*
   (1 Kgs 16:22–27; 2 Kgs 8:26, the same verse, after its draft fix *Amris → Ambris*); Greek Ἀμβρί here too. 1738 *Amri*.
    **Apply:** `2Chr.22.2` la: `Athaliam ex Amri natam` → `Athaliam ex Ambri natam`
3. **34:20** *Ahicamo* → *Ahichamo*: Ahikam, the settled *Ahīchāmō* (2 Kgs 22:12, the same man in the same list; 1738
   *Ahichamo* there), *Ahīchāmus*, *Ahīchāmī*. 1738 *Ahicamo* here.
    **Apply:** `2Chr.34.20` la: `et Ahicamo Saphanis` → `et Ahichamo Saphanis`
4. **25:21, 25:23, 28:18** *Bethsamem* → *Bethsemem*: Beth-shemesh, the settled *Bēthsemem* (1 Sam 6:9, 6:12, where 1738
   prints *Bethsemem*; 1 Kgs 4:9 and 2 Kgs 14:11, 14:13 after their draft fixes of the same *Bethsamem*; 25:21–23 is 2
   Kgs 14:11–13's battle). 1738 *Bethsamem* all three times here.
    **Apply:** `2Chr.25.21` la: `apud Bethsamem Judaeae` → `apud Bethsemem Judaeae`
    **Apply:** `2Chr.25.23` la: `apud Bethsamem: eoque` → `apud Bethsemem: eoque`
    **Apply:** `2Chr.28.18` la: `ceperant Bethsamem, Ajalonem` → `ceperant Bethsemem, Ajalonem`
5. **20:2** *Engadi* → *Engaddi*: En-gedi, the settled *Ēngaddī* (Josh 15:62; 1738 *Engaddi*) and *Ēngaddīnōrum* (1 Sam
   23:29, brought from 1738's *Engadinorum* by that book's draft fix 11). 1738 *Engadi* here. Low priority.
    **Apply:** `2Chr.20.2` la: `est Engadi, esse` → `est Engaddi, esse`
6. **20:2** *Hasassonthamar* → *Hasasonthamar*: Hazazon-tamar, the settled *Hasasonthamar* (Gen 14:7; 1738 the same).
   1738 *Hasassonthamar* here (r6's question). No forms row needed (the settled form is unmarked, below). Low priority.
    **Apply:** `2Chr.20.2` la: `ad Hasassonthamar, quae` → `ad Hasasonthamar, quae`
7. **26:3** *Jechelia* → *Jecholia*: Uzziah's mother, the settled *Jecholiā* (2 Kgs 15:2, the same queen in the same
   formula; 1738 *Iecholia* there). 1738 *Iechelia* here, as the Greek Ἰεχελία; the Hebrew's Qere יְכָלְיָה has the *o*
   (r8's question). Recommended, but Nathan's call (call 3).
    **Apply:** `2Chr.26.3` la: `matre Jechelia Hierosolymitana` → `matre Jecholia Hierosolymitana`

**Not proposed** (left as Castellio's, as Nathan kept 2 Kings' *Netophatita* and *Reblatham*): *Azothi, Azothiis* 26:6
beside the settled *Azōt-* (marked *Azōthī, Azōthiīs*: the *th* only); *Bethhoronem* 25:13 beside the settled
*Bēthōrōn-* (marked *Bēthhōrōnem*); *Odollamam* 11:7 beside the settled *Adullāmam* (1 Sam 22:1; Castellio's spelling as
the Greek Ὀδολλάμ, marked *Odollāmam*); *Soream* 11:10 beside the settled *Saraa* (Josh 15:33, 19:41; צָרְעָה, the
qamets-hatuf: unmarked); *Teglathphalnasar* 28:20 beside 2 Kings' *Theglathphalasar* (the Hebrew of Chronicles has the
*n*, תִּלְּגַת פִּלְנְאֶסֶר; no long vowel); *Silechis* 20:31 beside the settled 1 Kgs 22:42 *Salis* (call 4).

## The readers' questions

| Name (reader) | Hebrew · Greek | Decided | Why |
|---|---|---|---|
| *Ornānis* 3:1, *Parvāicum* 3:6, *Sarēdātham* 4:17 (r1) | אָרְנָן; פַּרְוָיִם; צְרֵדָתָה · Σαρηδαθά | kept (r1) | qamets; *Sarēdā-* as the settled *Sarēdā* (1 Kgs 11:26). Hebrew-only for the first two (call 5) |
| *Boas* 3:17 (r1) | בֹּעַז | kept unmarked (r1) | the pillar, as the settled 1 Kgs 7:21 *Boaz* (unmarked); Castellio's two spellings left |
| *Jeduthūn* 5:12 (r2); *Jeduthunensibus* 29:14, *Jeduthunis* 35:15 (r8, r11) | ידֻתוּן, ידוּתוּן · Ἰδιθούν | ***Jeduthūn-*** throughout | shureq; r2's form carried to the derived and declined forms |
| *Hēmān* 5:12; *Hemanensibus* 29:14, *Hemanis* 35:15 | הֵימָן | ***Hēmān-*** throughout | the settled *Hēmānem* (1 Kgs 4:31, the same Hebrew name) |
| *Jedōnis* 9:29 (r3), *Addōnis* 12:15, 13:22 (r4) | Qere יֶעְדּוֹ; עִדּוֹ | kept, both | the same seer, Iddo, under two Hebrew spellings, which Castellio follows; *Addōnis* as the settled 1 Kgs 4:14 (another man, the same Latin name) |
| *Asiōngāber* 8:17, 20:36 (r3, r6) | עֶצְיוֹן גֶּבֶר; 20:36 גָּבֶר | kept | the settled *Asiōngābre* (1 Kgs 9:26, 22:48), one form; at 20:36 the Hebrew's pausal qamets supports the *ā* too |
| *Etamam, Zipham, Maresam ×3, Soream, Odollamam, Adoræmam* (r4) | עֵיטָם; זִיף; מָרֵשָׁה; צָרְעָה; עֲדֻלָּם; אֲדוֹרַיִם · Ἀδωραί | ***Ētāmam, Zīpham, Mārēsam, Odollāmam, Adōraemam***; *Soream* kept | the settled *Ētāmum* (Judg 15:8), *Zīph* (Josh 15:24), *Mārēsa* (Josh 15:44), *Adullāmam*'s *ā*; *Adōraemam* with *a* and *e* apart (r4's suggestion, as the settled *Gabāēnsēs*) |
| *Abīum* 2:13, *Abīus* 4:16 (none) | אָבִי, אָבִיו | ***Ābīum, Ābīus*** | Huram-abi (Castellio's *Hīrāmus Abīus*): the preview gave him the settled *Abīus*, which is Abihu (אֲבִיהוּא, Exod 24:9, Lev 10:1), another Hebrew name; qamets, hireq-yod |
| *Samarīam* 11:19 (r4) | שְׁמַרְיָה | ***Samariam*** | Rehoboam's son Shemariah, no long vowel; the preview gave him the city's *Samarīam* |
| *Jeremothi, Abichailem, Zahamum, Attaim, Zizam, Solomitham* 11:18–20 (r4) | יְרִימוֹת; אֲבִיהַיִל; זָהַם; עַתַּי; זִיזָא; שְׁלֹמִית | ***Jeremōthī, Abīchāilem, Zāhamum***, *Attaim* kept, ***Zīzam, Solōmītham*** | the settled *Abīchāilis* (Num 3:35) and *Solōmītha* (Lev 24:11), the same Latin names; the rest on the Hebrew |
| *Michajam* 13:2, 17:7 (r4, r5) | מִיכָיָהוּ | kept unmarked | the settled *Michajæ* (2 Kgs 22:12); the vowel before the *j* unmarked |
| *Urielis, Semaraimo, Jesanam, Ephrainam, Sephatha* (r4) | אוּרִיאֵל; צְמָרַיִם; יְשָׁנָה; Qere עֶפְרַיִן; צְפַתָה | ***Ūrīēlis, Semāraimō, Jesānam***, *Ephrainam* kept, ***Sephathā*** | Hebrew; *Ephrain* has segol, patah, hireq (not the tribe's *Ephrāim*); *Sephathā* ablative with *valle* |
| *Gabaēnsem* 13:2 (r4's row) | גִּבְעָה | ***Gabāēnsem*** (overrides r4) | r4's own evidence, the settled *Gabāēnsēs* (Judg 20:5, 20:13): the stem's *ā* was left out of the row |
| *Abelmaimum* 16:4 (r5) | אָבֵל מַיִם | ***Ābēlmaimum*** | r5's suggestion, the settled *Ābēlmaacham* (1 Kgs 15:20, the same town in the same campaign) |
| *Benhailem, Nathaniam, Zabadiam, Semiramothum, Tobiam, Tobadoniam, Elisamam* 17:7–8 (r5) | בֶן חַיִל; נְתַנְיָהוּ; זְבַדְיָהוּ; שְׁמִירָמוֹת · Σεμιραμώθ; טוֹבִיָּהוּ; טוֹב אֲדוֹנִיָּה; אֱלִישָׁמָע | *Benhailem, Nathaniam, Zabadiam* kept; ***Semīrāmōthum, Tōbiam, Tōbadōniam, Elīsāmam*** | the settled *Nathaniæ* (2 Kgs 25:23), *Adōniam* (this verse), *Elīsāma* (Num 1:10); the rest Hebrew |
| *Adna* 17:14 (r5) | עַדְנָה | kept (r5) | nominative; patah, the final qamets the ending |
| *Jozabadus* 17:18, 24:26, 31:13, 35:9 (r5, r7, r9, r11) | יְהוֹזָבָד, יוֹזָבָד · Ἰωζαβάδ | ***Jōzābādus*** ×4 | the settled *Jōzābādō* (2 Kgs 12:20) |
| *Ammōnem* 18:25 (r5) | אָמוֹן | ***Āmōnem*** | draft fix 1 |
| *Amarias, Zabadias* 19:11, *Amarias* 31:15 (r6, r9) | אֲמַרְיָהוּ; זְבַדְיָהוּ | ***Amariās, Zabadiās*** | nominatives in *-ās* (1 Kings call 2); likewise ***Barachīās*** 28:12 (the settled *Barachīæ*, Matt 23:35), ***Mathaniās*** 29:13, ***Jesmachiās*** 31:13, ***Secheniās*** 31:15, ***Hasabiās, Choneniās*** 35:9 |
| *Hasassonthamar, Engadi* 20:2 (r6) | חַצְצוֹן תָּמָר; עֵין גֶּדִי · Ἐγγαδί | *Hasasonthamar* (unmarked, as settled), ***Ēngaddī*** | draft fixes 5 and 6. The settled Gen 14:7 *Hasasonthamar* is unmarked though the Hebrew has holem and qamets (Genesis was settled before decision 52); left |
| *Jahaziel, Jehielis, Mathaniæ* 20:14 (r6) | יַחֲזִיאֵל; יְעִיאֵל; מַתַּנְיָה | ***Jahazīēl, Jehīēlis***; *Mathaniæ* kept | hireq-yod and tsere; and so every *-iel* of the book: ***Jehīēlem*** 21:2, ***Jehīēlī*** 26:11, ***Jahīēl*** 29:13, 29:14, ***Jehīēl*** 31:13, 35:8, ***Elīēl*** 31:13, ***Jejēl*** 35:9, ***Jalaleēlis*** 29:12, ***Ūrīēlis*** 13:2, ***Jerūēlis*** 20:16 |
| *Sisum, Jeruelis* 20:16 (r6) | הַצִּיץ; יְרוּאֵל | ***Sīsum, Jerūēlis*** | hireq-yod; shureq, tsere |
| *Coranis* 20:19 (r6) | הַקָּרְחִים | ***Cōranīs*** | the settled *Cōranæ* (Exod 6:24, Korah's families), *Cōra* (Num 16); ablative plural |
| *Seirios, Seiriis* 20:22–23, *Seiriorum* 25:11, 25:14 (r6, r7) | שֵׂעִיר | ***Seiriōs, Seiriīs, Seiriōrum*** | the endings only; the stem unmarked as the settled *Seiris*, *Seiriam* |
| *Silechis* 20:31 (r6) | שִׁלְחִי · Σαλί | kept | call 4 |
| *Dodavæ, Maresanus* 20:37 (r6) | דֹּדָוָהוּ · Δωδία; מָרֵשָׁה | ***Dōdāvæ, Mārēsānus*** | holem, qamets; the settled *Mārēsa* with *-ānus* |
| *Saphatiam* 21:2 (r6) | שְׁפַטְיָהוּ | kept | the settled *Saphatias* (2 Sam 3:4), unmarked |
| *Amri* 22:2 (r7) | עָמְרִי · Ἀμβρί | ***Ambrī*** | draft fix 2 |
| *Rāmam* 22:6 (r7, r5) | בָרָמָה | kept | the settled *Rāmam* (1 Kgs 15:17) |
| *Ochoziam* 22:9 (r7) | אֲחַזְיָהוּ | kept unmarked | the settled *Ochoziās*, *Ochoziæ* |
| *Maasejam* 23:1, 28:7, 34:8, *Maasejæ* 26:11 (r7, r8, r10) | מַעֲשֵׂיָהוּ | kept unmarked | the tsere before the *j* (as *Semejās*, the settled *Sarajam*) |
| *Elisaphatum* 23:1 (r7) | אֱלִישָׁפָט | ***Elīsāphātum*** | *Elī-* as the settled *Elīsāma*, *-sāphāt-* as *Jōsāphātus* |
| *Obedi* 15:1, 15:8, 23:1 (r5, r7) | עֹדֵד; עוֹבֵד | ***Ōbēdī*** ×3 | call 1 |
| *Zabadus, Semaathæ, Ammonitidis, Semarithæ* 24:26 (r7) | זָבָד; שִׁמְעָת · Σαμαάθ; הָעַמּוֹנִית; שִׁמְרִית | ***Zābādus, Semaāthæ, Ammonītidis, Semarīthæ*** | *Zābād-* as *Jōzābādō*; the settled *Ammonītidas*; the rest Hebrew. 2 Kgs 12:21's other names (*Jōzābārō, Jōzābādō*) are its own Hebrew's |
| *Bethhoronem* 25:13 (r7) | בֵּית חוֹרוֹן | ***Bēthhōrōnem*** | the settled *Bēthōrōnem*'s marks; spelling kept |
| *Bethsamem* 25:21, 25:23, 28:18 (r7, r8) | בֵּית שֶׁמֶשׁ | ***Bēthsemem*** ×3 | draft fix 4 |
| *Jechelia* 26:3 (r8) | Qere יְכָלְיָה · Ἰεχελία | ***Jecholiā*** (overrides r8's case row) | draft fix 7 |
| *Jabnæ, Azothi, Azothiis* 26:6 (r8) | יַבְנֵה; אַשְׁדּוֹד · Ἀζώτου | *Jabnæ* kept, ***Azōthī, Azōthiīs*** | *Jabnæ* genitive, the tsere in the ending; the settled *Azōtus*, *Azōtiī* (Gaffiot *Azōtus*), Castellio's *th* kept |
| *Jehieli* 26:11 (r8) | Qere יְעִיאֵל | ***Jehīēlī*** | dative |
| *Ephraimita, Azricamum, Elcanam* 28:7 (r8) | עַזְרִיקָם; אֶלְקָנָה | ***Ephrāimīta, Azrīcāmum, Elcānam*** | the settled *Ephrāimīt-*, *Elcāna*; Hebrew |
| *Odedus* 28:9 (r8) | עֹדֵד · Ὠδήδ | ***Ōdēdus*** | holem, tsere (the same Hebrew as 15:1's *Obedi*) |
| *Barachias, Mesillemothi, Hadalis; Amāsa* 28:12 (r8) | בֶּרֶכְיָהוּ; מְשִׁלֵּמוֹת; חַדְלָי; עֲמָשָׂא | ***Barachīās, Mesillēmōthī***, *Hadalis* kept, *Amāsa* **confirmed** | *Hadalis*: the qamets taken into the ending *-is*, as the settled *Semeis*; *Amāsa* the settled (2 Sam 17:25) |
| *Gaderotha, Gamzonem* 28:18 (r8) | הַגְּדֵרוֹת; גִּמְזוֹ · Γαμζώ | ***Gadērōtha, Gamzōnem*** | Hebrew |
| *Teglathphalnasar* 28:20 (r8) | תִּלְּגַת פִּלְנְאֶסֶר | kept unmarked | the Hebrew of Chronicles (with *n*) differs from Kings'; not proposed |
| *Mahathus, Amasais, Cahathitis, Jalaleelis, Zemmæ, Eden* 29:12 (r8) | מַחַת; עֲמָשַׂי; הַקְּהָתִי; יְהַלֶּלְאֵל; זִמָּה; עֵדֶן | *Mahathus* kept, ***Amāsais, Cahathītīs, Jalaleēlis***, *Zemmæ* kept, ***Ēden*** | *Amā-* as the settled *Amāsa*; *Cahath-* unmarked as the settled *Cahathus*, *-īta* as *Benjamītæ*; *Ē-* as the settled *Ēdēne* (call 6) |
| *Elisaphanensibus, Samris, Jahiel, Asaphanis, Mathanias* 29:13 (r8) | אֱלִיצָפָן; שִׁמְרִי; יְעִיאֵל; אָסָף | ***Elīsāphānēnsibus***, *Samris* kept, ***Jahīēl, Āsāphānīs, Mathaniās*** | the settled *Elīsāphān* (Num 34:25, the same Hebrew name), *Āsāphī* |
| *Issāchariānōrum* 30:18 (r9) | | **confirmed** | the settled *Issāchariānōrum* (Josh 19:23, Num 7) |
| *Chonenia, Choneniæ* 31:12–13 (r9) | כָּנַנְיָהוּ | kept unmarked | the qamets is Castellio's *o* (not marked); 35:9 nominative ***Choneniās*** |
| 31:13's list (r9) | יְחִיאֵל, עֲזַזְיָהוּ, נַחַת, עֲשָׂהאֵל, יְרִימוֹת, יוֹזָבָד, אֱלִיאֵל, יִסְמַכְיָהוּ, מַחַת, בְּנָיָהוּ | ***Jehīēl***, *Āzariās* kept, *Nahathus, Asaēl* kept, ***Jeremōthus, Jōzābādus, Elīēl, Jesmachiās***, *Mahathus, Banajas* kept | *Āzariās* (the Hebrew's Azaziah) is Castellio's (the Vulgate's) name, its settled form kept; *Banajas* the settled Latin name |
| *Corēs, Jemnæ* 31:14 (r9) | קוֹרֵא; יִמְנָה | ***Cōrēs***, *Jemnæ* kept | holem, tsere |
| *Eden, Miniamin, Jesua, Semejās, Amarias, Sechenias* 31:15 (r9) | עֵדֶן; מִנְיָמִן; יֵשׁוּעַ | ***Ēden, Miniāmin, Jēsūa***, *Semejās* kept, ***Amariās, Secheniās*** | *Jēsū-* as the settled *Jēsūs* (the same Hebrew name) |
| *Ophel* 33:14, *Opheliō* 27:3 (r10, r8) | עֹפֶל | ***Ōphel, Ōpheliō*** (overrides r8) | holem |
| *Hozais* 33:19 (r10) | חוֹזָי | ***Hōzais*** | holem; the *ai* unmarked |
| *Baalum* 34:4 (r10) | הַבְּעָלִים | kept | Castellio's genitive plural of *Baal*, unmarked as the settled *Baalibus* |
| *Joham* 34:8 (r10) | יוֹאָח | ***Jōham*** | *Jō-* as the settled *Jōa* (2 Kgs 18:18, the same Hebrew name); Castellio's spelling here kept |
| *Jahathus, Mosollamus, Cahathitis* 34:12 (r10) | יַחַת; מְשֻׁלָּם; הַקְּהָתִים | *Jahathus* kept, ***Mosollāmus, Cahathītīs*** | qamets (as 2 Kings' *Mesullāmī*); as 29:12 |
| *Ahicamo, Abdoni Michæ* 34:20 (r10) | אֲחִיקָם; עַבְדּוֹן בֶּן־מִיכָה · Ἀβδόμ | ***Ahīchāmō*** (draft fix 3), ***Abdōnī***, *Michæ* kept | the settled *Abdōn* (Josh 21:30); *Michæ* as the settled Micah (Judg 17). 2 Kgs 22:12's *Achobōrī Michajæ* is its own Hebrew's (עַכְבּוֹר בֶּן־מִיכָיָה): both kept |
| *Thocoathi, Hasræ* 34:22 (r10) | Kethiv תוקהת, Qere תָּקְהַת; חַסְרָה | kept unmarked | qamets-hatuf, the Kethiv unpointed; patah. 2 Kgs 22:14's *Thecuæ, Haramī* are its own Hebrew's (תִּקְוָה, חַרְחַס) |
| *Jehiel* 35:8; 35:9's *Chonenias, Semejās, Hasabias, Jejel, Jozabadus* (r11) | | ***Jehīēl; Choneniās***, *Semejās* kept, ***Hasabiās, Jejēl, Jōzābādus*** | as above |
| *Charcamim* 35:20 (r11) | כַּרְכְּמִישׁ | ***Charcamīm*** | hireq-yod; 1738 prints *Charcamim* |
| *Cȳrus* 36:22–23 (r11) | כּוֹרֶשׁ · Κῦρος | kept | Gaffiot *Cȳrus* (no settled form) |
| *Āsāphō* 35:15, *Nechōnis* 35:22, *Jēremīās* 35:25 (r11) | | **confirmed** | the settled *Āsāphī*, *Nechōnī*, *Jēremīā* |

## Hard calls (for Nathan)

1. **The approved stem rule *obedi → oboedi* reaches the name *Obedi*** (`data/rules/orthography.tsv` row *obedi oboedi
   stem approved*, decision 42). `normalize.WordRules` applies a stem rule to every word that begins with it, whatever
   its case, so the preview has *Obœdī* (as if *obœdiō*) at 15:1, 15:8 (Oded, עֹדֵד) and 23:1 (Obed, עוֹבֵד), where 1738
   prints *Obedi* each time (`text/orig/draft/2CH.usfm`). The same happened in the settled **Judg 9:26, 9:28, 9:31**
   (*Gaale Obœdī fīliō*, Gaal son of Ebed, עֶבֶד; 1738 *Obedi*, `text/orig/JDG.usfm`).
   - **The form in 2 Chronicles: *Ōbēdī*** (rows written for the three verses): Castellio writes both Oded and Obed
     *Obedi*; the genitive of *Obedus*; *Ō-*, *-ē-* as the settled *Ōbēd*, *Ōbēdem* (Ruth 4:17, 4:21, Matt 1:5; the
     Hebrew holem and tsere of both names). 28:9's Oded (the same Hebrew) is *Odedus* (→ *Ōdēdus*): Castellio's two
     spellings of one Hebrew name, left.
   - **How to limit the rule** (recommended first):
     a. A word-scope row `obedi → obedi` in `orthography.tsv` (a word rule wins over a stem rule, `WordRules.__getitem__`),
        note "the name Obed/Oded (*Obedus*), not *obœdiō*". It keeps the name in every book, which matters for
        1 Chronicles (the KJV has Obed at 1 Chr 2:12, 2:37–38, 11:47, 26:7 and Obed-edom often). Its only cost: it would
        also keep a lower-case imperative *obedi* of *obœdiō* unrespelled, and no lower-case *obedi/obœdī* occurs in any
        settled book or draft (checked by grep). The genitive in *-is* (Luke 3:32's settled *Ōbēdīs*, which the rule
        would also reach) cannot be covered so: *obedis* is also *obœdīs* (you obey); use (b) for it if it arises.
     b. Rows in `data/rules/exceptions.tsv` (`id old note`, the mechanism used for Num 25:12 *me cum*): `2Chr.15.1 obedi`,
        `2Chr.15.8 obedi`, `2Chr.23.1 obedi`. Narrowest, but every later book needs its own rows.
     c. A code change so stem rules skip capitalized words: not recommended (*Obœdīte* could open a sentence).
   - **Judges (settled)**: the name there is Ebed (עֶבֶד, segol, segol): no long vowel to mark, so *Obedī* (Castellio's
     spelling, the genitive's *ī*). For your acceptance (then applied exactly, each checked to occur once):
     **Apply:** `Judg.9.26` la: `Gaale Obœdī fīliō` → `Gaale Obedī fīliō`
     **Apply:** `Judg.9.28` la: `Gaal Obœdī fīlius` → `Gaal Obedī fīlius`
     **Apply:** `Judg.9.31` la: `Gaalem Obœdī fīlium` → `Gaalem Obedī fīlium`
2. **18:25 *Ammonem* → *Amonem*** (draft fix 1): recommended as one form with 1 Kgs 22:26 and this book's King Amon,
   and because *Ammonem* reads as Ammon. If you prefer 1738's spelling: drop the fix and replace the row with *Ammōnem*
   (the preview's, r5's).
3. **26:3 *Jechelia* → *Jecholia*** (draft fix 7): recommended as one form with 2 Kgs 15:2 (the same queen); *Jechelia*
   follows the Greek. If kept: drop the fix and the row; r8's *Jecheliā* stands.
4. ***Silechis*** 20:31 against the settled 1 Kgs 22:42 ***Salis*** (Shilhi, שִׁלְחִי, the same man in the same formula;
   the Greek Σαλί in both). Two transliterations, not a slip: *Silechis* follows the Hebrew, *Salis* the Greek.
   Recommended: keep both (as 2 Kings' *Netophatita*, *Reblatham*). Likewise *Odollamam* (Adullam), *Azothi*,
   *Bethhoronem*, *Soream* (Zorah, the settled *Saraa*, Josh 15:33), *Joham* (Joah, 2 Kings' *Jōa*), *Mosollamus* (Meshullam, 2
   Kings' *Mesullāmī*): kept, marked by the settled stems where they have one. Say if you want any made one.
5. **Marked on the Hebrew alone** (no settled form, Gaffiot or Greek long vowel; as 2 Kings' call 4, which you kept):
   *Ābīum, Ābīus, Adōraemam, Azrīcāmum, Charcamīm, Cōrēs, Dōdāvæ, Elīēl, Gadērōtha, Gamzōnem, Hōzais, Jahazīēl, Jahīēl, Jehīēl-,
   Jejēl, Jalaleēlis, Jeremōth-, Jerūēlis, Jesānam, Mesillēmōthī, Miniāmin, Ōdēdus, Ōphel, Ōpheliō, Semaāthæ,
   Semāraimō, Semarīthæ, Semīrāmōthum, Sīsum, Tōbadōniam, Tōbiam, Ūrīēlis, Zāhamum, Zīzam*, and r1's *Ornānis,
   Parvāicum*, r2's *Jeduthūn*, r3's *Jedōnis*. Several have the Greek's ω/η too (*Semīrāmōthum* Σεμιραμώθ, *Gamzōnem*
   Γαμζώ, *Ōdēdus* Ὠδήδ, *Dōdāvæ* Δωδία, *Adōraemam* Ἀδωραί). If Hebrew-only marks are dropped, these rows go.
6. ***Ēden*** (29:12, 31:15; a Levite, עֵדֶן): *Ē-* as the settled garden's *Ēdēne, Ēdēnis* (Gen 2; the same Hebrew word);
   the nominative's second *e* (segol) left short (W *Eden*). The settled oblique forms mark it long (*Ēdēn-*); if you
   want one stem for the word, *Ēdēn*.

## The rest (checked, kept)

| Person / place / people | Preview | Settled |
|---|---|---|
| Solomon, David, Hiram, the Temple's builders | *Solomō, -ōn-, Solomōniān-, Dāvīd-, Dāvīdid-, Hīrām-, Hīrāmicīs, Hīrāmīnī, Beselēle, Ūris, Hūris, Tyriō, Dania* | *Solomō, Dāvīd-, Hīrām-, Hīrāmicā, Beselēl* |
| Places of Solomon's reign | *Gabaōn-, Mōriā, Ornānis, Jebūsæ-, Cariathjārīmō, Hemāth-, Sophēnæ, Palmīram, Baalātham, Bēthōrōnem, Ēlōtha, Asiōngāber, Ophīr, Ophīre, Libanī, Libanō, Libaniæ, Joppicum, Ciliciam, Sabæ, Arabiæ, Sochōtha, Sarēdātham, Jordānis* | the same (*Ophīr* 1 Kgs 9:28, *Ēlōtha* 1 Kgs 9:26, *Palmīram, Baalātham* 1 Kgs 9:18, *Sochōtha* Gen 33:17) |
| Rehoboam's and Jeroboam's houses | *Roboām-, Jeroboām-, Nabātī, Ahiæ, Ahiam, Sīlōni-, Semej-, Sesac-, Mahalatham, Īsæī, Elīābī, Absālōmī, Maacha-, Ābī-, Naama, Ammonītis* | the same |
| The fortified towns (11:6–10) | *Bēthlehemam, Thecuam, Bēthsūr, Sōchōnem, Getham, Lāchīm, Azēcam, Ajālōnem, Hebrōnem* | the same |
| Asa, Baasha, Zerah, Ben-hadad | *Asa, Asæ, Asam, Baasa, -ā, Zara, Æthiops, -ēs, -um, -ibus, Libyum, Trōglodytārum, Gerara, Gerārīs, Benadad-, Rāmam, Gabam, Masphamque, Iōnem, Danem, Nephthālēns-, Pāna, Cedrōnem, Hanānis, Jēhū-* | the same; *Trōglodytārum* Gaffiot, *Æthiopēs* Gaffiot |
| Jehoshaphat, Ahab, Micaiah, the Arameans | *Jōsāphāt-, Achāb-, Achābic-, Michæ-, Jemlæ, Sedecīās, Chanaānæ, Rāmōth-, Galaadītārum, Syr-, Syriæ, Ochozi-, Eliezer* | the same (1 Kgs 22) |
| Moab, Ammon, Edom, Seir | *Mōabīt-, Ammonīt-, Idūmæ-, Seiris, Hasasonthamar* | the same |
| Jehoram, Ahaziah, Athaliah, Joash, Jehoiada | *Jorām-, Ēlīā, Lebna, Arab-, Āzari-, Jehu's Jēhum, Jezræl-, Hazælem, Namsis, Athali-, Jōsaba, Jojād-, Jōās, Jōæ, Jōam, Jerōhāmī, Ismaēl-, Jōhannis, Adajæ, Zechris, Mattānem, Sebiā, Bersab-* | the same (2 Kgs 8–12) |
| Amaziah, Uzziah, Jotham, Ahaz | *Amasī-, Jōadanā, Jōāchaz-, Ōbēdedōmum, Ozī-, Zacharīæ, Gethæ, Palæstīn-, Ēsaj-, Āmōsī, Jōtham-, Jerūsā, Sadōcī, Achaz-, Phaca, Romeliæ, Zechris, Damasc-, Damascēn-, Hierichūntem, Assyriæ, Thamnam* | the same |
| Hezekiah, Sennacherib | *Ezechi-, Senacherib-, Senacheribiānī, Isrāēlīt-, Isrāēlītic-, Āsēriānōrum, Zabulōni-, Issāchariānōrum, Manassēns-, Ephrāimīt-, Ephrāimītic-, Mellōnem, Gehōn-, Babylōni-* | the same (*Ezechiās* as Gaffiot, 2 Kings' Decision) |
| Manasseh, Amon, Josiah, the end | *Manass-, Āmōn, Jōsī-, Helci-, Sāphān-, Asaliæ, Holdam, Sellumī, Asajæ, Merārī, Abdiās, Mageddōnem, Euphrātem, Nechō, Jōācim-, Eliācīmum, Jōāchin, Sedecīam, Nabūchodonosor, -ōrem, Chaldæōrum, Jēremīæ, Persārum, Persicum* | the same; W *Nabūchodonosōrem* |
| Levites and priests | *Lēvīt-, Lēvītic-, Aharōn-, Aharōniīs, Cahathīnīs, Gērsōniīs, Merārēnsibus, Āsāph-, Nāthanis, Gadī, Nathanaēl-, Banajas, Semeī, Semeis, Cīs, Jōa, Jōēl, Ozīēl, Zacharīās, Michaēlem* | the same (*Michaēlem* as Gaffiot *Michăēl* and the settled *Michaēlis*, Num 13:13) |

## Noticed, not changed

- **Settled *Michāēl*** (Jude 9, Rev 12:7) against Gaffiot *Michăēl* and the settled *Michaēlis* (Num 13:13); 2
  Chronicles' *Michaēlem* (21:2) follows Gaffiot. A slip in the NT for your hand, if you want one form.
- **Settled *Corānāque*** (Jude 11) against the OT's *Cōra, Cōræ, Cōranæ* (Num 16, Exod 6:24; קֹרַח holem, patah); this
  book's *Cōranīs* follows the OT.
- **Settled Gen 14:7 *Hasasonthamar*** unmarked (חַצְצֹן תָּמָר holem, qamets): settled before decision 52; this book follows
  it (draft fix 6, no row).
- ***Abīus, Abīum*** (2:13, 4:16, Huram-abi) took the settled Abihu's marks, and ***Samarīam* 11:19** the city's settled marks for Rehoboam's son Shemariah: the preview matching a settled form of another name; fixed by rows.
- The Judges *Obœdī* rows (call 1) are the only settled forms this pass found wrong by a rule.

## Report

- **Rows**: 107 in `names-forms.tsv` (*Jōzābādus* 4, *Bēthsemem* 3, *Mārēsam* 3, *Ōbēdī* 3, the rest one or two each);
  4 override merged rows (r4's *Gabaēnsem*, r8's *Gurbaalēnsēs*, *Opheliō*, *Jecheliā*), 103 replace preview forms.
  Eight rows assume the draft fixes; three (*Ōbēdī*) assume the rule is kept off the name.
- **Draft fixes proposed** (7, 9 Apply lines): *Ammonem → Amonem* (18:25), *Amri → Ambri* (22:2), *Ahicamo → Ahichamo*
  (34:20), *Bethsamem → Bethsemem* (25:21, 25:23, 28:18), *Engadi → Engaddi* (20:2), *Hasassonthamar → Hasasonthamar*
  (20:2), *Jechelia → Jecholia* (26:3).
- **For Nathan**: calls 1 (*Obedi* and the stem rule; Judges 9:26–31 Apply lines), 2 (*Amonem*), 3 (*Jecholia*), 4
  (*Silechis* and the other kept spellings), 5 (Hebrew-only marks), 6 (*Ēden*).
