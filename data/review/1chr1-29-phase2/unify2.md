# 1 Chronicles 13–29, and 1–29 again: one spelling per person and place (unifier U2, 2026-11-27)

Decision 88 (Nathan, 2026-11-27: "Unify spellings for names that refer to the same person/place"), as U1 applied it
to 1–12 (`unify1.md`), now for 13–29, with the three questions U1 left open decided by Claude under it (STATUS.md):
(1) **the same person under another Hebrew form of his name is unified too** (one person, one spelling), except where
the Hebrew changes the name on purpose (2:7 *Āchar*), which is kept and listed (§d 1); this reaches back over 1–12,
so U1's §d 1 list is decided here; (2) Genesis's slips are corrected to 1 Chronicles' letters, *Mabsār* in both
(§c 1–5); (3) Amalek is left. The *-yāh* names take a vocalic *i* (`names-settled-2026-11-27.md` §5): §b2. The
printed text (`text/orig/`) is not touched; New Testament forms are not touched (§d 6).

**Method.** As U1: every capitalized name of 13–29 in `text/draft/1CH.preview.usfm` paired with the KJV name of its
verse by likeness of letters, every settled verse (`data/gold/`, Genesis–2 Kings) the same way, and the two sides
compared under one English name; then the parallels read side by side: 13 with 2 Sam 6; 14 with 2 Sam 5 and 1 Chr 3;
15–16 and 23–26 with Exod 6, Num 3, 26 and with each other (the Levites, priests, musicians and gatekeepers recur);
17–21 with 2 Sam 7–8, 10, 12, 21, 24; 27 with 11 and 2 Sam 23. The same for U1's §d 1 list (1 Chr 1 with Gen 10,
36; 2–7 with Ruth 4, 1–2 Samuel, 1–2 Kings, Gen 46, Num 26, Josh 17, 19, 21; 11 with 2 Sam 21, 23). Every Hebrew
word quoted was taken by script from `sources/parallel/wlc/` (ch. 6 at the Hebrew's numbering); unpointed where the
WLC prints a Kethiv.

**Rules** (U1's, with question 1 decided): the settled form wins (S); where the settled books differ for the person,
the form they use most (M), if tied the one nearer the Hebrew (H), the other settled places changing (§c); within 1
Chronicles alone, the book's more frequent form (B), if tied the one nearer the Hebrew, and **where the Hebrew cannot
decide (two Hebrew forms, one place each), the first in the book** (a new tie-break, §d 3). **Another form** of a
name: the same name with another vowel letter, one consonant changed (*r*/*d*, *n*/*m*, *p*/*b*, *k*/*r*, *n*/*p* …),
a prefix or theophoric element shortened or added (*Tolad* / *Eltolad*, *Kishi* / *Kushaiah*), or its two elements
reversed (*Ammiel* / *Eliam*, *Jeconiah* / *Jehoiachin*). **Not another form, left**: another name for the same man
(*Daniel* / *Chileab*, *Hadoram* / *Joram*, *Elishama* / *Elishua*), or two consonants changed (*Zimri* / *Zabdi*):
§d 2. Identity uncertain: left, §d 4.

**Output**: `unify2-forms.tsv`, **126 rows** (97 for the respelled words of §b1, 29 for §b2). §b1 has 92
Apply lines, §b2 29, §c 11. Every Apply line's old words were checked by script to occur exactly once in their
verse, applied in order, and every forms row to spell a word of its verse after the fixes; then `review check` (below).

## a. The pairs unified

The verse's form in 1 Chronicles (the preview), the settled or other forms, the winner. *Why*: S, M, H, B as above.
The first block is U1's §d 1 list (1–11), decided under question 1; the second is 13–29.

| Person / place | Hebrew | 1 Chronicles | Settled / other | Winner | Why |
|---|---|---|---|---|---|
| Obal (Ebal), Joktan's son | עֵיבָל / Gen עוֹבָל | 1:22 *Ēbālem* | *Obālem* (Gen 10:28) | *Obālem* | S; another form (yod / vav) |
| Zepho (Zephi), Eliphaz's son | צְפִי / Gen צְפוֹ | 1:36 *Sephis* | *Saphōnem* (Gen 36:11), *Saphō* (36:15) | *Saphō* | S (the nominative of 36:15) |
| Shepho (Shephi), Shobal's son | שְׁפִי / Gen שְׁפוֹ | 1:40 *Sephis* | *Saphōnem* (Gen 36:23) | *Saphō* | S (Castellio spells Shepho as Zepho in Genesis) |
| Alvan (Alian) | עַלְיָן / Gen עַלְוָן | 1:40 *Aliān* | *Alvānem* (Gen 36:23) | *Alvān* | S (its nominative) |
| Hemdan (Amram), Dishon's son | חַמְרָן / Gen חֶמְדָּן | 1:41 *Hamrān* | *Hemdānem* (Gen 36:26) | *Hemdān* | S (resh / dalet) |
| Akan (Jakan), Ezer's son | יַעֲקָן / Gen עֲקָן | 1:42 *Jachān* | *Acānem* (Gen 36:27) | *Acān* | S |
| Pau (Pai), Hadad's city | פָּעִי / Gen פָּעוּ | 1:50 *Pāi* | *Pāo* (Gen 36:39) | *Pāo* | S |
| Alvah (Aliah), the duke | עליה (Kethiv) / Gen עַלְוָה | 1:51 *Alia* | *Alva* (Gen 36:40) | *Alva* | S |
| Mibzar, the duke | מִבְצָר (both) | 1:53 *Mapsār* | *Mabār* (Gen 36:42, a slip) | *Mabsār* | the decision on U1's question 2: *Mabsār* in both (the Hebrew's *ṣ*, 1554), §c |
| Salmon (Salma), Boaz's father | שַׂלְמָא / Ruth שַׂלְמוֹן | 2:11 *Salmam, Salma* | *Salmōnem, Salmōn* (Ruth 4:20–21) | *Salmōn-* | S (as Matt 1:4–5 too) |
| Shimea, Jesse's third son (Shammah, Shimeah) | שִׁמְעָא (1 Chr 2:13, 20:7), שִׁמְעָה (2 Sam 13:3), שמעי (2 Sam 21:21 Kethiv), שַׁמָּה (1 Sam 16:9, 17:13) | 2:13 *Semmaam*, 20:7 *Samaæ* | *Sammam* (1 Sam 16:9), *Samma* (17:13), *Semaæ* (2 Sam 13:3, 32), *Samaæ* (2 Sam 21:21) | *Sema-* | H: settled tied 2–2 (*Samm-*, *Sema-*); *Sema-* is the form of five of the seven Hebrew places (šim‘ā), with Castellio's *e* as in *Semeis*; 1 Sam 16:9, 17:13 and 2 Sam 21:21 follow, §c |
| Shammua (Shimea), David's son | שִׁמְעָא / 2 Sam שַׁמּוּעַ | 3:5 *Semaam* | *Sammūa* (2 Sam 5:14; 1 Chr 14:4) | *Sammūam* | S (the accusative of the list) |
| Eliam (Ammiel), Bathsheba's father | עַמִּיאֵל / 2 Sam אֱלִיעָם | 3:5 *Ammīēlis* | *Elīāmī* (2 Sam 11:3), *Elīāmus* (23:34) | *Elīāmī* | S (the same two elements reversed: §d 3) |
| Abijam (Abijah), king of Judah | אֲבִיָּה / 1 Kgs אֲבִיָּם | 3:10 *Ābīam* (acc.), *Ābīās* | *Ābīamus, Ābīamī* (1 Kgs 14:31, 15:1–8) | *Ābīamum, Ābīamus* | S (Matt 1:7 *Ābīam, Ābīās*: §d 6) |
| Jehoiachin (Jeconiah), king of Judah | יְכָנְיָה / 2 Kgs יְהוֹיָכִין | 3:16 *Jechoniās*, 3:17 *Jechoniæ* | *Jōāchin, Jōāchinis* (2 Kgs 24:6–15, 25:27) | *Jōāchin-* | S (the same two elements reversed: §d 3; Matt 1:11–12 *Jechoni-*: §d 6) |
| Jemuel (Nemuel), Simeon's son | נְמוּאֵל (1 Chr, Num) / יְמוּאֵל (Gen, Exod) | 4:24 *Namūēl* | *Jamūēlem* (Gen 46:10), *Jamūēl* (Exod 6:15), *Namūēle, Namūēlīna* (Num 26:12) | *Jamūēl-* | M (2 to 1); Num 26:12 follows, §c (Num 26:9's Reubenite Nemuel is another man) |
| Balah (Bilhah), the town | בִלְהָה / Josh בָלָה | 4:29 *Bleam* | *Bāla* (Josh 19:3) | *Bālam* | S (the accusative of the list) |
| Eltolad (Tolad), the town | תוֹלָד / Josh אֶלְתּוֹלַד | 4:29 *Thōlādam* | *Eltōlad* (Josh 15:30, 19:4) | *Eltōlad* | S (indeclinable as in Joshua) |
| Bethul (Bethuel), the town | בְתוּאֵל / Josh בְתוּל | 4:30 *Bathūēl* | *Bethūl* (Josh 19:4) | *Bethūl* | S (Nahor's son *Bathūēl*, Gen 22:22, is a man) |
| Tiglath-pileser | תִּלְּגַת פִּלְנְאֶסֶר / 2 Kgs תִּגְלַת פִּלְאֶסֶר | 5:6 *Theglatphalnasare*, 5:26 *-nasarem* | *Theglathphalasar, -em, -ī* (2 Kgs 15:29, 16:7, 16:10) | *Theglathphalasar-* | S |
| Gershon, Levi's son (and his clan) | גֵּרְשׁוֹן (6:1, 23:6), גֵּרְשֹׁם (6:16 …), גֵּרְשׁוֹם (15:7) | 6:1 *Gērsōn*, 23:6 *Gērsōne*; 6:16–17, 20, 43 *Gērsōm-*, 6:62 *Gērsōmiōrum*, 6:71 and 15:7 *Gērsōmiīs* | *Gērsōn-* (Gen 46:11, Exod 6:16–17, Num 3, 26, Josh 21: every place) | *Gērsōn-* | S (Moses' son Gershom, 23:15–16, 26:24, keeps *Gērsōm-* with Exod 2:22, 18:3) |
| Zuph (Zophai), Samuel's forebear | צוֹפַי (6:26), צוּף (6:35, 1 Sam 1:1) | 6:26 *Sōphais* ×2, 6:35 *Sūphī* | *Sūphī* (1 Sam 1:1) | *Sūphus, Sūphī* | S |
| Tohu (Toah), Samuel's forebear | תּוֹחַ / 1 Sam תֹּחוּ | 6:34 *Tōæ* | *Thōhī* (1 Sam 1:1) | *Thōhī* | S |
| Holon (Hilen), the Levitical city | חִילֵז / Josh חֹלֹן | 6:58 *Hīlēn* | *Hōlōnem* (Josh 21:15), *Hōlōn* (15:51) | *Hōlōnem* | S |
| Almon (Alemeth), the Levitical city | עָלֶמֶת / Josh עַלְמוֹן | 6:60 *Allemeta* | *Almōnem* (Josh 21:18) | *Almōnem* | S (8:36's man *Ālemethum* is a person, left) |
| Ibleam (Bileam), the city of Manasseh | בִּלְעָם / Josh יִבְלְעָם | 6:70 *Balaam* | *Jeblaāmam* (Josh 17:11), *Jeblaām* (2 Kgs 9:27) | *Jeblaāmam* | S (*Balaam* is the prophet's name) |
| Mishal (Mashal), the Levitical city | מָשָׁל / Josh מִשְׁאָל | 6:74 *Māsāl* | *Messāl* (Josh 19:26, 21:30) | *Messāl* | S |
| Puah (Phuvah), Issachar's son | פוּאָה / Gen פֻוָּה | 7:1 *Phūa* | *Phuvam* (Gen 46:13), *Phuva* (Num 26:23) | *Phuva* | S (Tola's father, Judg 10:1 *Phūæ*, is another man) |
| Shillem (Shallum), Naphtali's son | שַׁלּוּם / Gen שִׁלֵּם | 7:13 *Sellumus* | *Sillēmum* (Gen 46:24), *Sillēmō* (Num 26:49) | *Sillēmus* | S |
| Dodo, Eleazar's father | דּוֹדוֹ / 2 Sam דדי (Kethiv) | 11:12 *Dōdōnis* | *Dōdis* (2 Sam 23:9) | *Dōdis* | S (11:26's Dodo of Bethlehem, *Dōdōnis* as 2 Sam 23:24, is another man) |
| the Ahohite (the clan) | הָאֲחוֹחִי (11:12, 11:29, 27:4), 2 Sam 23:28 הָאֲחֹחִי | 11:12 *Achōīta*, 27:4 *Ahōhīta* (11:29 *Achojēnsis* by U1) | *Achojēnsis* (2 Sam 23:28) | *Achojēnsis* | S (U1 left 11:12 since 2 Sam 23:9 reads a person there, *Achōis*; 1 Chr's word is the clan's, as 11:29) |
| Shammah (Shammoth) the Harodite, the hero | שַׁמּוֹת הַהֲרוֹרִי / 2 Sam שַׁמָּה הַחֲרֹדִי | 11:27 *Sammōthus Harōrius* | *Samma Harōdius* (2 Sam 23:25) | *Samma Harōdius* | S (27:8 *Samahothus Jazeraēnsis*: §d 4) |
| Sibbecai the Hushathite | סִבְּכַי הַחֻשָׁתִי (every place) | 11:29 *Sobbochais*, 20:4 *Sobocheus*, 27:11 *Sobachais*; 27:11 *Husāthīta* | *Sobochæus Husāthēnsis* (2 Sam 21:18; 23:27, 11:29, 20:4 *Husāthēnsis*) | *Sobochæus Husāthēnsis* | S (2 Sam 23:27 *Mobonais* is another word: §d 2) |
| Heleb (Heled, Heldai) the Netophathite | חֵלֶד (11:30), חֶלְדַּי (27:15) / 2 Sam חֵלֶב | 11:30 *Hēledus*, 27:15 *Heldais Netōphāthīta* | *Helebus Nethōphātēnsis* (2 Sam 23:29) | *Helebus Nethōphātēnsis* | S; the hero of 27:15 is the twelfth captain, a Netophathite as 11:30 |
| Maharai the Netophathite | מַהְרַי הַנְּטֹפָתִי | 27:13 *Netōphāthīta* (11:30 *Nethōphātēnsis* by U1) | *Nethōphātēnsis* (2 Sam 23:28) | *Nethōphātēnsis* | S (U1's note: the heroes take their settled epithet whole) |
| Hiddai (Hurai) of the brooks of Gaash | חוּרַי / 2 Sam הִדַּי | 11:32 *Hūrais* | *Heddais* (2 Sam 23:30) | *Heddais* | S (resh / dalet) |
| Sharar (Sacar), Ahiam's father | שָׂכָר / 2 Sam שָׁרָר | 11:35 *Sāchāris* | *Sarari* (2 Sam 23:33) | *Sarari* | S (26:4's Sacar *Sāchār* is another man) |
| Harar (the Hararite) | הַהֲרָרִי (11:34, 11:35; 2 Sam 23:11, 23:33a), הָארָרִי (2 Sam 23:33b) | 11:34, 11:35 *Harārēnsis* | *Harārīta* (2 Sam 23:11, 23:33a), *Arārēnsis* (23:33b) | *Harār-* | M (2 to 1); 2 Sam 23:33b follows, §c |
| Hezrai (Hezro) the Carmelite | חֶצְרוֹ (Kethiv in both books; 2 Sam Qere חֶצְרַי) | 11:37 *Hezrō* | *Hesrais* (2 Sam 23:35) | *Hesrais* | S |
| Paarai (Naarai) | נַעֲרַי / 2 Sam פַּעֲרַי | 11:37 *Naarais* | *Pharais* (2 Sam 23:35) | *Pharais* | S (nun / pe) |
| Baalah (Kirjath-jearim) | בַּעֲלָתָה (with the locative *he*) / Josh בַּעֲלָה | 13:6 *Baalātham* | *Baalam* (Josh 15:9, the same words: "Baalah, which is Kirjath-jearim") | *Baalam* | S (Castellio's *-tham* is the Hebrew's locative, as U1's *Tharsis*) |
| Ahio, Abinadab's son | אַחְיוֹ (both) | 13:7 *Hajōne* | *Ahiōne* (2 Sam 6:3–4) | *Ahiōne* | S (the same verse) |
| Nepheg, David's son | נֶפֶג (both) | 14:6 *Naphegus*; 3:7 *Nephegum* | *Nephegus* (2 Sam 5:15) | *Nephegus* | S |
| Elizaphan (Elzaphan), Uzziel's son | אֱלִיצָפָן (15:8, Num 3:30) / אֶלְצָפָן (Exod 6:22) | 15:8 *Elīsāphāniīs* | *Elsāphān* (Exod 6:22), *Elsāphānem* (Lev 10:4), *Elsāphāne* (Num 3:30) | *Elsāphāniīs* | S (Num 34:25's Zebulunite *Elīsāphān* is another man) |
| Kishi (Kushaiah), Ethan's father | קִישִׁי (6:44) / קוּשָׁיָהוּ (15:17) | 6:44 *Cīsis*, 15:17 *Cūsajæ* | — | *Cīsis* | B: tied 1–1; the first in the book (§d 3) |
| Toi (Tou), king of Hamath | תֹּעוּ / 2 Sam תֹּעִי | 18:9 *Thōus*, 18:10 *Thōō* | *Thōis, Thōī* (2 Sam 8:9–10) | *Thōis, Thōī* | S (the parallel verses) |
| Shobach (Shophach), Hadarezer's general | שׁוֹפַךְ / 2 Sam שׁוֹבַךְ | 19:16 *Sōphacus*, 19:18 *Sōphacumque* | *Sōbachus, Sōbachō* (2 Sam 10:16, 18) | *Sōbach-* | S (pe / bet) |
| Saph (Sippai), the giant | סִפַּי / 2 Sam סַף | 20:4 *Saphaim* | *Saphum* (2 Sam 21:18) | *Saphum* | S |
| Jair (Jaare), Elhanan's father | יעור (Kethiv) / 2 Sam יַעְרֵי | 20:5 *Jāīris* | *Jaarei* (2 Sam 21:19) | *Jaarei* | S (not Jair of Gilead, יָאִיר, whose *Jāīr-* this spelling was) |
| Goliath | גָּלְיָת (every place) | 20:5 *Goliæ* | *Goliathus, Goliathī, Goliathum* (1 Sam 17:4, 21:9, 2 Sam 21:19) | *Goliathī* | S |
| Araunah (Ornan) the Jebusite | אָרְנָן (1 Chr 21) / אֲרַוְנָה, ארניה, האורנה (2 Sam 24) | 21:15, 18, 28 *Ornanis*, 21:20, 23 *Ornan*, 21:22, 24, 25 *Ornanī* | *Arauna, Araunæ* (2 Sam 24:16–23) | *Arauna, Araunæ* | S |
| Shimei, Gershon's son | שִׁמְעִי | 23:7, 23:10 *Semeis* (6:17 *Simeis* by U1) | *Simeīm* (Exod 6:17), *Simeis* (Num 3:18) | *Simeis* | S (U1's note; 23:9's Shimei, whose sons are Laadan's, is left: §d 4) |
| Shebuel (Shubael), Gershom's son | שְׁבוּאֵל (23:16), שְׁבֻאֵל (26:24), שׁוּבָאֵל (24:20 ×2) | 23:16 *Sabūēl*, 24:20 *Sūbāēl, Sūbāēlis*, 26:24 *Sebūēl* | — | *Sūbāēl* | B: 2 of 4 in the book, the others 1 each |
| Shebuel (Shubael), Heman's son | שְׁבוּאֵל (25:4) / שׁוּבָאֵל (25:20) | 25:4 *Sabūēl*, 25:20 *Sūbāēlī* | — | *Sūbāēl* | B: tied; the form the book gives the name for Gershom's son (§d 3) |
| Shelomoth (Shelomith), Izhar's son | שְׁלֹמִית (23:18) / שְׁלֹמוֹת (24:22 ×2) | 23:18 *Solōmīthus*, 24:22 *Solōmōthus, Solōmōthī* | — | *Solōmōthus* | B: 2 to 1 (23:9 and 26:25–28 are other men) |
| Isshiah (Jesiah), Uzziel's son | יִשִּׁיָּה (both) | 23:20 *Jesia*, 24:25 *Jesiās, Jesiæ* | — | *Jesiās* | B, and the *-ās* nominative of decision 88 |
| Abihu, Aaron's son | אֲבִיהוּא | 24:1 *Abīus*, 24:2 *Abīu* | *Abīus, Abīum, Abīō* (Exod 6:23, 24:1, Num 3:2–4 …) | *Abīō* | S (the ablative, as Exod 24:1 *Nādābō, Abīō*) |
| Jeremoth (Jerimoth), Mushi's son | ירמות (23:23) / ירימות (24:30) | 23:23 *Jerēmōthum*, 24:30 *Jerimōthus* | — | *Jerēmōthus* | B: tied; the first in the book (§d 3) |
| Zeri (Izri), Jeduthun's son | צְרִי (25:3) / יִצְרִי (25:11) | 25:3 *Seris*, 25:11 *Isaārī* | — | *Seris, Serī* | B: tied; the first in the book (§d 3); *Isaār-* is Izhar's name |
| Meshelemiah (Shelemiah), the gatekeeper | מְשֶׁלֶמְיָהוּ (26:1) / שֶׁלֶמְיָהוּ (26:14) | 9:21, 26:1, 2, 9 *Meselemi-*, 26:14 *Selemiæ* | — | *Meselemiæ* | B: 4 to 1 |
| Rehabiah, Eliezer's son | רְחַבְיָה (23:17), רְחַבְיָהוּ (26:25) | 23:17 *Rohobiās, Rohobiæ*, 24:21 *Rohobiæ*, 26:25 *Rahabiās* | — | *Rohobiās* | B: 3 to 1 |
| Jeriah (Jerijah), the Hebronite chief | יְרִיָּהוּ (23:19) / יְרִיָּה (26:31) | 23:19, 24:23 *Jeriās*, 26:31 *Jediās*, 26:32 *Jediæ* | — | *Jeri-* | B: 2 to 2 by count, but *Jeri-* keeps the Hebrew's *r* (r9: *Jedias*, *d* for *r*) |
| Jashobeam, the first captain | יָשָׁבְעָם (both) | 11:11 *Jasobaamus*, 27:2 *Jasobeamus* | *Jasobaamus* (2 Sam 23:8) | *Jasobaamus* | S (the chief of the heroes is the chief of the captains, 27:3) |
| the Pelonite (Helez) | הַפְּלוֹנִי | 27:10 *Phallōniēnsis* | — (11:27, 11:36 *Phalōniēnsis* by U1) | *Phalōniēnsis* | B (U1's note) |
| Benaiah the Pirathonite | בְּנָיָה הַפִּרְעָתוֹנִי | 27:14 *Banaas Pharathōnius*; 11:31 *Banaiās, Pharathōnēnsis* | *Banaiās Pharathōnēnsis* (2 Sam 23:30) | *Banaiās Pharathōnēnsis* | S (the hero's epithet whole; Judg 12:13, 15's Abdon keeps his *Pharathōnīta*) |
| Hushai the Archite | הָאַרְכִּי | 27:33 *Arachius* | *Archīta* (2 Sam 15:32, 16:16), *Archītam, Archītæ* (17:5, 14) | *Archīta* | S |

## b1. Draft fixes: the unified spellings (1 Chronicles)

**Decision:** accept (Claude, under decision 88: Nathan, 2026-11-27, "Unify spellings for names that refer to the same person/place")

Against `text/draft/1CH.usfm` (unmarked; the forms rows in `unify2-forms.tsv` give the edition's form of each new
word). Each line is a pair of §a.

1. All 92, in verse order.
    **Apply:** `1Chr.1.22` la: `Ebalem` → `Obalem`
    **Apply:** `1Chr.1.36` la: `Sephis` → `Sapho`
    **Apply:** `1Chr.1.40` la: `Alian` → `Alvan`
    **Apply:** `1Chr.1.40` la: `Sephis` → `Sapho`
    **Apply:** `1Chr.1.41` la: `Hamran` → `Hemdan`
    **Apply:** `1Chr.1.42` la: `Jachan` → `Acan`
    **Apply:** `1Chr.1.50` la: `Pai,` → `Pao,`
    **Apply:** `1Chr.1.51` la: `Alia` → `Alva`
    **Apply:** `1Chr.1.53` la: `Mapsar` → `Mabsar`
    **Apply:** `1Chr.2.11` la: `Salmam` → `Salmonem`
    **Apply:** `1Chr.2.11` la: `Salma Boozum` → `Salmon Boozum`
    **Apply:** `1Chr.2.13` la: `Semmaam` → `Semaam`
    **Apply:** `1Chr.3.5` la: `Semaam` → `Sammuam`
    **Apply:** `1Chr.3.5` la: `Ammielis` → `Eliami`
    **Apply:** `1Chr.3.10` la: `Roboamus Abiam.` → `Roboamus Abiamum.`
    **Apply:** `1Chr.3.10` la: `Abias Asam` → `Abiamus Asam`
    **Apply:** `1Chr.3.16` la: `Jechonias` → `Joachin`
    **Apply:** `1Chr.3.17` la: `Jechoniae` → `Joachinis`
    **Apply:** `1Chr.4.24` la: `Namuel` → `Jamuel`
    **Apply:** `1Chr.4.29` la: `Bleam` → `Balam`
    **Apply:** `1Chr.4.29` la: `Tholadam` → `Eltolad`
    **Apply:** `1Chr.4.30` la: `Bathuel` → `Bethul`
    **Apply:** `1Chr.5.6` la: `Theglatphalnasare` → `Theglathphalasare`
    **Apply:** `1Chr.5.26` la: `Theglatphalnasarem` → `Theglathphalasarem`
    **Apply:** `1Chr.6.16` la: `Gersomus` → `Gerson`
    **Apply:** `1Chr.6.17` la: `Gersomi` → `Gersonis`
    **Apply:** `1Chr.6.20` la: `Gersomi` → `Gersonis`
    **Apply:** `1Chr.6.26` la: `Elcanae Sophais. Sophais Nahathus.` → `Elcanae Suphus. Suphi Nahathus.`
    **Apply:** `1Chr.6.34` la: `Toae` → `Thohi`
    **Apply:** `1Chr.6.43` la: `Gersomi` → `Gersonis`
    **Apply:** `1Chr.6.58` la: `Hilen` → `Holonem`
    **Apply:** `1Chr.6.60` la: `Allemeta` → `Almonem`
    **Apply:** `1Chr.6.62` la: `Gersomiorum` → `Gersoniorum`
    **Apply:** `1Chr.6.70` la: `Balaam` → `Jeblaamam`
    **Apply:** `1Chr.6.71` la: `Gersomiis` → `Gersoniis`
    **Apply:** `1Chr.6.74` la: `Masal` → `Messal`
    **Apply:** `1Chr.7.1` la: `Phua` → `Phuva`
    **Apply:** `1Chr.7.13` la: `Sellumus` → `Sillemus`
    **Apply:** `1Chr.11.12` la: `Dodonis` → `Dodis`
    **Apply:** `1Chr.11.12` la: `Achoita` → `Achojensis`
    **Apply:** `1Chr.11.27` la: `Sammothus Harorius` → `Samma Harodius`
    **Apply:** `1Chr.11.29` la: `Sobbochais` → `Sobochaeus`
    **Apply:** `1Chr.11.30` la: `Heledus` → `Helebus`
    **Apply:** `1Chr.11.32` la: `Hurais` → `Heddais`
    **Apply:** `1Chr.11.35` la: `Sacharis` → `Sarari`
    **Apply:** `1Chr.11.37` la: `Hezro` → `Hesrais`
    **Apply:** `1Chr.11.37` la: `Naarais` → `Pharais`
    **Apply:** `1Chr.13.6` la: `Baalatham` → `Baalam`
    **Apply:** `1Chr.13.7` la: `Hajone` → `Ahione`
    **Apply:** `1Chr.14.6` la: `Naphegus` → `Nephegus`
    **Apply:** `1Chr.15.7` la: `Gersomiis` → `Gersoniis`
    **Apply:** `1Chr.15.8` la: `Elisaphaniis` → `Elsaphaniis`
    **Apply:** `1Chr.15.17` la: `Cusajae` → `Cisis`
    **Apply:** `1Chr.18.9` la: `Thous` → `Thois`
    **Apply:** `1Chr.18.10` la: `Thoo` → `Thoi`
    **Apply:** `1Chr.19.16` la: `Sophacus` → `Sobachus`
    **Apply:** `1Chr.19.18` la: `Sophacumque` → `Sobachumque`
    **Apply:** `1Chr.20.4` la: `Sobocheus` → `Sobochaeus`
    **Apply:** `1Chr.20.4` la: `Saphaim` → `Saphum`
    **Apply:** `1Chr.20.5` la: `Jairis` → `Jaarei`
    **Apply:** `1Chr.20.5` la: `Goliae` → `Goliathi`
    **Apply:** `1Chr.20.7` la: `Samaae` → `Semaae`
    **Apply:** `1Chr.21.15` la: `Ornanis` → `Araunae`
    **Apply:** `1Chr.21.18` la: `Ornanis` → `Araunae`
    **Apply:** `1Chr.21.20` la: `Ornan` → `Arauna`
    **Apply:** `1Chr.21.22` la: `Ornani` → `Araunae`
    **Apply:** `1Chr.21.23` la: `Ornan` → `Arauna`
    **Apply:** `1Chr.21.24` la: `Ornani` → `Araunae`
    **Apply:** `1Chr.21.25` la: `Ornani` → `Araunae`
    **Apply:** `1Chr.21.28` la: `Ornanis` → `Araunae`
    **Apply:** `1Chr.23.7` la: `Semeis` → `Simeis`
    **Apply:** `1Chr.23.10` la: `Semeis` → `Simeis`
    **Apply:** `1Chr.23.16` la: `Sabuel` → `Subael`
    **Apply:** `1Chr.23.18` la: `Solomithus` → `Solomothus`
    **Apply:** `1Chr.23.20` la: `Jesia.` → `Jesias.`
    **Apply:** `1Chr.24.2` la: `Abiu` → `Abio`
    **Apply:** `1Chr.24.30` la: `Jerimothus` → `Jeremothus`
    **Apply:** `1Chr.25.4` la: `Sabuel` → `Subael`
    **Apply:** `1Chr.25.11` la: `Isaari` → `Seri`
    **Apply:** `1Chr.26.14` la: `Selemiae` → `Meselemiae`
    **Apply:** `1Chr.26.24` la: `Sebuel` → `Subael`
    **Apply:** `1Chr.26.25` la: `Rahabias` → `Rohobias`
    **Apply:** `1Chr.26.31` la: `Jedias` → `Jerias`
    **Apply:** `1Chr.26.32` la: `Jediae` → `Jeriae`
    **Apply:** `1Chr.27.2` la: `Jasobeamus` → `Jasobaamus`
    **Apply:** `1Chr.27.4` la: `Ahohita` → `Achojensis`
    **Apply:** `1Chr.27.10` la: `Phalloniensis` → `Phaloniensis`
    **Apply:** `1Chr.27.11` la: `Sobachais, Husathita` → `Sobochaeus, Husathensis`
    **Apply:** `1Chr.27.13` la: `Netophathita` → `Nethophatensis`
    **Apply:** `1Chr.27.14` la: `Banaas Pharathonius` → `Banaias Pharathonensis`
    **Apply:** `1Chr.27.15` la: `Heldais Netophathita` → `Helebus Nethophatensis`
    **Apply:** `1Chr.27.33` la: `Arachius` → `Archita`

## b2. Draft fixes: the vocalic *i* of the *-yāh* names (decision of 2026-11-27, `names-settled-2026-11-27.md` §5)

**Decision:** accept (Nathan, 2026-11-27: "Yes, vocalic -iās")

Every *-aj-, -ej-* before the *-yāh* ending in 13–29 of the draft, all cases (Asaiah, Shemaiah, Benaiah, Maaseiah,
Mikneiah, Jedaiah, Pethahiah, Delaiah, Jehdeiah, Jeshaiah, Ishmaiah, Pedaiah). The forms rows take *-iās* in the
nominative and leave the *i* unmarked. Not changed: *Jojāda*, *Jojārībus* (the *j* a consonant), 24:9 *Mijāminī*,
11:47 *Mosōbajānus* (not *-yāh* names). 15:17 *Cūsajæ* goes in §b1 (Kishi), and 27:14 *Banaas* becomes *Banaias* there.

1. All 29.
    **Apply:** `1Chr.15.6` la: `Asajam` → `Asaiam`
    **Apply:** `1Chr.15.8` la: `Semajam` → `Semaiam`
    **Apply:** `1Chr.15.11` la: `Asaja` → `Asaia`
    **Apply:** `1Chr.15.11` la: `Semaja` → `Semaia`
    **Apply:** `1Chr.15.18` la: `Banajam` → `Banaiam`
    **Apply:** `1Chr.15.18` la: `Maasejam` → `Maaseiam`
    **Apply:** `1Chr.15.18` la: `Macnejam` → `Macneiam`
    **Apply:** `1Chr.15.20` la: `Maasejas` → `Maaseias`
    **Apply:** `1Chr.15.20` la: `Banajas` → `Banaias`
    **Apply:** `1Chr.15.21` la: `Macnejas` → `Macneias`
    **Apply:** `1Chr.15.24` la: `Banajas` → `Banaias`
    **Apply:** `1Chr.16.5` la: `Banajas` → `Banaias`
    **Apply:** `1Chr.16.6` la: `Banajas` → `Banaias`
    **Apply:** `1Chr.18.17` la: `Banaja` → `Banaia`
    **Apply:** `1Chr.24.6` la: `Semejas` → `Semeias`
    **Apply:** `1Chr.24.7` la: `Jedajae` → `Jedaiae`
    **Apply:** `1Chr.24.16` la: `Phethajae` → `Phethaiae`
    **Apply:** `1Chr.24.18` la: `Dalajae` → `Dalaiae`
    **Apply:** `1Chr.24.20` la: `Jehedejas` → `Jehedeias`
    **Apply:** `1Chr.25.3` la: `Esajas` → `Esaias`
    **Apply:** `1Chr.25.15` la: `Esajae` → `Esaiae`
    **Apply:** `1Chr.26.4` la: `Semejas` → `Semeias`
    **Apply:** `1Chr.26.6` la: `Semejae` → `Semeiae`
    **Apply:** `1Chr.26.7` la: `Semejae` → `Semeiae`
    **Apply:** `1Chr.26.25` la: `Esajas` → `Esaias`
    **Apply:** `1Chr.27.5` la: `Banajas` → `Banaias`
    **Apply:** `1Chr.27.19` la: `Jesmajas` → `Jesmaias`
    **Apply:** `1Chr.27.20` la: `Phadajae` → `Phadaiae`
    **Apply:** `1Chr.27.34` la: `Banajae` → `Banaiae`

## c. Settled-book edits (against `text/<BOOK>.usfm`, macrons as there)

**Decision:** accept (Nathan, 2026-11-27: "go ahead and make the edits in previously settled book … Unify spellings for names that refer to the same person/place")

1. **Gen 10:13** *Ananim* → *Anamim*: Mizraim's son, עֲנָמִים; 1 Chr 1:11 *Anamim*. 1738's slip (1726, 1750 and Wikisource print the same), corrected under the decision on U1's question 2.
    **Apply:** `Gen.10.13` la: `Ananim` → `Anamim`
2. **Gen 10:14** *Cassubim* → *Casluhim*: כַּסְלֻחִים; 1 Chr 1:12 *Casluhim* (the same decision).
    **Apply:** `Gen.10.14` la: `Cassubim` → `Casluhim`
3. **Gen 10:29** *Ophīren* → *Ophīrem*: Ophir, אוֹפִר, the accusative of the list (*Ophīren, Hevilam, et Jobābum*), as 1 Chr 1:23 *Ophīrem* (the same decision).
    **Apply:** `Gen.10.29` la: `Ophīren` → `Ophīrem`
4. **Gen 25:15** *Nassis* → *Naphis*: Ishmael's son, נָפִישׁ; 1 Chr 1:31 *Naphis* (the same decision).
    **Apply:** `Gen.25.15` la: `Nassis` → `Naphis`
5. **Gen 36:42** *Mabār* → *Mabsār*: Mibzar, מִבְצָר, with the Hebrew's *ṣ* (1554); 1 Chr 1:53 *Mapsār* → *Mabsār* with it (§b1; the same decision).
    **Apply:** `Gen.36.42` la: `Mabār` → `Mabsār`
6. **Num 26:12** *Namūēle Namūēlīna* → *Jamūēle Jamūēlīna*: Simeon's son is *Jamūēl-* in Gen 46:10 and Exod 6:15 (M, 2 to 1); 1 Chr 4:24 follows (§b1).
    **Apply:** `Num.26.12` la: `Namūēle Namūēlīna` → `Jamūēle Jamūēlīna`
7. **1 Sam 16:9** *Sammam* → *Semaam*: Jesse's third son, Shimea (below and §a).
    **Apply:** `1Sam.16.9` la: `Sammam` → `Semaam`
8. **1 Sam 17:13** *Samma* → *Semaa*: the same son, *Semaæ* in 2 Sam 13:3, 32 (§a: H, five of the seven Hebrew places read šim‘ā); 1 Chr 2:13, 20:7 follow (§b1).
    **Apply:** `1Sam.17.13` la: `Samma.` → `Semaa.`
9. **2 Sam 17:25** *Jethræ* → *Jethris*: Amasa's father is *Jethris* in 1 Kgs 2:5, 2:32 (M, 2 to 1; 1 Chr 2:17 *ex Jethre* agrees); the Hebrew here has Ithra, יִתְרָא, another form.
    **Apply:** `2Sam.17.25` la: `Jethræ` → `Jethris`
10. **2 Sam 21:21** *Samaæ* → *Semaæ*: the same Shimea (above).
    **Apply:** `2Sam.21.21` la: `Samaæ` → `Semaæ`
11. **2 Sam 23:33** *Arārēnsis* → *Harārēnsis*: Harar is *Harār-* in 2 Sam 23:11, 23:33a and 1 Chr 11:34–35 (M); the suffix kept.
    **Apply:** `2Sam.23.33` la: `Arārēnsis` → `Harārēnsis`

## d. Doubts and questions (nothing applied)

1. **Kept: the Hebrew changes the name on purpose** (for Nathan; recommended: keep, as Castellio does). Each would
   otherwise take the settled form:
   - 2:7 *Āchar* (עָכָר, "troubler", the verse's own pun: *quī turbāvit Isrāēlītās*) / Josh 7 *Āchān* (עָכָן).
   - 8:33, 9:39 *Esbaalem* (אֶשְׁבָּעַל) / 2 Sam 2–4 *Īsbōsethus* (בֹּשֶׁת "shame" put for Baal).
   - 8:34, 9:40 *Merībbaal* (מְרִיב בַּעַל) / 2 Sam 4, 9, 16, 19, 21 *Mephībōsethus* (מְפִיבֹשֶׁת, the same change).
   - 14:7 *Beeliāda* (בְעֶלְיָדָע) / 3:8 *Eliādam*, 2 Sam 5:16 *Eliāda* (אֶלְיָדָע: El put for Baal, the other way).
2. **Left: another name for the same man or place** (not another form of one name):
   - 1–7: 1:17 *Masechus* (מֶשֶׁךְ, Meshech, as Japheth's son) / Gen 10:23 *Massum* (מַשׁ); 2:6 *Zambris* / Josh 7:1,
     17–18 *Zabdis*; 3:1 *Daniēl* / 2 Sam 3:3 *Cheleābus*; 3:6 *Elīsāmam* / 2 Sam 5:15, 1 Chr 14:5 *Elīsūa*; 3:15
     *Sellumus* / 2 Kgs 23:30 *Jōāchazus*; 4:24 *Jārībus* / *Jāchīn* (Gen 46:10, Exod 6:15, Num 26:12) and *Zara* /
     *Sōchar* (Gen 46:10, Exod 6:15); 6:26 *Nahathus* / 6:34 *Tōæ* (now *Thōhī*, 1 Sam 1:1); 6:27 *Elīābus*, 6:34
     *Elīēlis* / 1 Sam 1:1 *Ēlīī*; the Levitical towns Joshua 21 names otherwise: 6:59 *Āsān*, 6:68 *Jochmaam*, 6:70
     *Aner*, 6:73 *Rāmōtha* and *Ānēmam*, 6:75 *Hūcōcam*, 6:76 *Hammōnem* and *Cariāthaimum*, 6:77 *Remmōnōnem* and
     *Tābōr*; 7:12 *Suphimus* / Gen 46:21 *Muppīm*, Num 26:39 *Sūphām* (the settled books disagree, and *Muppim* has
     another first letter).
   - 11 against 2 Sam 23: 11:29 *Īlais* / *Salmōn* (23:28), and *Sobochæus* / *Mobonais* (23:27; 11:29 now takes 2
     Sam 21:18's form of the same Hebrew); 11:32 *Abīēl* / *Abīalbōn*; 11:34 *Hassēmī Gezōnēnsis* / *Jasenis*, *Sāgis*
     / *Agēs* (23:11); 11:35 *Elīphal Hūris* / *Elīphelethus Ahasbais*; 11:36 *Hēpher Mechērātēnsis* / *Maachāthēnsis*,
     *Achiās* / *Elīāmus*; 11:37 *Esbais* / *Arbius*; 11:38 *Jōēl* / *Igaal*, *Mibahār* / *Bānis*, *Garis* / *Gadius*.
   - 13–29: 13:9 *Chīdōnis* (כִּידֹן) / 2 Sam 6:6 *Nachōnis* (נָכוֹן); 18:8 *Thebatha*, *Chūne* / 2 Sam 8:8 *Betha*,
     *Bērōthai*; 18:10 *Adōrāmum* (הֲדוֹרָם) / 2 Sam 8:10 *Jorāmum* (יוֹרָם); 18:16 *Abimelechō* (אֲבִימֶלֶךְ) / 2 Sam
     8:17 Ahimelech, and *Susā* (שַׁוְשָׁא) / *Saraiam*; 23:7–9, 26:21 *Leedan* (לַעְדָּן) / 6:17, 6:20 *Lebnis*
     (Gershon's son Libni); 25:4 *Ozīēl* / 25:18 *Azarēlī* (one of Heman's sons, עֻזִּיאֵל / עֲזַרְאֵל); 27:18 *Elīus*
     ("of the brethren of David") / *Elīābus* (1 Sam 16:6, 1 Chr 2:13), the identity also unsure.
3. **Applied on judgment, for review** (with the Decision lines):
   - The two elements reversed, counted as one name: 3:5 *Ammīēlis* → *Elīāmī*; 3:16–17 *Jechoniās, Jechoniæ* →
     *Jōāchin, Jōāchinis* (Jeconiah is also the name in Jeremiah, Esther and Matthew; Jeremiah will meet it again).
   - The first in the book breaking a tie: 15:17 Kushaiah → 6:44's *Cīsis* (Kishi); 24:30 *Jerimōthus* → 23:23's
     *Jerēmōth-*; 25:11 *Isaārī* → 25:3's *Seris* (*Isaār-* is Izhar); 25:4 Heman's son Shebuel takes *Sūbāēl* (25:20)
     as Gershom's son does. Jeriah, tied 2–2 (26:31–32 *Jedi-*): *Jeri-*, the Hebrew's *r*.
   - Shimea, Jesse's son: the settled books tie 2–2 (*Samm-*, *Sema-*); *Sema-* follows five of the seven Hebrew
     places, and changes 1 Sam 16:9 and 17:13, where the Hebrew says Shammah, and 2 Sam 21:21. The other way, *Samm-*,
     would change 2 Sam 13:3, 13:32, 21:21 and 1 Chr 2:13, 20:7.
   - Ornan → *Arauna, Araunæ* through 1 Chr 21 (eight words, S), though Chronicles spells him one way and 2 Sam 24's
     Hebrew three.
   - 27:15 *Heldais* taken as the hero Heleb (11:30 Heled), both Netophathites; 27:2–15 are the heroes of 11.
   - 20:5 *Jāīris* → *Jaarei*: the same man as 2 Sam 21:19, whose Hebrew (יעור, יַעְרֵי) is not Jair of Gilead's.
4. **Identity uncertain, left:**
   - 23:9 *Semeis*: his three sons are reckoned to Laadan; 23:7 and 23:10's Gershonite is now *Simeis*.
   - 27:4 *Dōdais* (דּוֹדַי) the Ahohite: Eleazar's father Dodo (11:12, now *Dōdis*; 2 Sam 23:9's Kethiv is דדי), or the
     captain himself? Left; his epithet is unified (*Achojēnsis*).
   - 27:8 *Samahothus Jazeraēnsis* (שַׁמְהוּת): the hero Shammah/Shammoth (11:27, now *Samma Harōdius*)? Another
     epithet; left.
   - 27:25 *Asmothus* (עַזְמָוֶת, the treasurer): the same Hebrew name as 8:36, 9:42 *Azmothum*, 12:3 *Azmothī*, 11:33
     *Azmavethus*, other men as far as can be told; *As-* only here. Left (U1's §d 5 too).
   - 11:41 *Oolais* (Zabad's father) and 2:31 *Oholaim* (Sheshan's child, whose line has a Zabad at 2:36): both אַחְלָי,
     possibly one; left.
   - 24:7 *Jedaiæ* and 9:10 *Jadaiās*; 24:9 *Melciæ* and 9:12 *Malciæ*; 24:14 *Emmērō* and 9:12 *Immēris*: the
     priestly courses and families named after them (r9's question), the men of 9 living after the exile. Left; if the
     course should keep one spelling: *Jed-* or *Jad-*, *Melc-* or *Malc-*, *Immēr-*.
   - 15:18 *Jaazīēlis fīlium* (Castellio reads בֵּן as "son") and 15:20 *Ozīēl* (Aziel): if one man, Castellio's 15:18
     makes him Zechariah's father; left.
   - 1:39 *Hōmāmum* (הוֹמָם) and Gen 36:22 *Hēmārem* (Hebrew הֵימָם, Hemam): Genesis's *r* looks like another slip of
     question 2's kind (Wikisource has it too); not decided here. If Gen 36:22 → *Hēmāmem*, then 1:39 → *Hēmāmum*.
5. **11:33 *Baharūmēnsis* and 2 Sam 23:31 *Beroniēnsis*** (Azmaveth): the settled form looks like a slip (1 Chr
   הַבַּחֲרוּמִי, 2 Sam הַבַּרְחֻמִי; *Beroni-* is neither, perhaps *Berumi-* misread); 1738 prints it so
   (`text/orig/2SA.usfm`), and no other witness of 2 Samuel is at hand. Not unified. Recommended: read 1554's 2 Sam
   23:31; if it has *Barhum-*/*Berum-*, correct 2 Sam to it and bring 11:33 along. (Bahurim itself is *Bahūrīm* in 2
   Sam 16:5, 17:18, 19:16, 1 Kgs 2:8, but *Bathūrīm* in 2 Sam 3:16: for the later screen of `name-clusters.tsv`.)
6. **New Testament clashes** (left; the OT form wins in the OT): Matt 1:7 *Ābīam, Ābīās* (1 Chr 3:10 now *Ābīamum,
   Ābīamus*); Matt 1:11–12 *Jechoniam, Jechoniās* (1 Chr 3:16–17 now *Jōāchin, Jōāchinis*). Matt 1:4–5 *Salmōn* agrees
   with 2:11 now.

## For the merge

- **Merged rows to drop** once §b1–b2 are applied (their words are gone; merge.py drops such rows itself, and the new
  rows replace them), found by script in `data/decisions/1Chr.forms.tsv`: *Aliān* 1:40, *Hamrān* 1:41, *Jachān* 1:42, *Pāi* 1:50, *Mapsār* 1:53, *Thōlādam* 4:29, *Sōphais* 6:26, *Tōæ* 6:34, *Hīlēn* 6:58, *Gērsōmiōrum* 6:62, *Gērsōmiīs* 6:71, *Māsāl* 6:74, *Achōīta* 11:12, *Sammōthus* 11:27, *Harōrius* 11:27, *Hēledus* 11:30, *Hūrais* 11:32, *Sāchāris* 11:35, *Hezrō* 11:37, *Gērsōmiīs* 15:7, *Elīsāphāniīs* 15:8, *Asajā* 15:11, *Semajā* 15:11, *Cūsājæ* 15:17, *Maasējam* 15:18, *Macnējam* 15:18, *Maasējās* 15:20, *Macnējās* 15:21, *Thōus* 18:9, *Thōō* 18:10, *Banajā* 18:17, *Sōphacus* 19:16, *Sōphacumque* 19:18, *Ornanī* 21:22, *Ornanī* 21:24, *Ornanī* 21:25, *Sabūēl* 23:16, *Solōmīthus* 23:18, *Abīu* 24:2, *Jehedejās* 24:20, *Jerimōthus* 24:30, *Sabūēl* 25:4, *Isaārī* 25:11, *Sebūēl* 26:24, *Rahabiās* 26:25, *Jediās* 26:31, *Ahōhīta* 27:4, *Phallōniēnsis* 27:10, *Husāthīta* 27:11, *Netōphāthīta* 27:13, *Pharathōnius* 27:14, *Netōphāthīta* 27:15, *Jesmajās* 27:19 (53).
- U1's §d 5 entries for 11:12 *Achōīta* and 27:4 *Ahōhīta*, and its notes for U2, are settled by §a here.
- 27:14's new *Banaiās* and 15:18–27:34's §b2 rows replace the readers' *-jās* rows, as U1's did.

## Check

`python -m pipeline review check` on a copy of this file with every Decision line set to `accept`, `--all`: 13 items,
132 Apply lines, **132 `ok`** (§b1 and §b2 against `text/draft/1CH.usfm`, §c against the settled books), 2026-11-27.
