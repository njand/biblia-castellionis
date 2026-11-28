# 1 Chronicles 1–12: one spelling per person and place (unifier U1, 2026-11-27)

Decision 88 (Nathan, 2026-11-27): "Unify spellings for names that refer to the same person/place", the settled books
edited too. This reverses the names readers' rule of keeping Castellio's own variants (N1–N2 kept *Esron*, *Talmais*,
*Melchisuam*, *Salphadus*, *Ioramus* … because 1554 has them). The printed text (`text/orig/1CH.usfm`) keeps 1738's
spellings whatever is decided here. With it, Nathan's second decision of the day (`names-settled-2026-11-27.md` §5):
the *-yāh* names take a vocalic *i* (*Banaiās*), applied here in §b2.

**Method.** Every capitalized name of 1 Chr 1–12 in `text/draft/1CH.preview.usfm` was paired with the KJV name of its
verse (by order where the counts agree, otherwise by likeness of letters), and so was every settled verse
(`data/gold/`, Genesis–2 Kings); the two sides were compared under the same English name, and the parallel chapters
read side by side: ch. 1 with Gen 5, 10, 11, 25, 36; ch. 2 with Gen 38, 46, Num 26, Ruth 4, 1 Sam 16–17, Josh 7,
Exod 31; ch. 3 with 2 Sam 3, 5 and the kings; ch. 4 with Num 26, Josh 15, 19; ch. 5 with Gen 46, Num 26, 32,
Deut 3; ch. 6 with Exod 6, Num 3, 1 Sam 1, Josh 21; ch. 7 with Gen 46, Num 26, Josh 17; ch. 8–9 with each other
(the same family twice, 8:29–40 = 9:35–44) and 1 Sam 14, 31; ch. 10 with 1 Sam 31; ch. 11 with 2 Sam 5 and 23.
Every Hebrew word quoted below for 1 Chronicles was checked by script against `sources/parallel/wlc/1Chr.tsv`
(consonants; ch. 6 at the Hebrew's numbering, KJV 6:16 = 6:1).

**Rules followed** (the brief): the settled form wins; where the settled books disagree for the same person or
place, the form they use most (M), or if tied the one nearer the Hebrew (H), and the other settled places change
(§c); a person or place spelled two ways within 1 Chronicles alone takes the book's more frequent form, or the one
nearer the Hebrew (B). **Unified only where the Hebrew name is the same** (the same consonants, a vowel letter
aside) and the person or place certainly the same. Where Castellio follows another Hebrew form of the same person's
name (*Toah* / *Tohu*, *Hezro* / *Hezrai*, *Gershom* / *Gershon*), nothing is changed: that is question 1. New
Testament forms are not touched (question 4).

**Output**: `unify1-forms.tsv`, **173 rows** (129 for the respelled words of §b1, 41 for §b2, three *-ās*
nominatives). §b1 has 129 Apply lines, §b2 42, §c 10. Every Apply line's old words were checked to occur exactly once
in their verse (`review check --all`, below). Notes for U2 at the end.

## a. The pairs unified

The verse's form in 1 Chronicles (the preview), the settled forms with their places, the winner. *Why*: S = the
settled form; M, H, B as above.

| Person / place | Hebrew (1 Chr) | 1 Chronicles | Settled | Winner | Why |
|---|---|---|---|---|---|
| Madai, Japheth's son | מָדַי | 1:5 *Madais* | *Madæus* (Gen 10:2) | *Madæus* | S |
| Tubal | תֻבַל | 1:5 *Tubal* | *Thubal* (Gen 10:2) | *Thubal* | S |
| Meshech, Japheth's son | מֶשֶׁךְ | 1:5 *Mesechus* | *Mesecus* (Gen 10:2) | *Mesecus* | S |
| Ashkenaz | אַשְׁכְּנַז | 1:6 *Ascanes* | *Ascanās* (Gen 10:3) | *Ascanās* | S |
| Togarmah | תוֹגַרְמָה | 1:6 *Thogormās* (N1's row) | *Thogorma* (Gen 10:3) | *Thogorma* | S; N1's *-ās* row drops |
| Tarshish, Javan's son | תַּרְשִׁישָׁה | 1:7 *Tharsisa* | *Tharsis* (Gen 10:4) | *Tharsis* | S (Castellio's *-a* is the Hebrew's locative *he*) |
| Kittim | כִּתִּים | 1:7 *Cethimus* | *Cittimus* (Gen 10:4) | *Cittimus* | S |
| Seba | סְבָא | 1:9 *Sabatham* | *Sabatam* (Gen 10:7) | *Sabatam* | S |
| Raamah | רַעְמָא | 1:9 *Regmam, Regma* | *Ragmam, Ragma* (Gen 10:7) | *Ragm-* | S |
| Sabtecha | סַבְתְּכָא | 1:9 *Sabathacham* | *Sabathacam* (Gen 10:7) | *Sabathacam* | S (draft fix §4.1 gave *Sabathacham* from 1554; the settled *-cam* now wins) |
| Dedan, Raamah's son | דְדָן | 1:9 *Dadanem* | *Dodanem* (Gen 10:7) | *Dodanem* | S |
| Lehabim | לְהָבִים | 1:11 *Laabim* | *Lahabim* (Gen 10:13) | *Lahabim* | S |
| Naphtuhim | נַפְתֻּחִים | 1:11 *Naphtuhim* | *Naphtuim* (Gen 10:14) | *Naphtuim* | S |
| Heth | חֵת | 1:13 *Hethum* | *Hetum* (Gen 10:15) | *Hetum* | S |
| Lud, Shem's son | לוּד | 1:17 *Ludus* | *Lydus* (Gen 10:22) | *Lydus* | S |
| Uz, Aram's son | עוּץ | 1:17 *Uzus* | *Usum* (Gen 10:23) | *Usus* | S |
| Reu | רְעוּ | 1:25 *Ragus* | *Reum, Reus* (Gen 11:18, 20) | *Reus* | S |
| Serug | שְׂרוּג | 1:26 *Serugus* | *Sarugum, Sarugus* (Gen 11:20, 22) | *Sarugus* | S |
| Jetur | יְטוּר | 1:31 *Jatur* | *Jetūr* (Gen 25:15, names-settled §2.4) | *Jetūr* | S (the fix §2.4 announced) |
| Kedemah | קֵדְמָה | 1:31 *Cedma* | *Cedema* (Gen 25:15) | *Cedema* | S |
| Zimran | זִמְרָן | 1:32 *Zamrām* | *Zamrānem* (Gen 25:2) | *Zamrān* | S (the nominative of the settled stem) |
| Ishbak | יִשְׁבָּק | 1:32 *Isbōcus* | *Isbōccum* (Gen 25:2) | *Isbōccus* | S |
| Dedan, Jokshan's son | דְּדָן | 1:32 *Dadān* | *Dodānem*, *Dodān* (Gen 25:3) | *Dodān* | S |
| Jaalam | יַעְלָם | 1:35 *Jeglomus* | *Jalāmum, Jalāmus* (Gen 36:5, 14, 18) | *Jalāmus* | S |
| Gatam | גַּעְתָּם | 1:36 *Gaatāmus* | *Gathāmum* (Gen 36:11), *Gatāmus* (36:16) | *Gatāmus* | H: settled tied 1–1; the tav has dagesh (*t*); Gen 36:11 follows, §c |
| Kenaz, Eliphaz's son | קְנַז | 1:36 *Cenas* | *Cenazum, Cenazus* (Gen 36:11, 15) | *Cenazus* | S (1:53's duke: §d) |
| Amalek, Eliphaz's son | עֲמָלֵק | 1:36 *Amālēchus* | *Amālēcum, Amālēcus* (Gen 36:12, 16) | *Amālēcus* | S for the man; the people are *Amālēch-* (§d, question 3) |
| Nahath, Reuel's son | נַחַת | 1:37 *Nahathus* | *Nahatum, Nahatus* (Gen 36:13, 17) | *Nahatus* | S |
| Mizzah | מִזָּה | 1:37 *Meza* | *Mizam, Miza* (Gen 36:13, 17) | *Miza* | S |
| Zibeon | צִבְעוֹן | 1:38, 1:40 *Sebeōn, Sebeōnis* | *Sibeōn, Sibeōnis* (Gen 36:2, 20, 24, 29) | *Sibeōn-* | S |
| Hori, Lotan's son | חֹרִי | 1:39 *Hōrim* | *Hōrium* (Gen 36:22) | *Hōrium* | S |
| Manahath, Shobal's son | מָנַחַת | 1:40 *Mānahathus* | *Mānahatum* (Gen 36:23) | *Mānahatus* | S (8:6's town *Mānahatham* is a place, left) |
| Cheran | כְּרָן | 1:41 *Charān* | *Carānem* (Gen 36:26) | *Carān* | S |
| Bilhan, Ezer's son | בִּלְהָן | 1:42 *Balaān* | *Baleānem* (Gen 36:27) | *Baleān* | S |
| Zaavan | זַעֲוָן | 1:42 *Zaanān* | *Zavānem* (Gen 36:27) | *Zavān* | S (Castellio's *n* for the *vav* here; the Hebrew is the same) |
| Uz, Dishan's son | עוּץ | 1:42 *Hūzus* | *Ūzum* (Gen 36:28) | *Ūzus* | S |
| Bela, king of Edom | בֶּלַע | 1:43–44 *Bala, Balā* | *Bela, Belā* (Gen 36:32–33) | *Bel-* | S |
| Hadad, king of Edom (two) | הֲדַד | 1:46, 47, 50, 51 *Adadus, Adadō* | *Hadadus, Hadadō* (Gen 36:35–36, 39) | *Hadad-* | S |
| Rehoboth by the river | רְחֹבוֹת | 1:48 *Rohōbōthis* | *Robōthō* (Gen 36:37) | *Robōthis* | S (the stem; the case Castellio's) |
| Mehetabel | מְהֵיטַבְאֵל | 1:50 *Metabeēl* | *Meētabēlem* (Gen 36:39) | *Meētabēl* | S (its nominative) |
| Mezahab | מֵי זָהָב | 1:50 *Mezahabī* | *Mezaabī* (Gen 36:39) | *Mezaabī* | S |
| Oholibamah, the duke | אָהֳלִיבָמָה | 1:52 *Oolībāma* | *Olībāma* (Gen 36:41) | *Olībāma* | S (the duke; Esau's wife is *Oolībāma*, another person) |
| Pinon | פִּינֹן | 1:52 *Pīnōn* | *Phīnōn* (Gen 36:41) | *Phīnōn* | S |
| Hezron, Perez's son | חֶצְרוֹן | 2:9 *Esrōn* | *Hesrōn, Hesrōnem* (Gen 46:12, Num 26:21, Ruth 4:18–19) and 1 Chr 2:5, 2:18–25 | *Hesrōn* | S (N1 kept 1554's *Esron*; decision 88 unifies) |
| Amminadab, Nahshon's father | עַמִּינָדָב | 2:10 *Amīnādābum, Amīnādābus* | *Ammīnādāb-* (Exod 6:23, Num 1:7, Ruth 4:19–20) | *Ammīnādāb-* | S (NT *Amīnādāb-*, Matt 1:4: §d) |
| Nahshon | נַחְשׁוֹן | 2:10–11 *Nahassōnem, Nahassōn* | *Nahasōn, Nahasōnem* (Num 1:7 …, Ruth 4:20) | *Nahasōn-* | S |
| Bezaleel | בְּצַלְאֵל | 2:20 *Beseleēlem* | *Beselēl, Beselēlem* (Exod 31:2, 36:1 …) | *Beselēlem* | S |
| Ephrath, Caleb's wife | אֶפְרָת, אֶפְרָתָה | 2:19 *Ephrātham*, 2:50 and 4:4 *Ephrāthæ*, 2:24 *Ephrātā* | — (the town *Ephrāt-*, Gen 35:16, is another referent) | *Ephrāth-* | B: 3 to 1 in the book (edition point 8) |
| Madmannah | מַדְמַנָּה | 2:49 *Madmenæ* | *Medemena* (Josh 15:31) | *Medemenæ* | S |
| Eshtaol (the Eshtaolites) | אֶשְׁתָּאֻלִי | 2:53 *Esthāōleī* | *Estāōl, Estāōle* (Josh 15:33, Judg 13:25, 18:2 …) | *Estāōleī* | S (the stem) |
| Netophah (the Netophathites) | נְטוֹפָתִי | 2:54 *Netōphātis*, 9:16 *Netōphātiōs*, 11:30 *Netōphātīta* ×2 | *Nethōphātēnsis* (2 Sam 23:28, 29: the same two heroes), *Netōphātīta* (2 Kgs 25:23) | *Nethōph-*; 11:30 *Nethōphātēnsis* | M (2 to 1); the heroes take their settled epithet whole; 2 Kgs 25:23 follows, §c |
| Talmai, king of Geshur | תַּלְמַי | 3:2 *Talmais* | *Thomais* (2 Sam 3:3), *Tholmaim* (2 Sam 13:37) | *Tholmais* | H: settled tied 1–1; *Tholm-* keeps the Hebrew's *l*; 2 Sam 3:3 follows, §c |
| Kenaz, Othniel's father | קְנַז | 4:13 *Cenazī* | *Cenezī* (Josh 15:17, Judg 1:13, 3:9, 3:11) | *Cenezī* | S (4:15's Kenaz is another man, left) |
| Eshtemoa (the town) | אֶשְׁתְּמֹעַ | 4:17 *Esthamōæ*, 6:57 *Esthemea* | *Estemōam* (Josh 21:14, the same Levitical city), *Estemō* (Josh 15:50), *Estamōānīs* (1 Sam 30:28) | *Estemō-* | M (2 to 1); 1 Sam 30:28 follows, §c; 4:19's man *Asthamōa* §d |
| Zerah, Simeon's son | זֶרַח | 4:24 *Zera* | *Zarā* (Num 26:13) | *Zara* | S (Exod 6:15 calls him Zohar, *Sōchar*) |
| Hazar-shual | חֲצַר שׁוּעָל | 4:28 *Hazarsūāl* | *Hasersūāl* (Josh 15:28, 19:3) | *Hasersūāl* | S |
| Ezem | עֶצֶם | 4:29 *Ezemam* | *Āsem* (Josh 15:29, 19:3) | *Āsem* | S (indeclinable as in Joshua) |
| Hazar-susim | חֲצַר סוּסִים | 4:31 *Hazarsūsīmam* | *Hasersūsa* (Josh 19:5, חֲצַר סוּסָה) | *Hasersūsīmam* | S for *Haser-* only; the ending follows each verse's Hebrew |
| Carmi, Reuben's son | כַּרְמִי | 5:3 *Charmis* | *Carmīm* (Gen 46:9), *Carmis* (Num 26:6), *Charmis* (Exod 6:14) | *Carmis* | M (2 to 1); Exod 6:14 follows, §c. Achan's father (2:7, 4:1, Josh 7:1 *Charmis*) is another man |
| Salcah | סַלְכָה | 5:11 *Salcam* | *Salcham* (Deut 3:10, Josh 12:5, 13:11) | *Salcham* | S |
| Senir | שְׂנִיר | 5:23 *Senīr* | *Sanīr* (Deut 3:9) | *Sanīr* | S |
| Shimei, Gershon's son | שִׁמְעִי | 6:17 *Semeis* | *Simeīm* (Exod 6:17), *Simeis* (Num 3:18) | *Simeis* | S (6:42's Shimei and 6:29's Merarite are other men, left) |
| Jeroham, Elkanah's father | יְרֹחָם | 6:27 *Jorāmus, Jorāmī*, 6:34 *Jorāmī* | *Jerōhāmī* (1 Sam 1:1) | *Jerōhām-* | S (N2 kept 1554's *Ioramus*; decision 88 unifies) |
| Zerahiah, the priest | זְרַחְיָה | 6:51 *Rahiās* | — (6:6 *Zarajam, Zarajās*, the same man; *Zaraiam, Zaraiās* by §b2) | *Zaraiās* | B: 2 to 1, and the Hebrew’s *z* |
| Meraioth, the priest | מְרָיוֹת | 6:52 *Merajōtus* | — (6:6–7 *Merajōthum, Merajōthus*, 9:11 *Merajōthī*) | *Merajōthus* | B: 3 to 1 |
| Beth-shemesh | בֵּית שֶׁמֶשׁ | 6:59 *Bēthsames* | *Bēthsemem* (Josh 21:16, 1 Sam 6:9 …), *Bēthsemes* (Josh 19:38) | *Bēthsemes* | S |
| Geba | גֶּבַע | 6:60 *Gabaa*, 8:6 *Gabaæ* | *Gabam* (Josh 21:17, the same city), *Gaba* (Josh 18:24) | *Gaba, Gabæ* | S (other settled Gebas are mixed with Gibeah: §d) |
| Golan | גּוֹלָן | 6:71 *Gaulānem* | *Gaulōn* (Josh 21:27), *Gaulōnem* (Josh 20:8) | *Gaulōnem* | S |
| Daberath | דָּבְרַת | 6:72 *Dābratham* | *Dābereth* (Josh 19:12, 21:28) | *Dābereth* | S (draft fix §4.6's *Dabratham* is 1554's; the settled form now wins) |
| Kedesh in Galilee | קֶדֶשׁ | 6:76 *Cadem* | *Cedes* (Josh 19:37, 21:32), *Cedesam* (Josh 20:7, Judg 4:9 …), *Cadem* (2 Kgs 15:29) | *Cedesam* | M; 2 Kgs 15:29 follows, §c (6:72's Kedesh in Issachar: §d) |
| Bezer | בֶּצֶר | 6:78 *Bezer* | *Beser* (Deut 4:43, Josh 20:8, 21:36) | *Beser* | S (7:37's man *Beserem* agrees) |
| Jahaz(ah) | יַהְצָה | 6:78 *Jazam* | *Jāsa* (Josh 13:18, 21:36), *Jāsam* (Num 21:23, Judg 11:20) | *Jāsam* | S |
| Shimron, Issachar's son | שִׁמְרוֹן | 7:1 *Semerōn* | *Simerōnem* (Gen 46:13), *Simerōne* (Num 26:24) | *Simerōn* | S |
| Huppim | חֻפִּם, חֻפִּים | 7:12 *Huphimus*, 7:15 *Huphimō* | *Huppīm* (Gen 46:21) | *Huppim-* | S for the letters; the stem stays unmarked as N2 read 7:12's Hebrew (§d: Num 26:39's *Hūphām* is another Hebrew form) |
| Jahzeel, Naphtali's son | יַחֲצִיאֵל / יַחְצְאֵל | 7:13 *Jazīēl* | *Jaseēlem* (Gen 46:24), *Jaseēle* (Num 26:48) | *Jaseēl* | S (the consonants the same; the *yod* a vowel letter) |
| Guni, Naphtali's son | גּוּנִי | 7:13 *Gūnis* | *Cūnīm* (Gen 46:24), *Cūnī* (Num 26:48) | *Cūnis* | S (5:15's Gadite *Gūnis* is another man, left) |
| Jezer | יֵצֶר | 7:13 *Jēzer* | *Jēserem* (Gen 46:24), *Jēsere* (Num 26:49) | *Jēser* | S |
| Zelophehad | צְלָפְחָד | 7:15 *Salphādus* ×2 | *Salphaādus, Salphaādī* (Num 26:33, 27:1 …, Josh 17:3) | *Salphaādus* | S (N2 kept 1554's *Salphadus*; decision 88 unifies) |
| Shuthelah, Ephraim's son | שׁוּתֶלַח | 7:20 *Sūthela, Sūthelæ* | *Sūthalā, Sūthalæ* (Num 26:35–36) | *Sūthal-* | S (7:21's Shuthelah is a descendant, left) |
| Elishama, Ammihud's son | אֱלִישָׁמָע | 7:27 *Elīsāmas* (7:26 *Elīsāmam*) | *Elīsāma* (Num 1:10, 7:48, 10:22) | *Elīsāma* | S (the nominative) |
| Nun, Joshua's father | נוֹן (here), נוּן | 7:27 *Nōnem, Nōn* | *Nūnis* (Exod 33:11, Num, Deut, Josh, 1 Kgs 16:34: 28×) | *Nūnem, Nūn* | S (r4 kept the holem of this verse; decision 88 unifies) |
| Beth-shean | בֵּית שְׁאָן | 7:29 *Bēthsean* | *Bēthsānem* (Josh 17:11), *Bēthsānis* (1 Sam 31:10, 12) | *Bēthsān* | S (the nominative) |
| Taanach | תַּעְנַךְ | 7:29 *Thanacum* | *Thanachum* (Judg 1:27, 5:19, 1 Kgs 4:12), *Thanach* (Josh 12:21, 21:25) | *Thanachum* | S |
| Ishvah, Ishvi | יִשְׁוָה, יִשְׁוִי | 7:30 *Isua, Isuais* | *Isvam, Isvīm* (Gen 46:17), *Isvī* (Num 26:44) | *Isva, Isvais* | S: 1738 prints *Isua, Isuais* with its *u* for *v* (as *Iauan*), which the draft's u/v step left a vowel |
| Beriah, Asher's son | בְּרִיעָה | 7:30–31 *Barīa, Barīæ* | *Berīam* (Gen 46:17), *Berīā, Berīæ* (Num 26:44–45) | *Berī-* | S (7:23 Ephraim's son and 8:13 the Benjamite are other men, left) |
| Bela, Benjamin's son | בֶּלַע | 8:1 *Balam*, 8:3 *Balæ* | *Belam* (Gen 46:21), *Bela, Belæ* (Num 26:38, 40); 1 Chr 7:6–7 *Bela, Belæ* | *Bel-* | S |
| Malchi-shua, Saul's son | מַלְכִּישׁוּעַ | 8:33, 10:2 *Melchīsūam* | *Malchīsūam* (1 Sam 14:49, 31:2); 1 Chr 9:39 | *Malchīsūam* | S (N2 kept 1554's two spellings; decision 88 unifies) |
| Ahaz, Micah's son | אָחָז | 8:35–36 *Ahazum, Ahazus* | — (9:41–42 *Achazum, Achazus*, the same man; the king *Achazus*, 2 Kgs 16) | *Achaz-* | B: tied 2–2 in the book; the settled spelling of the same Hebrew name |
| Azmaveth, Jehoaddah's son | עַזְמָוֶת | 8:36 *Azmatum* | — (9:42 *Azmothum*, the same man) | *Azmothum* | B (Nathan declined 1554's *Azmotum*, §5.5; this is the book's own form) |
| Binea | בִּנְעָא | 8:37 *Banam* | — (9:43 *Banaam*, the same man) | *Banaam* | B: tied; *Banaam* keeps the *ayin*'s vowel |
| Bocheru | בֹּכְרוּ | 8:38 *Bōchris* | — (9:44 *Bōchrus*, the same man) | *Bōchrus* | B: tied; *-us* is the Hebrew's final *u* |
| Pithon | פִּיתוֹן | 9:41 *Phīthōnem* | — (8:35 *Pīthōnem*, the same man) | *Pīthōnem* | B: tied; the Hebrew's *pe* with dagesh |
| Moza, Zimri's son | מוֹצָא | 9:42–43 *Mōsam, Mōsa* | — (8:36–37 *Mōzam, Mōza*, the same man; 2:46 *Mōzam*, Caleb's son, the same name) | *Mōz-* | B: 3 to 2 in the book |
| Jabesh-gilead | יָבֵשׁ, יָבֵישָׁה | 10:12 *Jābēsam, Jābēsæ* | *Jābem* (1 Sam 11:1), *Jābemque, Jābe* (1 Sam 31:12–13, the parallel) | *Jābem, Jābe* | S (the parallel verse's words) |
| Hachmoni (Jashobeam's father) | חַכְמוֹנִי | 11:11 *Hachmōnis* | *Hacmōnis* (2 Sam 23:8, the same hero); 1 Chr 27:32 | *Hacmōnis* | S |
| Adullam | עֲדֻלָּם | 11:15 *Odollām* | *Adullām* (Josh 15:35, 2 Sam 23:13, the parallel), *Adullāmam* (1 Sam 22:1) | *Adullām* | S |
| Kabzeel (Benaiah's town) | קַבְצְאֵל | 11:22 *Capsēlēnsis* | *Cabseēlēnsis* (2 Sam 23:20), *Cabseēl* (Josh 15:21) | *Cabseēlēnsis* | S |
| the Pelonite | הַפְּלוֹנִי | 11:27 *Phalōnius* (Helez), 11:36 *Phalōniēnsis* (Ahijah), 27:10 *Phallōniēnsis* (Helez, U2) | — (2 Sam 23:26 *Phaltius* is another Hebrew word, הַפַּלְטִי) | *Phalōniēnsis* | B: the book's two of three, for the same place and for Helez's one epithet |
| Ikkesh, Ira's father | עִקֵּשׁ | 11:28 *Iccis* | *Accis* (2 Sam 23:26); 1 Chr 27:9 | *Accis* | S |
| the Anathothite (Abiezer) | הָעֲנְּתוֹתִי | 11:28 *Anāthōthānus* | *Anāthōthēnsis* (2 Sam 23:27, the same hero); 1 Chr 12:3, 27:12 | *Anāthōthēnsis* | S |
| the Ahohite (Ilai = Zalmon) | הָאֲחוֹחִי | 11:29 *Ahōhēnsis* | *Achojēnsis* (2 Sam 23:28) | *Achojēnsis* | S (11:12 *Achōīta*, 27:4 *Ahōhīta*: §d) |
| Azmaveth the hero | עַזְמָוֶת | 11:33 *Azmothus* | *Azmavethus* (2 Sam 23:31) | *Azmavethus* | S (8:36, 9:42's man and 12:3's father left: §d) |
| the Shaalbonite (Eliahba) | הַשַּׁעַלְבֹנִי | 11:33 *Saalbōnēnsis* | *Salabōnēnsis* (2 Sam 23:32) | *Salabōnēnsis* | S |
| the Ithrite (Ira) | הַיִּתְרִי | 11:40 *Jethræus* | *Jethrius* (2 Sam 23:38 ×2) | *Jethrius* | S |

## b1. Draft fixes: the unified spellings (1 Chronicles)

**Decision:** accept (Claude, under decision 88: Nathan, 2026-11-27, "Unify spellings for names that refer to the same person/place")

Against `text/draft/1CH.usfm` (unmarked; the forms rows in `unify1-forms.tsv` give the edition's form of each new
word). Each line is the pair of §a with the same verse.

1. All 129, in verse order.
    **Apply:** `1Chr.1.5` la: `Madais` → `Madaeus`
    **Apply:** `1Chr.1.5` la: `Tubal` → `Thubal`
    **Apply:** `1Chr.1.5` la: `Mesechus` → `Mesecus`
    **Apply:** `1Chr.1.6` la: `Ascanes` → `Ascanas`
    **Apply:** `1Chr.1.6` la: `Thogormas` → `Thogorma`
    **Apply:** `1Chr.1.7` la: `Tharsisa` → `Tharsis`
    **Apply:** `1Chr.1.7` la: `Cethimus` → `Cittimus`
    **Apply:** `1Chr.1.9` la: `Sabatham` → `Sabatam`
    **Apply:** `1Chr.1.9` la: `Regmam` → `Ragmam`
    **Apply:** `1Chr.1.9` la: `Sabathacham` → `Sabathacam`
    **Apply:** `1Chr.1.9` la: `Regma` → `Ragma`
    **Apply:** `1Chr.1.9` la: `Dadanem` → `Dodanem`
    **Apply:** `1Chr.1.11` la: `Laabim` → `Lahabim`
    **Apply:** `1Chr.1.11` la: `Naphtuhim` → `Naphtuim`
    **Apply:** `1Chr.1.13` la: `Hethum` → `Hetum`
    **Apply:** `1Chr.1.17` la: `Ludus` → `Lydus`
    **Apply:** `1Chr.1.17` la: `Uzus` → `Usus`
    **Apply:** `1Chr.1.25` la: `Ragus` → `Reus`
    **Apply:** `1Chr.1.26` la: `Serugus` → `Sarugus`
    **Apply:** `1Chr.1.31` la: `Jatur` → `Jetur`
    **Apply:** `1Chr.1.31` la: `Cedma` → `Cedema`
    **Apply:** `1Chr.1.32` la: `Zamram` → `Zamran`
    **Apply:** `1Chr.1.32` la: `Isbocus` → `Isboccus`
    **Apply:** `1Chr.1.32` la: `Dadan` → `Dodan`
    **Apply:** `1Chr.1.35` la: `Jeglomus` → `Jalamus`
    **Apply:** `1Chr.1.36` la: `Gaatamus` → `Gatamus`
    **Apply:** `1Chr.1.36` la: `Cenas` → `Cenazus`
    **Apply:** `1Chr.1.36` la: `Amalechus` → `Amalecus`
    **Apply:** `1Chr.1.37` la: `Nahathus` → `Nahatus`
    **Apply:** `1Chr.1.37` la: `Meza` → `Miza`
    **Apply:** `1Chr.1.38` la: `Sebeon` → `Sibeon`
    **Apply:** `1Chr.1.39` la: `Horim` → `Horium`
    **Apply:** `1Chr.1.40` la: `Manahathus` → `Manahatus`
    **Apply:** `1Chr.1.40` la: `Sebeonis` → `Sibeonis`
    **Apply:** `1Chr.1.41` la: `Charan` → `Caran`
    **Apply:** `1Chr.1.42` la: `Balaan` → `Balean`
    **Apply:** `1Chr.1.42` la: `Zaanan` → `Zavan`
    **Apply:** `1Chr.1.42` la: `Huzus` → `Uzus`
    **Apply:** `1Chr.1.43` la: `Bala` → `Bela`
    **Apply:** `1Chr.1.44` la: `Bala` → `Bela`
    **Apply:** `1Chr.1.46` la: `Adadus` → `Hadadus`
    **Apply:** `1Chr.1.47` la: `Adado` → `Hadado`
    **Apply:** `1Chr.1.48` la: `Rohobothis` → `Robothis`
    **Apply:** `1Chr.1.50` la: `Adadus` → `Hadadus`
    **Apply:** `1Chr.1.50` la: `Metabeel` → `Meetabel`
    **Apply:** `1Chr.1.50` la: `Mezahabi` → `Mezaabi`
    **Apply:** `1Chr.1.51` la: `Adado` → `Hadado`
    **Apply:** `1Chr.1.52` la: `Oolibama` → `Olibama`
    **Apply:** `1Chr.1.52` la: `Pinon` → `Phinon`
    **Apply:** `1Chr.2.9` la: `Esron` → `Hesron`
    **Apply:** `1Chr.2.10` la: `Aminadabum` → `Amminadabum`
    **Apply:** `1Chr.2.10` la: `Aminadabus` → `Amminadabus`
    **Apply:** `1Chr.2.10` la: `Nahassonem` → `Nahasonem`
    **Apply:** `1Chr.2.11` la: `Nahasson` → `Nahason`
    **Apply:** `1Chr.2.20` la: `Beseleelem` → `Beselelem`
    **Apply:** `1Chr.2.24` la: `Ephrata` → `Ephratha`
    **Apply:** `1Chr.2.49` la: `Madmenae` → `Medemenae`
    **Apply:** `1Chr.2.53` la: `Esthaolei` → `Estaolei`
    **Apply:** `1Chr.2.54` la: `Netophatis` → `Nethophatis`
    **Apply:** `1Chr.3.2` la: `Talmais` → `Tholmais`
    **Apply:** `1Chr.4.13` la: `Cenazi` → `Cenezi`
    **Apply:** `1Chr.4.17` la: `Esthamoae` → `Estemoae`
    **Apply:** `1Chr.4.24` la: `Zera` → `Zara`
    **Apply:** `1Chr.4.28` la: `Hazarsual` → `Hasersual`
    **Apply:** `1Chr.4.29` la: `Ezemam` → `Asem`
    **Apply:** `1Chr.4.31` la: `Hazarsusimam` → `Hasersusimam`
    **Apply:** `1Chr.5.3` la: `Charmis` → `Carmis`
    **Apply:** `1Chr.5.11` la: `Salcam` → `Salcham`
    **Apply:** `1Chr.5.23` la: `Senir` → `Sanir`
    **Apply:** `1Chr.6.17` la: `Semeis` → `Simeis`
    **Apply:** `1Chr.6.27` la: `Joramus` → `Jerohamus`
    **Apply:** `1Chr.6.27` la: `Jorami` → `Jerohami`
    **Apply:** `1Chr.6.34` la: `Jorami` → `Jerohami`
    **Apply:** `1Chr.6.51` la: `Rahias` → `Zaraias`
    **Apply:** `1Chr.6.52` la: `Merajotus` → `Merajothus`
    **Apply:** `1Chr.6.57` la: `Esthemea` → `Estemoa`
    **Apply:** `1Chr.6.59` la: `Bethsames` → `Bethsemes`
    **Apply:** `1Chr.6.60` la: `Gabaa` → `Gaba`
    **Apply:** `1Chr.6.71` la: `Gaulanem` → `Gaulonem`
    **Apply:** `1Chr.6.72` la: `Dabratham` → `Dabereth`
    **Apply:** `1Chr.6.76` la: `Cadem` → `Cedesam`
    **Apply:** `1Chr.6.78` la: `Bezer` → `Beser`
    **Apply:** `1Chr.6.78` la: `Jazam` → `Jasam`
    **Apply:** `1Chr.7.1` la: `Semeron` → `Simeron`
    **Apply:** `1Chr.7.12` la: `Huphimus` → `Huppimus`
    **Apply:** `1Chr.7.13` la: `Jaziel` → `Jaseel`
    **Apply:** `1Chr.7.13` la: `Gunis` → `Cunis`
    **Apply:** `1Chr.7.13` la: `Jezer` → `Jeser`
    **Apply:** `1Chr.7.15` la: `Huphimo` → `Huppimo`
    **Apply:** `1Chr.7.15` la: `nomen fuit Salphadus` → `nomen fuit Salphaadus`
    **Apply:** `1Chr.7.15` la: `qui Salphadus` → `qui Salphaadus`
    **Apply:** `1Chr.7.20` la: `fuit Suthela` → `fuit Suthala`
    **Apply:** `1Chr.7.20` la: `Suthelae` → `Suthalae`
    **Apply:** `1Chr.7.27` la: `Elisamas` → `Elisama`
    **Apply:** `1Chr.7.27` la: `Nonem, Non` → `Nunem, Nun`
    **Apply:** `1Chr.7.29` la: `Bethsean` → `Bethsan`
    **Apply:** `1Chr.7.29` la: `Thanacum` → `Thanachum`
    **Apply:** `1Chr.7.30` la: `Isua,` → `Isva,`
    **Apply:** `1Chr.7.30` la: `Isuais` → `Isvais`
    **Apply:** `1Chr.7.30` la: `Baria` → `Beria`
    **Apply:** `1Chr.7.31` la: `Bariae` → `Beriae`
    **Apply:** `1Chr.8.1` la: `Balam` → `Belam`
    **Apply:** `1Chr.8.3` la: `Balae` → `Belae`
    **Apply:** `1Chr.8.6` la: `Gabaae` → `Gabae`
    **Apply:** `1Chr.8.33` la: `Melchisuam` → `Malchisuam`
    **Apply:** `1Chr.8.35` la: `Ahazum` → `Achazum`
    **Apply:** `1Chr.8.36` la: `Ahazus` → `Achazus`
    **Apply:** `1Chr.8.36` la: `Azmatum` → `Azmothum`
    **Apply:** `1Chr.8.37` la: `Banam` → `Banaam`
    **Apply:** `1Chr.8.38` la: `Bochris` → `Bochrus`
    **Apply:** `1Chr.9.16` la: `netophatios` → `nethophatios`
    **Apply:** `1Chr.9.41` la: `Phithonem` → `Pithonem`
    **Apply:** `1Chr.9.42` la: `Mosam` → `Mozam`
    **Apply:** `1Chr.9.43` la: `Mosa` → `Moza`
    **Apply:** `1Chr.10.2` la: `Melchisuam` → `Malchisuam`
    **Apply:** `1Chr.10.12` la: `Jabesam` → `Jabem`
    **Apply:** `1Chr.10.12` la: `Jabesae` → `Jabe`
    **Apply:** `1Chr.11.11` la: `Hachmonis` → `Hacmonis`
    **Apply:** `1Chr.11.15` la: `Odollam` → `Adullam`
    **Apply:** `1Chr.11.22` la: `Capselensis` → `Cabseelensis`
    **Apply:** `1Chr.11.27` la: `Phalonius` → `Phaloniensis`
    **Apply:** `1Chr.11.28` la: `Iccis` → `Accis`
    **Apply:** `1Chr.11.28` la: `Anathothanus` → `Anathothensis`
    **Apply:** `1Chr.11.29` la: `Ahohensis` → `Achojensis`
    **Apply:** `1Chr.11.30` la: `Maharais Netophatita` → `Maharais Nethophatensis`
    **Apply:** `1Chr.11.30` la: `filius, Netophatita` → `filius, Nethophatensis`
    **Apply:** `1Chr.11.33` la: `Azmothus` → `Azmavethus`
    **Apply:** `1Chr.11.33` la: `Saalbonensis` → `Salabonensis`
    **Apply:** `1Chr.11.40` la: `Jethraeus` → `Jethrius`

## b2. Draft fixes: the vocalic *i* of the *-yāh* names (decision of 2026-11-27, `names-settled-2026-11-27.md` §5)

**Decision:** accept (Nathan, 2026-11-27: "Yes, vocalic -iās")

Every *-aj-, -ej-, -uj-* before the *-yāh* ending in 1–12 of the draft, all cases (Benaiah, Asaiah, Seraiah,
Shemaiah, Pedaiah, Raphaiah, Adaiah, Jedaiah, Zerahiah, Maaseiah's *Baaseiæ*, Reaiah's *Raias, Raia*, Hodaviah's
Kethiv *Odujās* …). The forms rows take *-iās* in the nominative and leave the *i* unmarked. Not changed: 7:28 *Adaja*
(Ayyah, עַיָּה, a town: not a *-yāh* name), and names whose *j* is a consonant elsewhere (*Jojārībus*, *Jojāda*).

1. All 42.
    **Apply:** `1Chr.3.18` la: `Phadajas` → `Phadaias`
    **Apply:** `1Chr.3.19` la: `Phadajae` → `Phadaiae`
    **Apply:** `1Chr.3.21` la: `Esajas` → `Esaias`
    **Apply:** `1Chr.3.21` la: `Raphajas` → `Raphaias`
    **Apply:** `1Chr.3.22` la: `Semejae` → `Semeiae`
    **Apply:** `1Chr.3.22` la: `Semejas` → `Semeias`
    **Apply:** `1Chr.3.24` la: `Dalajas` → `Dalaias`
    **Apply:** `1Chr.3.24` la: `Odujas` → `Oduias`
    **Apply:** `1Chr.3.24` la: `Phelejas` → `Pheleias`
    **Apply:** `1Chr.4.2` la: `Rajas` → `Raias`
    **Apply:** `1Chr.4.13` la: `Sarajas` → `Saraias`
    **Apply:** `1Chr.4.14` la: `Sarajas` → `Saraias`
    **Apply:** `1Chr.4.35` la: `Sarajae` → `Saraiae`
    **Apply:** `1Chr.4.36` la: `Asajas` → `Asaias`
    **Apply:** `1Chr.4.36` la: `Banajas` → `Banaias`
    **Apply:** `1Chr.4.36` la: `Jesohajas` → `Jesohaias`
    **Apply:** `1Chr.4.37` la: `Jadajae` → `Jadaiae`
    **Apply:** `1Chr.4.37` la: `Samajae` → `Samaiae`
    **Apply:** `1Chr.4.42` la: `Raphaja` → `Raphaia`
    **Apply:** `1Chr.5.4` la: `Samajas` → `Samaias`
    **Apply:** `1Chr.5.5` la: `Raja` → `Raia`
    **Apply:** `1Chr.6.6` la: `Zarajam` → `Zaraiam`
    **Apply:** `1Chr.6.6` la: `Zarajas` → `Zaraias`
    **Apply:** `1Chr.6.14` la: `Sarajam` → `Saraiam`
    **Apply:** `1Chr.6.14` la: `Sarajas` → `Saraias`
    **Apply:** `1Chr.6.30` la: `Asajas` → `Asaias`
    **Apply:** `1Chr.6.40` la: `Baasejae` → `Baaseiae`
    **Apply:** `1Chr.6.41` la: `Adajae` → `Adaiae`
    **Apply:** `1Chr.7.2` la: `Raphaja` → `Raphaia`
    **Apply:** `1Chr.8.21` la: `Adajas` → `Adaias`
    **Apply:** `1Chr.8.21` la: `Barajas` → `Baraias`
    **Apply:** `1Chr.8.25` la: `Jephdajas` → `Jephdaias`
    **Apply:** `1Chr.9.5` la: `Asajas` → `Asaias`
    **Apply:** `1Chr.9.10` la: `Jadajas` → `Jadaias`
    **Apply:** `1Chr.9.12` la: `Adajas` → `Adaias`
    **Apply:** `1Chr.9.14` la: `Samajas` → `Samaias`
    **Apply:** `1Chr.9.16` la: `Samajae` → `Samaiae`
    **Apply:** `1Chr.9.43` la: `Raphajas` → `Raphaias`
    **Apply:** `1Chr.11.22` la: `Banajas` → `Banaias`
    **Apply:** `1Chr.11.24` la: `Banajae` → `Banaiae`
    **Apply:** `1Chr.11.31` la: `Banajas` → `Banaias`
    **Apply:** `1Chr.12.4` la: `Ismajas` → `Ismaias`

## c. Settled-book edits (against `text/<BOOK>.usfm`, macrons as there)

**Decision:** accept (Nathan, 2026-11-27: "go ahead and make the edits in previously settled book … Unify spellings for names that refer to the same person/place")

1. **Gen 36:5** *Jeussum* → *Jeum*: Jeush, Esau's son, is *Jeum* (36:14) and *Jeus* (36:18) elsewhere in the same
   chapter, and *Jeus* at 1 Chr 1:35 (M).
2. **Gen 36:11** *Gathāmum* → *Gatāmum*: tied with 36:16 *Gatāmus*; the tav of גַּעְתָּם has dagesh (H).
3. **Gen 36:30** *Ēzer* → *Ēser*: Ezer the Horite is *Ēser* at 36:21, 27 and 1 Chr 1:38, 42 (M).
4. **Exod 6:14** *Phalus* → *Phallus*, *Charmis* → *Carmis*: Reuben's sons are *Phallum, Carmīm* (Gen 46:9) and
   *Phallus, Phallu, Carmis* (Num 26:5–8), and 1 Chr 5:3 (M). (Achan's father in Josh 7 keeps *Charmis*.)
5. **Exod 6:24** *Coræ* → *Cōræ*: the macron only; Korah is *Cōr-* in every other settled place (Num 16 …) and Exod
   6:21 itself. (*Cōranæ* in the same verse waits on the *-ān-* question.)
6. **1 Sam 30:28** *Estamōānīs* → *Estemōānīs*: Eshtemoa is *Estemō-* in Josh 15:50, 21:14 and now 1 Chr 4:17, 6:57 (M).
7. **2 Sam 3:3** *Thomais* → *Tholmais*: Talmai of Geshur is *Tholmaim* at 2 Sam 13:37; tied, *Tholm-* keeps the
   Hebrew's *l* (תַּלְמַי) (H); 1 Chr 3:2 follows.
8. **2 Kgs 15:29** *Cadem* → *Cedesam*: Kedesh of Naphtali is *Cedes-* in Josh 19:37, 20:7, 21:32, Judg 4 (M);
   the accusative as Judg 4:9.
9. **2 Kgs 25:23** *Netōphātīta* → *Nethōphātīta*: Netophah is *Nethōph-* in 2 Sam 23:28–29 (M); the suffix kept.

    **Apply:** `Gen.36.5` la: `Jeussum` → `Jeum`
    **Apply:** `Gen.36.11` la: `Gathāmum` → `Gatāmum`
    **Apply:** `Gen.36.30` la: `Ēzer` → `Ēser`
    **Apply:** `Exod.6.14` la: `Phalus` → `Phallus`
    **Apply:** `Exod.6.14` la: `Charmis` → `Carmis`
    **Apply:** `Exod.6.24` la: `Coræ` → `Cōræ`
    **Apply:** `1Sam.30.28` la: `Estamōānīs` → `Estemōānīs`
    **Apply:** `2Sam.3.3` la: `Thomais` → `Tholmais`
    **Apply:** `2Kgs.15.29` la: `Cadem` → `Cedesam`
    **Apply:** `2Kgs.25.23` la: `Netōphātīta` → `Nethōphātīta`

## d. Doubts and questions (nothing applied)

1. **The same person under another Hebrew name.** Castellio follows each verse's Hebrew, as the KJV does. Left
   as they are; say if decision 88 should reach these too (each would take the settled form):
   - ch. 1 against Gen 10, 36: 1:17 *Masechus* (מֶשֶׁךְ) / *Massum* (מַשׁ, Gen 10:23); 1:22 *Ēbālem* / *Obālem*; 1:36
     and 1:40 *Sephis* / *Saphōnem, Saphō*; 1:39 *Hōmāmum* / *Hēmārem*; 1:40 *Aliān* / *Alvānem*; 1:41 *Hamrān* /
     *Hemdānem*; 1:42 *Jachān* / *Acānem*; 1:50 *Pāi* / *Pāo*; 1:51 *Alia* / *Alva*.
   - ch. 2–3: 2:6 *Zambris* / *Zabdis* (Josh 7:1); 2:7 *Āchar* / *Āchān*; 2:11 *Salma* / *Salmōn* (Ruth 4:20–21);
     2:13 *Semmaam* / *Samma(m)* (1 Sam 16:9, 17:13); 2:17 *Jethre* (יֶתֶר, as 1 Kgs 2:5 *Jethris*) / *Jethræ* (2 Sam
     17:25, יִתְרָא); 3:1 *Daniēl* / *Cheleābus*; 3:5 *Semaam* / *Sammūa*, *Ammīēlis* / *Elīāmī*; 3:6 *Elīsāmam* /
     *Elīsūa*; 3:10 the king *Ābīās* / *Ābīam-*; 3:15 *Sellumus* / *Jōāchazus*; 3:16–17 *Jechoniās* / *Jōāchin*.
   - ch. 4–7: 4:24 *Jārībus* / *Jāchīn*; 4:29–30 *Bleam, Thōlādam, Bathūēl* / *Bāla, Eltōlad, Bethūl*; 5:6, 5:26
     *Theglatphalnasar* (פִּלְנְאֶסֶר) / *Theglathphalasar* (2 Kgs 15–16); **6:1, 6:16–17, 6:20, 6:43, 6:62, 6:71
     *Gērsōm-* for Levi's son Gershon** (the Hebrew writes גֵּרְשֹׁם there) / the settled *Gērsōn-*; Samuel's
     forebears 6:26–27, 6:34–35 *Sōphais, Sūphī, Nahathus, Tōæ, Elīābus, Elīēlis* / 1 Sam 1:1 *Sūphī, Thōhī, Ēlīī*;
     6:58–75 the Levitical towns *Hīlēn, Āsān, Allemeta, Jochmaam, Aner, Balaam, Rāmōtha, Ānēmam, Māsāl, Hūcōcam,
     Hammōnem, Cariāthaimum* / Josh 21's other towns; 7:1 *Phūa* / *Phuva*; 7:12 *Suphimus* / *Muppīm*, *Sūphām*;
     7:13 *Sellumus* / *Sillēm-*.
   - ch. 11, the heroes against 2 Sam 23: 11:12 *Dōdōnis* / *Dōdis*; 11:27 *Sammōthus Harōrius* / *Samma Harōdius*,
     *Phalōnius* / *Phaltius*; 11:29 *Sobbochais* / *Mobonais*; 11:30 *Hēledus* / *Helebus*; 11:32 *Hūrais* /
     *Heddais*, *Abīēl* / *Abīalbōn*; 11:33 *Baharūmēnsis* / *Beroniēnsis*; 11:34 *Hassēmī Gezōnēnsis* / *Jasenis*;
     11:35 *Elīphal Hūris* / *Elīphelethus Ahasbais*; **11:37 *Hezrō* / *Hesrais*** (the Kethiv חצרו in both books;
     2 Sam reads the Qere חֶצְרַי); 11:38 *Mibahār* / *Bānis*.
2. **Genesis forms that look like slips** (all in 1738's Genesis as printed, `text/orig/GEN.usfm`), so 1 Chronicles
   was **not** brought to them: Gen 10:13 *Ananim* (עֲנָמִים; 1 Chr 1:11 *Anamim*), 10:14 *Cassubim* (כַּסְלֻחִים;
   1:12 *Casluhim*), 25:15 *Nassis* (נָפִישׁ; 1:31 *Naphis*), 36:42 *Mabār* (מִבְצָר; 1:53 *Mapsār*; you kept 1738's
   *Mapsar* against 1554's *Mabsar*, draft fixes §5.1), 10:29 *Ophīren* (an accusative in *-n*; 1:23 *Ophīrem*).
   Recommended: correct Genesis to the 1 Chronicles letters (*Anamim, Casluhim, Naphis, Ophīrem*) and, for Mibzar,
   *Mabsār* in both (Gen 36:42 and 1:53: the Hebrew's *ṣ*, 1554). Your call: the rule would otherwise copy the slips.
3. **Amalek.** Esau's grandson is *Amālēc-* in Gen 36:12, 16 and so now at 1:36; his people are *Amālēch-* in every
   other settled place (Exod 17, Num, 1 Sam, 2 Sam: some 40) and in 1 Chr 4:43. If the eponym should match his
   people, change Gen 36:12 *Amālēcum*, 36:16 *Amālēcus* to *Amālēch-* and drop the 1:36 fix.
4. **New Testament clashes** (left alone; the OT form wins in the OT): Matt 1:3–4, Luke 3:33 *Esrōm-* (Hezron:
   *Hesrōn*), *Amīnādāb-* (*Ammīnādāb-*), *Naassōn-* (*Nahasōn*); Matt 1:5–6 *Jessæus* (*Īsæus*); Matt 1:9–10
   *Ezeciās* (*Ezechiās*); Luke 3:35 *Sarūchī* (*Sarugus*), *Ragāvī* (*Reus*), *Phalecī* (*Phalegus*); 3:36
   *Arphaxātī* (*Arphaxadus*), *Caīnānis* (Gen 11 only); 3:37 *Jarēthī* (*Jaredus*), *Maleleēlis* (*Mahalaleēl*).
5. **Identity uncertain, left:**
   - 1:53 *Cenazus*, the duke of Gen 36:42 *Cenasus*: whether he is 36:15's *Cenazus* is not clear, so neither is
     changed (if one man, Gen 36:42 → *Cenazus*).
   - 2:6 *Chelcōl* (כַלְכֹּל) and 1 Kgs 4:31 *Calchōlem*: Zerah's son or Mahol's? Same Hebrew; not unified.
   - 2:43 *Thapua* (a son of Hebron) and the town *Taphūa* (Josh 15:34): clan or town is not sure.
   - 4:19 *Asthamōa Maachātīta*, a man, beside the town *Estemō-* (4:17, 6:57 now): left.
   - 6:42 *Semeis* and 6:29's Merarite *Semeis* (other men than 6:17's), left *Semeis*.
   - 6:72 *Cadem* (Kedesh in Issachar; Josh 21:28 has Kishion): whether Josh 12:22 *Cedis* is it is unclear.
   - 8:6 *Ēhūdī* and 7:10 *Aōdus* (both אֵהוּד): Ehud the judge (Judg 3 *Aōdus*)? Not sure; left.
   - 12:3 *Azmothī* (Azmaveth, father of archers): the hero of 11:33 (*Azmavethus* now)? Not sure; left.
   - 2:53 *Jethrīna* (the Ithrite clan of Kiriath-jearim) and 11:40 *Jethrius*: likely one clan, but another word
     (an *-īnus* family name); left.
   - 11:12 *Achōīta* (Eleazar, Dodo's son, הָאֲחוֹחִי) against 2 Sam 23:9 *Achōis nepōs* (בֶּן־אֲחֹחִי, read as a
     person): Castellio construes the two verses differently, so not unified; 11:29 *Achojēnsis* now has the settled
     clan form. U2: 27:4 *Ahōhīta*.
   - 7:30 *Jemna* (יִמְנָה) against Gen 46:17 *Immam*, Num 26:44 *Imma* (the same man): the settled form lacks the
     Hebrew's *n* in both places, so not copied. Recommended: settled *Imna*, *Imnam*, then 1:30 *Imna*; or leave.
   - 7:12, 7:15 *Huppimus, Huppimō*: unified with Gen 46:21 *Huppīm* (the same Hebrew); Num 26:39 *Hūphāmō* is
     another Hebrew form (חוּפָם). Say if Chronicles' declension in *-us* should go too (Genesis's indeclinable form).
   - 1:12 *Cappadocēs* (כַּפְתֹּרִים) against Gen 10:14 *Caphthorim*: a translation (the Cappadocians), not a
     spelling; left.
   - 1:42 *Dīsōnis* where the Hebrew has Dishan (דִישָׁן; Gen 36:28 *Dīsān*, the same man): Castellio's word names
     the other brother. Left (a reading, not a spelling); 1554 not checked here.
   - Geba: the settled books have *Gaba, Gabam* (Josh 18:24, 21:17) but also *Gabā-* where Geba and Gibeah are mixed
     (1 Kgs 15:22, 1 Sam 13:3, 13:16); only 1 Chr 6:60, 8:6 were brought to *Gaba*.
   - *Cīm* (8:33, 9:39), Castellio's accusative of *Cīs* (the settled *Cīs* is indeclinable): a case form, not a
     spelling; left.
6. **The draft fixes of §4–5 superseded.** §4.1's *Sabathacham* and §4.6's *Dabratham* (1554's, applied) now give
   way to the settled *Sabathacam* and *Dābereth*. §5.5's *Azmotum* (declined) is replaced by *Azmothum* (9:42's).
   §5.9 *Jeiel* (accepted, not yet in the draft) is not touched here.

## For U2 (13–29) and the merge

- The same names later in the book: *Phallōniēnsis* 27:10 → *Phalōniēnsis* (Helez, as 11:27 now); *Netōphāthīta*
  27:13, 27:15 → *Nethōph-*; *Ahōhīta* 27:4 (see 5 above); *Semeis* 23:7, 23:9–10 (Gershon's son? → *Simeis* if so);
  *Gērsōm-* 23:15–16, 26:24 (question 1); *Hacmōnis* 27:32 and *Accis* 27:9 already agree.
- **Merged rows to drop** once §b1 is applied (their words are gone; the new rows replace them): in
  `data/decisions/1Chr.forms.tsv` the rows for *Thogormās* 1:6, *Ludus* 1:17, *Zamrām, Isbōcus, Dadān* 1:32,
  *Gaatāmus, Cenas* 1:36, *Sebeōn* 1:38, *Hōrim* 1:39, *Mānahathus, Sebeōnis* 1:40, *Charān* 1:41, *Balaān, Zaanān,
  Hūzus* 1:42, *Bala* 1:43, *Balā* 1:44, *Rohōbōthis* 1:48, *Metabeēl, Mezahabī* 1:50, *Oolībāma, Pīnōn* 1:52,
  *Esrōn* 2:9, *Nahassōnem* 2:10, *Nahassōn* 2:11, *Beseleēlem* 2:20, *Esthāōleī* 2:53, *Netōphātis* 2:54, *Cenazī*
  4:13, *Esthamōæ* 4:17, *Zera* 4:24, *Hazarsūāl* 4:28, *Hazarsūsīmam* 4:31, *Senīr* 5:23, *Rahiās* 6:51,
  *Merājōtus* 6:52, *Bēthsames* 6:59, *Gaulānem* 6:71, *Dābratham* 6:72, *Jazīēl, Gūnis, Jēzer* 7:13, *Salphādus,
  Huphimō* 7:15, *Sūthela, Sūthelæ* 7:20, *Elīsāmas* 7:27, *Bēthsean* 7:29, *Barīa* 7:30, *Barīæ* 7:31, *Gabaæ* 8:6,
  *Melchīsūam* 8:33, 10:2, *Bōchris* 8:38, *Netōphātiōs* 9:16, *Phīthōnem* 9:41, *Mōsam* 9:42, *Jābēsam, Jābēsæ*
  10:12, *Hachmōnis* 11:11, *Odollām* 11:15, *Capsēlēnsis* 11:22, *Phalōnius* 11:27, *Anāthōthānus* 11:28,
  *Ahōhēnsis* 11:29, *Saalbōnēnsis* 11:33 (66, found by script), and every merged *-aj-/-ej-/-uj-* row of §b2.
- The names readers' *-jās* rows (N1's *Phadajās*, N2's *Zarajās* …) are replaced by §b2's *-iās* rows.

## Check

`python -m pipeline review check data/review/1chr1-29-phase2/unify1.md --all --to text/draft/1CH.usfm` (§b) and
`… --all` on §c alone: CHECK_RESULT
