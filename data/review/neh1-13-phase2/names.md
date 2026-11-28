# Nehemiah: one form per person, place and people (names reader, 2026-11-27)

Every capitalized word of `text/draft/NEH.preview.usfm` (the draft with r1–r4's rows merged in
`data/decisions/Neh.forms.tsv`) that is a name or a name's adjective was grouped by its unmarked key (591 keys, the
common words that open a sentence set aside; no lower-case name is left in the preview) and checked in Ezra's order
(`../ezra1-10-phase2/names.md`): the settled form (`data/gold/`, every settled book through 2 Kings and the NT), Ezra's
preview with its names rows (`text/draft/EZR.preview.usfm`; Neh 7 repeats Ezra 2), 2 Chronicles' preview, Gaffiot and
Wiktionary (`pipeline latin macron`), the Greek and the Hebrew (WLC vowels, OSHB's proper-noun tags to find the names;
qamets, tsere, holem, shureq, hireq-yod long; decision 52). Ezra's rules carried over unchanged: unsettled nominatives
in *-ias* (*-ajas, -ejas*) take *-ās* (1 Kings call 2); a settled person or Latin name keeps its settled form
(*Sarajas*, *Bānis*, *Elamus*, *Adōnias*); the vowel before an OT *j* is left unmarked; where Castellio's vowel is not
the Hebrew's it is left unmarked (*Azbocī*, *Haromaphī*, *Pharasō*); a final *ai* and an *-ais* genitive are left
unmarked; a hireq before a doubled yod is short (*Hōdiās*, *Tōbiās*); the list's first-declension ablatives take *-ā*.
New here: the genealogies of ch. 3 and 11 put many names in the genitive (*X Y fīlius, Z nepōs*): the
second-declension genitive's *-ī* is marked on them (*Hārimī, Haccōsī, Bārūchī, Jojārībī*, 22 rows), as Ezra's
*Jōsedecī*. 186 keys already agree with the settled form; the rest were decided name by name with the Hebrew beside
them.

**The Greek**: Brenton's Nehemiah *is* in the repo, as 2 Esdras 11–23 inside `sources/parallel/lxx/Ezra.tsv`
(`Ezra.11.1` = Neh 1:1, *ΛΟΓΟΙ Νεεμία*), in the Hebrew numbering (Neh 4:1–6 = 2 Esdr 13:33–38, Neh 9:38 = 2 Esdr
20:1). r2 and r3 report it missing; it was read here, mapped verse by verse (and is there for the notes reader).

**Output**: `names-forms.tsv`, **178 rows**, only where the decided form differs from the preview. Each note says what it
replaces (`replaces the preview's …`: 177) or which merged row it overrides (`overrides the merged …`: 1, r3's
*Hasbadanā*, 8:4). Built by a script in the scratch folder (`…/scratchpad/neh-names/rows.py`, `build.py`); every row's
form, unmarked, spells a word of its verse in `text/draft/NEH.usfm` (checked by script), except the one row that
assumes the draft fix below (3:13 *Hānūn*): **apply the fix before merging that row.** No other file written. 99 rows
carry a Hebrew-only mark (call 2), 42 are nominatives in *-ās*, 22 genitives in *-ī*, 7 ablatives in *-ā*, 7 in *-ō*.

The printed text (`text/orig/draft/NEH.usfm`) keeps 1738's spellings whatever is decided here.

## Proposed draft fix (a name brought to one form)

1738's own spelling of the same name elsewhere in Nehemiah (`text/orig/draft/NEH.usfm`), the kind Ezra's names reader
proposed (*Benai → Bebai*, *Elionais → Elioenais*). The old context occurs once in its verse of `text/draft/NEH.usfm`
(checked by script). 1573 prints the same, so it is Nathan's call (call 1).

1. **3:13** *Hanum* → *Hanun*: Hanun (חָנוּן; Greek Ἀνούν), the same Hebrew name as 3:30, where 1738 prints *Hanun*
   (another man). 1738 prints *Ha-|num* across a line end (leaf 541; r1, the voted OCR *num* too); 1573 also prints
   *Hanum* here (MDZ OCR, canvas 313: *Portam vallis refecit Hanum & Zanoenses*) and *Hanun* at 3:30 (canvas 313). An
   *m* for an *n*, read by no source of the name: most likely a slip of Castellio's first printing, carried on (as
   *Benai* in Ezra 10:28). Recommended.
    **Apply:** `Neh.3.13` la: `refecit Hanum et` → `refecit Hanun et`

**Not proposed** (Castellio's other transliterations, kept as Ezra kept *Zathu/Zattu*, *Hasumo/Hasomo*; 1573 checked by
MDZ OCR where noted): **2:19 *Gesemus*** beside **6:2, 6:6 *Gosemus*, 6:1 *Gosemo*** (one man, Geshem גֶּשֶׁם; 1573
*Gesemus* at 2:19, canvas 312, and *Gosemus* at 6:2, 6:6, canvas 314: the Vulgate's *Gosem* in ch. 6, the Hebrew's
*e* in ch. 2; a call for Nathan, call 4); **7:8 *Pharaso*** beside 3:25 *Pharosi*, 10:14 *Pharosus* and Ezra 2:3
*Pharoso* (1573 *Pharaso*, canvas 315); *Chalhozis* 11:5 beside *Cholhozis* 3:15 (Col-hozeh; 1573 the same, canvases
318, 313); *Jadua* 10:21, *Jaduam* 12:11 beside *Jaddua* 12:22; *Mesezabeel* 10:21 beside *Mesezabelis* 3:4, 11:24;
*Azareelis* 11:13 beside *Azarele* 12:36; *Zacchur* 3:2 beside *Zaccur* 10:12, *Zaccurem* 12:35, *Zaccuris* 13:13;
*Hasubus* 3:11, 3:23 beside *Hassubus* 10:23, *Hassubi* 11:15; *Halois* 3:12 beside *Hallohes* 10:24; *Bonnis* 9:4,
*Bunis* 10:15, *Bunnis* 11:15 (Bunni); *Begoais* 10:16 beside *Beguai* 7:7, 7:19 (1573 *Begoais*, canvas 317);
*Sebanias* 9:4–5 beside *Sabanias* 10:4, 10:12; *Jedajas* 11:10 beside *Jadajas* 3:10, 12:6–7; *Matthanias* 12:8 beside
*Mathanias* (1573 *Matthanias*, canvas 318); *Sarejas* 11:11 beside *Sarajas* 10:2, 12:1; *Lodhadide* 7:37 beside Ezra's
*Lodadide* (1573 *Lodhadide*, canvas 315); *Hierichone* 7:36 beside Ezra's *Jerechone* and the settled *Hierichūs* (1573
*Hierichone*, canvas 315); *Celita* 8:7, 10:10 beside Ezra's *Calita*. Each kept and marked on its own spelling.

## The readers' questions

| Name (reader) | Hebrew · Greek | Decided | Why |
|---|---|---|---|
| **The *-ias* nominatives** (r1, r3, r4): *Malatias, Raphajas, Jadajas, Phaadias* (ch. 3), *Serebias, Hodias, Phalajas, Nehemias* (8), *Sebanias, Hasabnias, Phathahias* (9), *Sabanias, Maazias, Semajas, Phalatias, Anajas, Jedajas, Athajas, Bacbucias, Maadias, Matthanias, Marajas* | | ***-ās*** on all (42 rows) | 1 Kings call 2, as Ezra and 2 Chronicles. Kept: the settled *Sarajas* (2 Kgs 25:23; and 11:11 *Sarejas*), *Adōnias* (1 Kgs 1:5), and *Magpias* 10:20 (Magpiash: the *-as* is the Hebrew's *-ash*; ***Magpīas***) |
| *Ananīās* 3:8, 3:30, 10:23, 12:12, 12:41; *Ananīæ* 3:23, 7:2 (r1, r4: the preview's *-īās* from Acts) | חֲנַנְיָה, עֲנָנְיָה · Ἀνανίας | **kept** (no row) | The settled *Ananīās* is the same Latin name (Acts 5:1), and 2 Chronicles' names rows already mark Hananiah *Ananīā* (2 Chr 26:11); Ezra 10:28 spells it *Hananias* and marks *Hananiās*. Call 3 |
| *Casleu* 1:1, *Nisan* 2:1, *Elulis* 6:15 (r1, r2) | כִּסְלֵו; נִיסָן; אֱלוּל · Χασελεῦ, Νισάν, Ἐλούλ | *Casleu* kept; ***Nīsān, Elūlis*** | *Nīsān* the Hebrew (hireq-yod, qamets; Ezra's *Adāris* for the month Adar); *Elūl-* the shureq and Wiktionary's *Elūl*; *Casleu* unmarked (Wiktionary *Casleu*): its *e* is the tsere but *eu* stands for *-lev*, the Greek's diphthong εῦ, so no mark |
| *Sanaballatus, -ō, -ī* (r1, r2) | סַנְבַלַּט | ***Sanaballatō*** ×2, ***Sanaballatī*** ×2 | no long stem vowel; the endings |
| *Gesemus, Gosemus, Gosemo* (r1, r2) | גֶּשֶׁם · Γησάμ | ***Gosemō*** 6:1 (dative); the rest kept | segol: no long vowel. The two spellings: Not proposed, call 4 |
| *Tōbiās* ×18 (r1, r2) | טוֹבִיָּה | **confirmed** | Ezra's *Tōbiæ* (Gaffiot *Tobĭās*, the hireq before the doubled yod short) |
| *Hōrōnius* (r1) | הַחֹרֹנִי · Ἀρωνί | **confirmed** | the settled *Bēthōrōn-* |
| *Hanum* 3:13 / *Hanun* 3:30 (r1) | חָנוּן | ***Hānūn*** ×2 | draft fix 1 for 3:13; qamets, shureq |
| *Hananeelis* 3:1, 12:39 (r1, r4) | חֲנַנְאֵל · Ἁναμεήλ | ***Hananeēlis*** | Castellio's *-eel*: the last *e* the tsere, as the settled *Cabseēl* (Josh 15:21), *Mahalaleēlem* (Gen 5:12); so *Metabeēlis* 6:10, *Azareēlis* 11:13, *Mesēzabeēl* 10:21 |
| Ch. 3's fathers in the genitive (r1): *Amris, Haccosi, Mesezabelis, Phasææ, Besodiæ, Harajæ, Haracaimi, Haromaphi, Harimi, Halois, Azboci, Henadadi, Zabbais, Uzais, Pharosi, Emmeris, Secheniæ, Salaphi, Cholhozis* | | ***Haccōsī, Mesēzabēlis, Phāsææ, Besōdiæ, Haracaimī, Haromaphī, Hārimī, Halōis, Azbocī, Hēnādādī, Ūzais, Pharōsī, Emmēris, Sālāphī, Cholhōzis***; *Amris, Harajæ, Hasabaniæ, Zabbais, Secheniæ, Maasejæ* kept | the genitive *-ī* and the Hebrew's long vowels; *Amris* (אִמְרִי: Castellio's *a* for the hireq, the *-is* his genitive, as the settled *Bānis*), *Harajæ* (חַרְהֲיָה) no long vowel |
| *Zacchur* 3:2; *Zaccūr, Zaccūrem* (r1, r4) | זַכּוּר | ***Zacchūr***; r4's **confirmed** | the settled *Zaccūris* (Num 13:4; this book's 13:13) |
| *Meremothus* 3:4, 3:21 (r1) | מְרֵמוֹת · Μεραμώθ | ***Merēmōthus*** | as r4's 10:5, 12:3 and Ezra's *Merēmōthō* |
| *Jadon Meronotita* 3:7 (r1) | יָדוֹן הַמֵּרֹנֹתִי | ***Jādōn Mērōnōtīta*** | Hebrew; *-īta* as the settled *Netōphātīta* |
| *Ananīās Haracaimi* 3:8 (r1) | הָרַקָּחִים | ***Haracaimī*** | the genitive only; Castellio's reading of "the perfumers" as a name, its stem not the Hebrew's vowels, unmarked |
| *Bethaccaremæ* 3:14 (r1) | בֵּית הַכָּרֶם | ***Bēthaccāremæ*** | *Bēth-* as the settled *Bēthēl*, *Bēthphēlet*; qamets |
| *Sellum* 3:15 (r1) | שַׁלּוּן | kept | Castellio gives Shallun the Latin name of Shallum, the settled *Sellumus* (2 Kgs 15:10), unmarked |
| *Siloæ* 3:15 (r1) | הַשֶּׁלַח | **confirmed** | the settled *Siloā, Siloam* (Luke 13:4, John 9:11) |
| *Nehemias Azboci* 3:16 (r1) | עַזְבּוּק | ***Nehemiās Azbocī*** | *-ās*; Castellio's *o* for the shureq unmarked |
| *Baruchus Zabbais* 3:20 (r1, r4) | בָּרוּךְ · Βαρούχ | ***Bārūchus*** 3:20, 10:6, ***Bārūchī*** 11:5; *Zabbais* kept | qamets, shureq (Gaffiot *Baruch*, unmarked); *Zabbais* as Ezra |
| *Phalal Uzais* 3:25 (r1) | פָּלָל אוּזַי | ***Phālāl Ūzais*** | Hebrew |
| *Semejās Secheniæ* 3:29 (r1) | | **confirmed** | 2 Chronicles' *Semejās*; *Secheniæ* as Ezra's *Secheniās* |
| *Semejæ, Dalajæ, Metabeelis* 6:10 (r2) | מְהֵיטַבְאֵל · Μεταβεήλ | ***Metabeēlis***; the others **confirmed** | as *Hananeēlis* |
| *Noadiæ* 6:14 (r2) | נוֹעַדְיָה · Νωαδία | ***Nōadiæ*** | Ezra's *Nōadiās* |
| *Secheniæ Āræ, Jōhannēs* 6:18 (r2) | אָרַח | **confirmed** | Ezra's *Ārā*; the settled *Jōhannēs* |
| *Hanani* 7:2, 12:36 (r2, r4) | חֲנָנִי | ***Hanānī*** | the settled *Hanānis* (1 Kgs 16:1, the same Hebrew name; 1:2 here); dative and ablative *-ī* |
| 7:7's leaders (r2) | | ***Nahamānī, Misperethō, Nahūmō***; *Raamiā, Āzariā, Mardochæō, Belsāne, Beguai, Baanā* **confirmed** | Hebrew and the ablative after *cum* (Ezra 2:2's leaders) |
| 7:8–63, the names that differ from Ezra 2 (r2) | | ***Pharasō, Hārīphō, Bēthazmavetānī, Harāmānī, Hierichōne, Lōdhādīde, Hattītā, Cīā, Negābā, Nephussīmō, Harehūre, Baslīthō, Mahīdā, Barcōsō, Pharīdā, Jaalā, Pōcherethō, Addōn, Accūbō***; *Bennoi, Salmai, Gahare, Berzelai(s)* kept; *Āmōne* **confirmed** | Ezra's mark on Castellio's spelling where the Hebrew is the same (*Hattītā, Harehūre, Mahīdā, Barcōsō, Pōcherethō, Negābā, Accūbō*); the Hebrew where Nehemiah's differs (*Baslīthō* Bazlith, *Pharīdā* Perida, *Addōn* אַדּוֹן, *Cīā* Sia, *Nephussīmō* Qere נְפִישְׁסִים); *Harāmānī* the settled *Harāma*; *Hierichōne* the settled *Hierichō* with Ezra's *Jerēchōne*; *Āmōne* is the settled *Āmōne* (2 Kgs 21:26, King Amon, the same Hebrew אָמוֹן), right though the preview took it from *amō*; *Bennoi* (בִנּוּי: Castellio's *o*, the *i* the consonant) unmarked as Ezra's *Bennois* |
| Ezra's marks on Castellio's other spelling (r2: *Phahathmōabō, Zattū, Azgaddō, Nebōnis, Cērōsō*, *Atersātha* nominative; *Raamiā, Dalajā*) | | **confirmed** | as Ezra 2 |
| 8:4 (r3): *Mathathiā, Semā, Aniā, Ūrīā, Helciā, Maasejā, Phadajā, Misaēle, Melchiā, Hāsumō, Hasbadanā, Zacharīā, Mosollāmō* | חַשְׁבַּדָּנָה | ***Hasbadānā*** (overrides r3); the rest **confirmed** | the qamets of *-dā-* (וְחַשְׁבַּדָּנָה); *Semā, Aniā* only the ending (Shema שֶׁמַע has no long vowel; Castellio's *Ania* has no vowel for Anaiah's qamets) |
| 8:7 (r3): *Serebias, Accubus, Sabethais, Hodias, Celita, Jozabadus, Phalajas* | שֵׁרֵבְיָה; הוֹדִיָּה; קְלִיטָא | ***Sērēbiās*** ×6, ***Accūbus, Hōdiās*** ×5, ***Celīta*** ×2, ***Jōzābādus, Phalajās*** ×2; *Sabethais* kept | Ezra's *Sērēbiam*, *Accūbō*, *Calīta*, *Jōzābādus*; *Hō-* the holem (Ezra's *Ōdaviæ*) |
| *Nehemias, Athersātha* 8:9 (r3) | | ***Nehemiās***; *Athersātha* **confirmed** | Ezra's *Atersāthā* on Castellio's *th* |
| 9:4–5 (r3): *Sebanias, Bonnis, Benanis, Hasabnias, Phathahias* | כְנָנִי | ***Sebaniās, Benānis, Hasabniās, Phathahiās***; *Bonnis* kept | *Benānis*: Castellio's *B* for Chenani's *k* (1573 not looked at), the *ā* the qamets |
| *Pherezæam, Gergesæam* 9:8 (r3) | | **confirmed** | the settled *Pherezæōs*, *Gergesæōs* |
| *Ogique* 9:22 | עוֹג | ***Ōgīque*** | the settled *Ōgī* (Deut 3:4) |
| 10:1–27 (r4): *Nehemias, Hachaliæ, Phashur, Hattus, Sabanias, Genthon, Baruchus, Maazias, Belgais, Semajas, Azāniæ, Henadadi, Hodias, Celita, Phalajas, Hanan, Rohobus, Serebias, Beninus, Zattus, Bunis, Azgadus, Begoais, Azur, Hariphus, Nebais, Magpias, Hezir, Mesezabeel, Jadua, Phalatias, Anajas, Ananīās, Hassubus, Hallohes, Phileha, Sobecus, Hasabna, Anān* | | ***Phashūr, Genthōn, Maaziās, Semajās, Azaniæ, Hānān*** ×2, ***Rohōbus, Benīnus, Azūr, Hārīphus, Nēbais, Magpīas, Hēzīr, Mesēzabeēl, Jadūa, Phalatiās, Anajās, Hassūbus, Hallōhēs, Sōbēcus, Ānān***; *Hachaliæ, Hattus, Belgais, Zattus, Bunis, Azgadus, Begoais, Phileha, Hasabna* kept | the Hebrew; *Azaniæ* (אֲזַנְיָה) loses the preview's *ā*; *Rohōbus* the settled *Rohōb* (Josh 19:28); *Zattus*, *Hattus* keep Castellio's Latin *-us* unmarked (Ezra's *Hattus*) |
| r4's nominatives on Ezra's stems: *Ātēr, Ādīn, Zaccūr, Talmōn, Hārimus, Hāsumus, Pharōsus, Accūbus* | | **confirmed** | as Ezra's *Emmēr* |
| r4's adjectives *Netōphātiīs, Gabānīs, Azmothānīsque*, *Azōticās, Ammonīticās, Mōabīticās, Semiazōticē* | | **confirmed** | the settled *Netōphātīta*, *Gabāānīs* (Judg 20:33) / *Gabā* (2 Kgs 23:8), *Azōtiī*, *Ammonītæ*, *Mōabīta* |
| 11:4–17 (r4): *Athajas, Uziam, Baruchi, Chalhozis, Hazajæ, Jojaribi, Sīlōnis, Sallus, Colajæ, Ithielis, Gabbaisallais, Senuæ, Jedajas, Sarejas, Merajothum, Phalaliæ, Amsis, Phashuris, Amassais, Azareelis, Ahzais, Zadbiele, Gedolimi, Hassubi, Azricami, Bunnis, Sabbethais, Bacbucias, Abda, Sammuæ, Galalis* | | ***Athajās, Bārūchī, Chalhōzis, Jojārībī*** ×3, ***Cōlajæ, Īthīēlis, Senūæ, Jedajās, Merajōthum, Phashūris, Azareēlis, Zadbīēle, Gedōlīmī, Hassūbī, Azrīcāmī, Bacbuciās*** ×3, ***Sammūæ, Gālālis***; *Uziam, Hazajæ, Sallus, Gabbaisallais, Sarejas, Phalaliæ, Amsis, Amassais, Ahzais, Bunnis, Sabbethais, Abda* kept; *Sīlōnis* **confirmed** | *Jojārīb-* Ezra's; *Merajōth-* Ezra's *Marajōthum*; *Sammūæ* the settled *Sammūa* (2 Sam 5:14); *Sīlōnis* the settled *Sīlōnium* (1 Kgs 12:15); *Uziam* (Uzziah) unmarked, Castellio's other form beside the settled *Ozīam*; *Sarejas* as the settled *Sarajas* |
| *Ozis* 11:22, 12:19, 12:42 (r4) | עֻזִּי | kept | as Ezra's *Ozim*, the settled *Bānis* |
| *Phathahias Mesezabelis* 11:24 (r4) | | ***Phathahiās Mesēzabēlis*** | as 9:5, 3:4 |
| 11:25–35's towns (r4): *Moladam, Bethphalet, Hasalsual, Mochonam, Enremmonem, Jarmutham, Gabo, Ajam, Gettaim, Hadid, Seboim, Neballatum, Lodam* | | ***Mōlādam, Bēthphālet, Hasalsūāl, Mochōnam, Ēnremmōnem, Jarmūtham, Gabō, Hādīd, Neballātum, Lōdam***; *Ajam, Gettaim, Seboim* kept | the settled *Mōlāda, Bēthphēlet, Hasersūāl, Remmōn* (Josh 15:26–28, 19:7); *Gettaim* as the settled *Gethaimum* (2 Sam 4:3), *Seboim* as the settled *Seboimōrum*, both unmarked; *Gabō* the ending of Castellio's *ā Gabo* |
| 12:1–26 (r4): *Iddo, Iddonis, Maadias, Belga, Belgæ, Jadajas, Jadajæ, Amocus, Amoci, Matthanias, Unnis, Marajas, Miliconis, Merajothi, Helcais, Genthonis, Moadiæ, Piltais, Mathanais, Sallais, Callais, Heber, Jaduam, Jaddua, Josedeci* | | ***Iddō, Iddōnis, Maadiās, Jadajās*** ×3, ***Āmōcus, Āmōcī, Matthaniās, Marajās, Milīconis, Merajōthī, Genthōnis, Mōadiæ, Jadūam, Jaddūa, Jōsedecī, Jojārībus***; the others kept | *Iddō-* Ezra's *Eddōnem*, the settled *Addōnis*; *Jōsedecī* Ezra's; *Heber* the settled (Gen 10:25) |
| 12:29–42 (r4): *Bethgalgale, Azarele, Malalai, Maai, Hanani, Meam, Eleāzar, Azer* | הַמֵּאָה; מָעַי | ***Bēthgalgale, Azarēle, Māai, Hanānī, Mēam***; *Malalai, Azer* kept; *Eleāzar* **confirmed** | *Bēth-* as the settled; *Galgal-* the settled *Galgala*; *Azer* (Ezer, עֵזֶר: Castellio's *a* for the tsere) unmarked |
| *Selemiæ, Phadajæ, Hananem* 13:13 (r4) | חָנָן | ***Hānānem***; the others kept | as *Hānān* |
| *Jōēdī* 11:7, *Eliōēnais* 12:41, *Zānōēnsēs* 3:13 (r1, r4: the ligature split) | יוֹעֵד; אֶלְיוֹעֵינַי; זָנוֹחַ | **confirmed** | Ezra's call 5: two vowels, not the preview's *œ* |

## Hard calls (for Nathan)

1. **3:13 *Hanum* → *Hanun*** (draft fix 1): recommended. If kept as Castellio's: drop the fix and the 3:13 row, and
   write *Hānum* (the qamets; the *u* then not the shureq's syllable, unmarked) in its place.
2. **Marked on the Hebrew alone** (99 rows; no settled form, Gaffiot or Greek long vowel, as 2 Kings' call 4, which
   Nathan kept, and Ezra's call 4): the builders and the genealogies (*Jādōn, Besōdiæ, Halōis, Hasūbus, Bārūchus,
   Phālāl, Īthīēlis, Gedōlīmī, Azrīcāmī, Gālālis* …), the Levites of 8–12 (*Hōdiās, Sērēbiās, Celīta, Hānān, Genthōn,
   Āmōcus* …), the towns of 11:25–35 (*Mochōnam, Jarmūtham, Hādīd, Neballātum, Lōdam*). Many have the Greek's ω/η too
   (*Hōdiās* Ὠδουΐα, *Nōadiæ* Νωαδία, *Hēnādādī* Ἠναδάδ, *Merēmōthus* Μεραμώθ, *Genthōn* Γανναθών, *Sōbēcus* Σωβήκ,
   *Hēzīr* Ἠζίρ, *Hallōhēs* Ἀλωής, *Metabeēlis* Μεταβεήλ). If Hebrew-only marks are dropped, these rows go (the endings'
   *-ās, -ī, -ā, -ō* in the same rows stay).
3. **The Hananiahs as *Ananīās*** (3:8, 3:30, 7:2, 10:23, 12:12, 12:41; Ananiah 3:23, the town 11:32): kept with the
   settled Acts' *ī*, as 2 Chronicles' rows (*Ananīā*, 26:11). By the Hebrew alone (חֲנַנְיָה, no hireq-yod) and 1 Kings
   call 2 they would be *Ananiās*, as Ezra marks Castellio's *Hananias* (10:28). If Nathan wants the Hebrew's, rows can
   follow for all eight (and 2 Chronicles' 26:11).
4. **Kept spellings** (Not proposed, above), chiefly **2:19 *Gesemus*** beside ***Gosemus*** 6:2, 6:6 and *Gosemō* 6:1
   (the same man; both in 1573) and **7:8 *Pharaso*** beside *Pharos-* (1573 the same). Say if any should be made one.
5. **The genitive *-ī*** on the genealogies' second-declension names (22 rows: *Haccōsī, Hārimī, Bārūchī, Jojārībī,
   Hēnādādī, Sanaballatī* …): the ending, as Ezra's *Jōsedecī*, *Phahathmōabī*; with it the dative and ablative
   *Sanaballatō, Gosemō*.
6. **7:52 *Nephussīmō***: Ezra 2:50's *Nephūsīmō* follows the Qere נְפוּסִים; Nehemiah's Qere is נְפִישְׁסִים (hireq-yod
   twice), so Castellio's *u* (taken from Ezra) is left unmarked and only the last *ī* marked. One family, two forms;
   if Nathan prefers one form, *Nephūssīmō* would follow Ezra. Likewise **7:46 *Hasūphā*** is kept from Ezra though
   Nehemiah writes the vowel defectively (חֲשֻׂפָא, qibbuts): one family, one form.

## The rest (checked, kept)

| Person / place / people | Preview | Settled |
|---|---|---|
| Kings, peoples and places | *Artaxerx-, Dārīī, Persæ, Nabūchodonosor, Babylōniæ, Assyriæ, Syriæ, Sūsīs, Arabs, Arabī, Arabēs, Ammonīta, -æ, Azōtiī, Samarītānōs, Tyrī, Hierosolym-, Hierosolymītān-, Jūdæ-, Isrāēl-, Ægyptō, Pharaōn-, Chaldæōrum, Ūre, Sīnam, Sēhōnis, Hesebōniī, Bāsānæ, Chananæ-, Hettæam, Amorræam, Jebūsæam, Mōabīta, Balaamum* | the same (Gaffiot *Artaxerxēs, Dārīus*; the rest settled) |
| Towns of 11:25–36 and 7:25–38 | *Cariatharbam, Dībōnem, Cabseēl, Jēsūam, Bersabam, Bersabā, Siceleg, Saraam, Zānōam, Odollāmam, Lāchīm, Azēcam, Hennōmī, Machmās, Bēthēl, Anāthōta, Nōbam, Ananīam, Hāsōr, Rāmam, Gabaōne, Bēthlehemītæ, Netōphænsēs, Anāthōtēnsēs, Cariathjārīmēnsēs, Cephīrānī, Bērōthēnsēs, Gabāēnsēs, Machmāntīnī, Bēthēlēnsēs, Hajēnsēs, Nebōnis, Ōnōne, Ōnōnem, Senāā, Ōphel, Ōphelis* | the same (settled or Ezra 2) |
| Priests, Levites and families settled or in Ezra | *Aharōn-, Mōs-, Dāvīdis, Solomōn-, Āsāph-, Jeduthūnis, Sadōc-, Achitōbō, Helci-, Āzari-, Zacharī-, Jēremī-, Jōācim-, Jojād-, Eliāsīb-, Jōhann-, Jonathān-, Jōsēphus, Esdr-, Zorobabel-, Salathiēlis, Jēsū-, Cadmīēl-, Bānis, Bennūis, Mosollām-, Maasej-, Semej-, Melchi-, Mathani-, Sechenī-, Amari-, Mijāmin, Miniāmin-, Ābīās, Ābīæ, Abdiās, Achiās, Adōnias, Ezechiās, Sedecīās, Michæ-, Micha, Zechris, Zabdis, Jāchīn, Jāmīn, Jōēl, Jūdās, Phāre, Zarā, Mahalaleēlem, Ōsēa, Sarajas, Elamus, Heber, Ēzer, Hūris, Ozīēl, Barachīæ, Ūrīæ, Rēchābī, Baanæ, Sammūa, Nathanaēl-, Eliācīmus, Nūnis, Jōsuæ* | the same |
| Ezra 2's list repeated in 7:7–65 | *Zorobabele, Jēsūā, Nehemiā, Belsāne, Baanā, Elamō, Zachæō, Bēbai, Adōnīcāmō, Ādīne, Ātēre, Hāsumō, Bēsai, Hārimō, Senāā, Jadajā, Emmēre, Phashūre, Ōdaviæ, Sellumō, Talmōne, Sōbai, Sīhā, Hasūphā, Tabbāōthō, Phādōne, Lebānā, Hānāne, Giddēle, Raajā, Rasīne, Necōdā, Gazāmō, Uzā, Phāsēā, Mūnīmō, Bacbūcō, Hacūphā, Harsā, Sīsarā, Thāmā, Nasīā, Hatīphā, Sōtai, Sōpherethō, Darcōne, Saphatiā, Hattīle, Sebāimēnsēs, Thēlmelā, Thēlharsa, Cherūbus, Emmēr, Habajā, Haccōsō, Atersāthā* | Ezra's names rows (r2's, merged) |
| Unmarked by the Hebrew (no long vowel, or Castellio's vowel not the Hebrew's) | *Abda, Adna, Ahzais, Amassais, Amris, Amsis, Azgadus, Bavais, Begoais, Beguai, Belga, Belgæ, Belgais, Bennoi, Bonnis, Bunis, Bunnis, Callais, Gabbaisallais, Gahare, Gesemus, Gosemus, Hachaliæ, Harajæ, Hasabaniæ, Hasabna, Hattus, Hazajæ, Helcais, Malalai, Mathanais, Ozis, Phalaliæ, Phileha, Piltais, Sabbethais, Sabethais, Sallais, Sallus, Salmai, Sanaballatus, Sarejas, Sellum, Unnis, Uziam, Zabbais, Zattus, Azer, Casleu, Ajam, Gettaim, Seboim* | |

## Noticed, not changed

- **Settled Gen 46:5 *profectus est Jācōbus Bersaba*** ("Jacob rose up from Beersheba", מִבְּאֵר שָׁבַע): an ablative of
  the place left, without a preposition, left short beside the settled *ā Bersabā* (Gen 28:10, Jacob leaving the same
  town) and *Bersabā* (2 Kgs 12:1); the settled *Bersaba* elsewhere (Gen 21:31, 26:33) is the nominative. Another of
  the settled short first-declension ablatives Ezra's names reader listed (Num 26:23, 26:38, 26:44; Gen 36:10–16). For
  Nathan's hand, if wanted (checked to occur once in `text/GEN.usfm`):
  **Apply:** `Gen.46.5` la: `Jācōbus Bersaba, missīs` → `Jācōbus Bersabā, missīs`
- **Brenton's Nehemiah** is in `sources/parallel/lxx/Ezra.tsv` as 2 Esdras 11–23 (Hebrew numbering), against r2's and
  r3's "not in `sources/parallel/lxx/`" (for the notes reader: 6:9, 9:7 can be checked there).
- The preview's names taken for common words or other names (each fixed by a row or already by the readers): *Accubō*
  (the verb, 7:45), *Cīa* (Gaffiot's island, 7:47), *Āmōne* (from *amō*, but right), *Azāniæ* (a mark from nowhere),
  *Anān* (one mark of two).

## Report

- **Rows**: 178 in `names-forms.tsv` (*Sērēbiās* 6, *Hōdiās* 5, *Nehemiās, Jojārībī, Jadajās, Hēnādādī, Bacbuciās* 3
  each, the rest one or two); 1 overrides a merged row (r3's *Hasbadanā*, 8:4), 177 replace preview forms. One row
  assumes the draft fix (3:13).
- **Draft fixes proposed** (1, 1 Apply line): *Hanum → Hanun* (3:13).
- **For Nathan**: calls 1 (*Hanun*), 2 (Hebrew-only marks, 99 rows), 3 (*Ananīās* kept from Acts and 2 Chronicles), 4
  (kept spellings: *Gesemus/Gosemus*, *Pharaso*), 5 (the genitive *-ī*, 22 rows), 6 (*Nephussīmō*, *Hasūphā*); Noticed:
  Gen 46:5 *Bersaba* (an Apply line), and Brenton's Nehemiah is in the repo.
