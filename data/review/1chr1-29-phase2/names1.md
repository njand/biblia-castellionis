# 1 Chronicles 1–5: one form per person, place and people (names reader N1, 2026-11-25)

Every capitalized word of chapters 1–5 in `text/draft/1CH.preview.usfm` (the draft with r1's and r2's rows merged in
`data/decisions/1Chr.forms.tsv`) that is not also a common word was grouped by its unmarked stem (614 groups) and
checked against the settled text (`data/gold/`, every settled book through 2 Kings and the NT) and against the same
stem in chapters 6–29 of the preview, then Gaffiot and W (`pipeline latin macron`), the Greek (Brenton) and the Hebrew
(WLC), in 2 Kings' order (`2kgs1-25-phase2/names.md`): settled form, Gaffiot, the Greek's η/ω, the Hebrew vowel
(qamets, tsere, holem, shureq, hireq-yod long; decision 52; nothing read from an unpointed Kethiv). Gentile adjectives
take the founder's marks and the suffix's quantity; nominatives in *-as* take *-ās* (1 Kings call 2); names on the
Hebrew alone are marked only where Castellio's vowel is the Hebrew's (2 Kings call 4). Chapter 1 was read beside
Gen 5, 10, 11, 25 and 36 verse by verse; chapters 2–3 beside Gen 38, 46, Num 26, Ruth 4, 1 Sam 16–17, 2 Sam 3, 5,
17, 1 Kgs 4:31, Josh 7, Exod 6, 31 and Matt 1.

**1554 read on the page.** The questions turned on whether a spelling is Castellio's or 1738's, so the 1554 pages
(Castellio's lifetime edition, MDZ bsb10196330, cached in `sources/mdz-1554/`) were read for the whole of
chapters 1–5: canvas 221 (columns 417–418, 1:1–2:29), 222 (419–420, 2:29–4:22) and 225 (421–422, 4:22–5:26), with
zoomed crops of 1:9, 1:50–54, 4:1–2, 4:18–21 and 5:6 from the IIIF image service. Where 1554 has the spelling 1738
prints, it is Castellio's own and is kept (decision 58); where 1738 departs from 1554, from the Hebrew and from its own
form elsewhere in the book, a draft fix is proposed below.

**Output**: `names1-forms.tsv`, **16 rows**, only where the decided form differs from the preview: 9 replace preview
forms, 7 override merged readers' rows (r1's *Mapsār*, *Thiratiōrum*, *Simeatiōrum*, *Sūchatiōrum*; r2's
*Eliasībus*, *Asthamōa*, *Benzōhētus*; three of them because of the draft fixes). Every row's form,
unmarked, spells a word of its verse in `text/draft/1CH.usfm` (checked by script), except the four that assume the
draft fixes (1:53 *Mabsār*, 4:2 *Lāhadum*, 4:19 *Esthamōa*, 4:20 *Benzōhēthus*): **apply the fixes before merging
these rows.** Once they are applied, the merged rows `1Chr.1.53 Mapsār` (r1), `1Chr.4.19 Asthamōa` and
`1Chr.4.20 Benzōhētus` (r2) no longer match a word and can be dropped. No other file written.

The printed text (`text/orig/1CH.usfm`) keeps 1738's spellings whatever is decided here.

## Proposed draft fixes (1738's departures from Castellio's 1554)

Each is 1738's own spelling (the read lines, `data/witnesses/read-1738/1Chr1-29.tsv`, and `text/orig/1CH.usfm`),
against 1554 read on the page.

1. **1:9** *Sabahacham* → *Sabathacham*: Sabtecha (סַבְתְּכָא). 1738 breaks the word *Saba-/hacham* (rows 16–17) and
   drops the *t*; 1554 prints *Sabathacham* (canvas 221, column 417, zoomed), as Wikisource, and the settled Gen 10:7
   has *Sabathacam*. No forms row needed (unmarked, as Genesis).
    **Apply:** `1Chr.1.9` la: `Regmam et Sabahacham.` → `Regmam et Sabathacham.`
2. **1:53** *Mapsar* → *Mabsar*: Mibzar (מִבְצָר; Greek Βαβσάρ). 1554 prints *Mabſar* (canvas 221, column 418,
   zoomed); the settled Gen 36:42 *Mabār* has the *b* too. 1738's *p* has no ground. Then the forms row *Mabsār*. Low
   priority.
    **Apply:** `1Chr.1.53` la: `Theman, Mapsar,` → `Theman, Mabsar,`
3. **4:2** *Jahadum* → *Lahadum*: Lahad (לָהַד; Greek Λαάδ). 1554 prints *Iahathus Ahumaim & Lahadum* (canvas 222,
   column 420, zoomed); 1738's *Iahadum* (row 291) makes another name, likely from *Iahathum, Iahathus* just before.
   Then the forms row *Lāhadum*. r2 left *Jahadum* as Castellio's consonants; 1554 shows they are 1738's.
    **Apply:** `1Chr.4.2` la: `Ahumaim et Jahadum.` → `Ahumaim et Lahadum.`
4. **4:19** *Asthamoa* → *Esthamoa*: Eshtemoa (אֶשְׁתְּמֹעַ), the same name as 4:17 *Esthamoæ* (both editions).
   1554 prints *Eſthamoa Maachathita* (canvas 222, column 420, zoomed); 1738 *Astha-/moa* (rows 333–334, read on the
   page; the OCR had *E-*). Then the forms row *Esthamōa*. Low priority. (1554's *Maachathita* against 1738's
   *Maachatita* is not proposed: 1738's spelling is the settled *Maachātī*, 2 Kgs 25:23.)
    **Apply:** `1Chr.4.19` la: `Garmis et Asthamoa Maachatita,` → `Garmis et Esthamoa Maachatita,`
5. **4:20** *Benzohetus* → *Benzohethus*: Ben-zoheth, beside *Zohethus* in the same clause (זוֹחֵת … בֶן־זוֹחֵת).
   1554 prints *Zohethus, & Benzo-/hethus* (canvas 222, column 420, zoomed); 1738 drops the *h* (row 336). Then the
   forms row *Benzōhēthus*.
    **Apply:** `1Chr.4.20` la: `Zohethus et Benzohetus.` → `Zohethus et Benzohethus.`
6. **5:6** *Teglatphalnasare* → *Theglatphalnasare*: Tilgath-pilneser, *Theglatphalnasarem* at 5:26 in 1738 itself;
   1554 prints *The-/glatphalnaſare* at 5:6 (canvas 225, column 421, zoomed) and *Theglatphalnaſarem* at 5:26. No
   forms row needed (unmarked). Chronicles' *-phalnasar* (פִּלְנְאֶסֶר) is kept beside 2 Kings' settled
   *Theglathphalasar* (פִּלְאֶסֶר): another form of the name in the Hebrew.
    **Apply:** `1Chr.5.6` la: `abductus est a Teglatphalnasare Assyriae` → `abductus est a Theglatphalnasare Assyriae`

Not proposed (Castellio's own, 1554 has them): *Esron* 2:9 beside *Hesron* (1554 prints *Eſron* at 2:9 and at 4:1,
where 1738 has *Hesron*); *Maredus* 4:18 beside *Meredum* 4:17 (both in 1554); *Iercemias* 3:18 (1554 *Iercemias*);
*Talmais* 3:2 beside the settled *Thomais* (2 Sam 3:3; 1554 *Talmais*); *Gaaladi*, *Iadoæ* 5:14; *Rajas* 4:2 and
*Raja* 5:5 (Reaiah twice, two declensions; 1554 *Raia* at 5:5); *Semmaam* 2:13 and *Semaam* 3:5 beside the settled *Samma(m)* (1 Sam 16–17)
and *Sammūa* (2 Sam 5:14), other Hebrew names (שִׁמְעָא); *Salcam* 5:11 beside the settled *Salcham* (Deut 3:10,
Josh 12:5, 13:11; 1554 *Salcam*). Where 1738 differs from 1554 and is the better form, 1738 is kept: *Mesechus,
Thiras* 1:5 (1554 *Mesecus, Thira*), *Hesron* 4:1, *Haran* 2:46 (1554 *Haram genuit*), *Maachatita* 4:19.

## The readers' questions

| Name | Hebrew · Greek | Decided | Why |
|---|---|---|---|
| *Esron* 2:9 / *Hesron* (r1) | חֶצְרוֹן · Ἐσερών | **kept** *Esrōn* | Castellio's: 1554 prints *Eſron* at 2:9 and at 4:1 (where 1738 has *Hesron*). Not brought to one form (decision 58) |
| *Jābēnsium* 2:55 (r1) | יַעְבֵּץ · Ἰάβις | ***Jabēnsium*** | the town Jabez, not Jabesh (יָבֵשׁ, the settled *Jābēnsium* 1 Sam 11:5 and W's *Iābēs*); patah, tsere: the *ē* as r2's *Jabēs* (4:9–10), the man of the same name |
| *Zamrām* 1:32 (r1) | זִמְרָן · Ζεμβράμ | **kept** | the settled *Zamrānem* (Gen 25:2, the same man) marks the *ā*; *Zamram* is a nominative in a list of nominatives (1554 *Zamram, Iocſan, Madan, Madian, Isbocus, & Sua*), Castellio's *-m* the Greek's, not a case ending |
| *Rohōbōthis* 1:48 (r1) | רְחֹבוֹת | **kept** | holem twice; Gen 36:37 *Robōthō* is another spelling (1554 *Rohobothis* here) |
| *Metabeēl* 1:50 (r1) | מְהֵיטַבְאֵל | **kept** | 1554 *Me tabeel*; Castellio's *-eel* is *-ēl* after a vowel as *Mahalaleēl* (1:2); Gen 36:39 *Meētabēlem* another spelling |
| *Hemāthem* 1:16 (r1) | חֲמָתִי | **kept** | Castellio's *Hemath-* is the settled place's spelling (*Hemātham, Hemāthæ*, 2 Kings' *Hemāth-* throughout); Gen 10:18 *Hamathem* (unmarked) is another spelling: question 3 |
| *Thiratiōrum, Simeatiōrum, Sūchatiōrum* 2:55 (r1) | תִּרְעָתִים, שִׁמְעָתִים, שׂוּכָתִים | ***Thirātiōrum, Simeātiōrum, Sūchātiōrum*** | the qamets on Castellio's *a*; the same *-atius* coinage as *Netōphātis* (2:54, r1) and *Netōphātiōs* (9:16, r4), whose stem is marked |
| *Jethrīna* … 2:53 (r1) | | **kept** | *-īnus* as the settled *Rūbēnīna*; the stems as r1 |
| *Nabajothus* 1:29, *Aja* 1:40 (r1) | נְבָיוֹת; אַיָּה | **kept** (with *j*) | the draft's *j* between vowels, as the settled *Ajæ* (2 Sam 3:7, the same Hebrew name), *Banajas*, *Sarajam*; Genesis (*Nabaiothus* 25:13, *Nabaiothī* 28:9, 36:3, *Aiam* 36:24) keeps the *i* of its older transcription: question 2. Unmarked, as Genesis |
| *-jās* / *-jas* (r2) | | **kept as the readers have them** | the settled *Banajas* (2 Sam, 1 Kgs, 11×), *Sarajas* (2 Kgs 25:23), *Asajas* (2 Kgs 22:14) are short, every other settled *-ās* long (1 Kings call 2: each settled name keeps its form, the unsettled take *-ās*). So *Sarajas* 4:13–14, *Asajas*, *Banajas* 4:36 stay short (the same Latin names), and the new *Raphajās, Phelejās, Dalajās, Jesōhajās, Samajās, Odujās*, and ***Phadajās*** 3:18 (the preview's short *-as* missed) take *-ās*. One form for all *-jas* is question 1 |
| *Jetūræōs* 5:19 (r2) | יְטוּר · Gaffiot *Ĭtūræus* | **kept** | the people's own word is in Gaffiot with *ū* (and the shureq); 1554 *Ieturæos*. The founder is *Jatur* 1:31 (1554 *Iatur*), as the settled *Jetur* (Gen 25:15) unmarked: another spelling, left as settled; question 4 |
| *Jercemiās* 3:18 (r2) | יְקַמְיָה | **kept** | 1554 prints *Iercemias* too: Castellio's, not 1738's slip, though the name is the same as 2:41 *Jecamiās* |
| *Talmais* 3:2 / *Thomais* (r2) | תַּלְמַי | **kept** | 1554 *Talmais*; the settled 2 Sam 3:3 *Thomais* is Castellio's other spelling (decision 58) |
| *Jādōæ* 5:14 (r2) | יָרוֹחַ | **kept** (r2) | 1554 *Iadoæ*: Castellio's *d*; the vowels are the Hebrew's (qamets, holem), so marked as call 4 |
| *Jahadum* 4:2 (r2) | לָהַד · Λαάδ | ***Lāhadum*** | draft fix 3: 1554 *Lahadum* |
| *Jezraelitide* 3:1 (r2's unwritten row) | הַיִּזְרְעֵאלִית | ***Jezrælītide*** | the settled *Jezræl-* stem (2 Sam 3:2 *Jezrælēnsī*, the same woman) and *-ītis* (*Isrāēlītide*, *Carmēlītide*) |
| the œ/æ step (r2) | | 4:16 ***Asaraēlem*** | in 1–5 the readers' rows already undo *Eliœnais* (3:23, 3:24, 4:36) and *Jœlis* (5:4, 5:8); the only other false join left is *Asarælem* (אֲשַׂרְאֵל, *Asar-ēl*; 1554 and 1738 *Asaraelem*). *Abimælem* 1:22 and *Jezræl* 4:3 join two syllables too but are the settled forms (Gen 10:28; 1 Sam, Kings), so kept |

## Other calls

| Name | Hebrew | Decided | Why |
|---|---|---|---|
| *Thogormas* 1:6 | תֹגַרְמָה | ***Thogormās*** | Castellio's *-as* nominative here (1554 too), unsettled in that form (Gen 10:3 *Thogorma*): call 2, as *Esdrās* 4:17 and Genesis's *Ascanās* |
| *Eliasībus* 3:24 | אֶלְיָשִׁיב · Ἑλιασεβών | ***Eliāsībus*** | Castellio's *a* is the qamets of *-yā-*, as the settled *Eliācīmus* (Matt 1:13), *Eliāda* (2 Sam 5:16) |
| *Gedoris* 4:18 | גְּדוֹר | ***Gedōris*** | one form with 4:4, 4:39 and the settled *Gedōr* (Josh 15:58) |
| *Jejel* 5:7 | יְעִיאֵל | ***Jejēl*** | one form with r6's *Jejēl, Jejēlem* (15:18 …) |
| *Michaēlis* 5:14 | מִיכָאֵל · W *Michāēl, -is* | ***Michāēlis*** | one form with *Michāēl* 5:13 and the settled *Michāēl* (Jude 1:9); the settled Num 13:13 *Michaēlis* is the odd one (question 5) |
| *Odujās* 3:24 | Kethiv הדיוהו | kept | unpointed: no *Ō* to read (5:24 *Hōdaviās* has the pointed הוֹדַוְיָה) |
| *Dadanem* 1:9, *Dadān* 1:32 | דְּדָן both | kept | two men, each as his settled parallel (Gen 10:7 *Dodanem* unmarked, Gen 25:3 *Dodān*) |
| *Jobābum* 1:23, *Jōbābus* 1:44 | יוֹבָב | kept | two men, each as Genesis (10:29 *Jobābum*, 36:33 *Jōbābus*) |
| *Uzus* 1:17, *Hūzus* 1:42 | עוּץ | kept | two men, each as Genesis (10:23 *Usum*, 36:28 *Ūzum*) |
| *Saulus* 1:48, 4:24 | שָׁאוּל | kept (r1, r2) | the Edomite king and Simeon's son as Gen 36:37, Exod 6:15, Num 26:13, not King Saul's *Saūlus* (5:10 *Saūlī* is the king's) |
| *Hosæ* 4:4 | חוּשָׁה | kept unmarked | Castellio's *o* is not the shureq |
| *Ahis, Jeseis, Jesis, Iiseis, Simris, Siphæis* | -ִי names | kept unmarked | Castellio's *-is* for the final *-i*, unmarked as the settled *Semeis* (2 Kings) |

## Hard calls (for Nathan)

1. **-jas against -ās.** The settled *Banajas* (11×), *Sarajas*, *Asajas* are short and every other settled nominative
   in *-as* is long. 1 Chronicles follows each settled name and gives the new ones *-ās* (r2's six, my *Phadajās*). If
   you want *-ās* throughout, the settled 2 Sam/1–2 Kgs *Banajas*, 2 Kgs 25:23 *Sarajas*, 22:14 *Asajas* need your hand
   edit, and 1 Chr 4:13–14 *Sarajas*, 4:36 *Asajas*, *Banajas* (and N2's, N3's) follow.
2. **Genesis's *Nabaiothus, Nabaiothī, Aiam*** (25:13, 28:9, 36:3, 36:24) keep the *i* where 1 Chronicles' draft, and
   the settled *Ajæ* (2 Sam 3:7), have *j*. Left as they are; one spelling across the Bible would need your hand edit of
   Genesis.
3. **Gen 10:18 *Hamathem*** (settled, unmarked) against 1:16 *Hemāthem* and every settled *Hemāth-*. Castellio's
   two spellings of the Hamathite; the marks differ because Genesis is unmarked. If wanted, Genesis's *Hamāthem* by
   hand.
4. **The founder *Jatur* 1:31 / *Jetur* Gen 25:15** (unmarked, settled) against his people *Jetūræōs* 5:19 (Gaffiot
   *Ĭtūræus*, shureq). The gentile is marked from Gaffiot; the founder stays as settled. Say if the founder should take
   the *ū* (Gen 25:15 by hand, then 1:31).
5. **Num 13:13 *Michaēlis*** (settled) against *Michāēl* (Jude 1:9, W, the Hebrew's qamets) and this book's
   *Michāēl, Michāēlis*. Recommended: your hand edit of `text/NUM.usfm` 13:13 *Michaēlis* → *Michāēlis*.
6. **Draft fixes 2 and 4** (*Mabsar*, *Esthamoa*) are 1738 against 1554 where the reading is not wrong in itself
   (*Mapsar* is near the name, *Asthamoa* the same man as 4:17's *Esthamoæ* in another spelling). Proposed for one
   form; drop them to keep 1738.

## For the names readers N2 (6–12) and N3 (13–29)

- *Michaēlis* 6:40, 27:18 → *Michāēlis* if the 5:14 row is accepted (one form with *Michāēl* 7:3, 8:16).
- *Jeūsum* 8:39 against *Jeus* 1:35, 7:10 and the settled Gen 36:18 *Jeus* (unmarked): another man (Jeush, יְעוּשׁ),
  but the same Latin name.
- *Phadajæ* 27:20 and *Jōēl-* are consistent with 1–5; *Eliasībō* 24:12 (Eliashib, אֶלְיָשִׁיב) as *Eliāsībō*
  (3:24).
- 1554 is cached for the whole book (`sources/mdz-1554/t221.jpg`–`t239.jpg`; canvases 224 and 226 are the same
  opening): it settles whether a doubtful spelling is Castellio's or 1738's. In 1–5 it showed four 1738 slips the read
  lines could not.

## Report

- **Rows**: 16 in `names1-forms.tsv`: 2:55 ×4, the rest one each (1:6, 1:53, 3:1, 3:18, 3:24, 4:2, 4:16, 4:18, 4:19,
  4:20, 5:7, 5:14); 7 override merged rows, 9 replace preview forms. Four rows assume the draft fixes.
- **Draft fixes proposed** (each against 1554 read on the page): *Sabahacham → Sabathacham* (1:9), *Mapsar → Mabsar*
  (1:53, low), *Jahadum → Lahadum* (4:2), *Asthamoa → Esthamoa* (4:19, low), *Benzohetus → Benzohethus* (4:20),
  *Teglatphalnasare → Theglatphalnasare* (5:6).
- **For Nathan**: calls 1 (*-jas*), 2 (Genesis's *i*), 3 (Gen 10:18 *Hamathem*), 4 (*Jetur*'s ū), 5 (Num 13:13
  *Michaēlis*), 6 (fixes 2 and 4).
