# Ezra: one form per person, place and people (names reader, 2026-11-27)

Every capitalized word of `text/draft/EZR.preview.usfm` (the draft with r1–r3's rows merged in
`data/decisions/Ezra.forms.tsv`) that is a name or a name's adjective was grouped by its unmarked key (420 keys; the
common words that open a sentence set aside) and checked in 2 Chronicles' order (`2chr1-36-phase2/names.md`, after 2
Kings'): the settled form (`data/gold/`, every settled book through 2 Kings and the NT), 2 Chronicles' preview and its
`names-forms.tsv` (not yet approved, but following 2 Kings) for the families and Levites both books name, Gaffiot
(`pipeline latin macron`), the Greek (Brenton's 2 Esdras, `sources/parallel/lxx/Ezra.tsv`: η/ω) and the Hebrew and
Aramaic (WLC; OSHB's proper-noun tags to find the names, the Qere where it has one: qamets, tsere, holem, shureq,
hireq-yod long; decision 52). 2 Chronicles' rules carried over: unsettled nominatives in *-ias* (and *-ajas, -ejas*)
take *-ās* (1 Kings call 2); a settled person or Latin name keeps its settled form (*Banajas*, *Sarāis*, *Ūris*,
*Zābūdus*); the vowel before an OT *j* is left unmarked (*Sarajā*, *Jadajā*, *Maasejās*); where Castellio's vowel is
not the Hebrew's it is left unmarked (*Jōsedecī*, *Hāsomō*); a final *ai* (*Bēbai*, *Sōtai*) and an *-ais* genitive are
left unmarked (the settled *Bērōthai*, *Ithais*, *Heddais*); a hireq before a doubled yod is short (*Tōbiæ*, *Jeziās*,
*Issiās*). 1573's OCR (MDZ search) was looked at for 10:22, 10:27–28, 2:44, 8:5, 8:33, 10:33 and the variant spellings
below. 118 keys already agree with the settled form; the rest were decided name by name with the Hebrew beside them.

**Output**: `names-forms.tsv`, **268 rows**, only where the decided form differs from the preview. Each note says what
it replaces (`replaces the preview's …`: 267) or which merged row it overrides (`overrides the merged …`: 1, r1's
*Nasīa* → *Nasīā*, 2:54, the ablative). Built by a script in the scratch folder
(`…/scratchpad/ezra-names/rows.py`, `build.py`); every row's form, unmarked, spells a word of its verse in
`text/draft/EZR.usfm` (checked by script), except the two rows that assume the draft fixes below (10:28 *Bēbai*,
10:22 *Eliōēnais*): **apply the fixes before merging these rows.** No other file written. Ezra is mostly lists, so the
rows are many: 154 carry a Hebrew-only mark (call 4), 36 are the list's first-declension ablatives in *-ā* (call 1),
33 nominatives in *-ās*, 22 second-declension ablatives in *-ō* the preview left short.

The printed text (`text/orig/draft/EZR.usfm`) keeps 1738's spellings whatever is decided here. Nehemiah 7 repeats
ch. 2's list: these forms should carry over to it.

## Proposed draft fixes (names brought to one form)

Each is 1738's own spelling of the same name elsewhere in Ezra (`text/orig/draft/EZR.usfm`), the kind Nathan accepted
for 2 Kings (`2kgs1-25-draft-fixes.md` §4) and 2 Chronicles proposed (*Jechelia → Jecholia*). Each old context occurs
once in its verse of `text/draft/EZR.usfm` (checked by script). Both stand in 1573 too, so both are Nathan's calls
(calls 2 and 3).

1. **10:28** *Benai* → *Bebai*: the family of Bebai (בֵּבָי; Greek Βαβεΐ here), the same family as 2:11 and 8:11, where
   1738 prints *Bebai* (×3: *A Bebai*, *Ex Bebai Zacharias Bebais filius*). 1738 prints *a Benai Ioannes* here, and
   1573 *A Benai Iohannes* (MDZ OCR, canvas 311; r3 saw the same); 1573 prints *Bebai* at 2:11 and 8:11. An *n* for a
   *b*, read by no source; the Hebrew and the Greek both have the *b*. Recommended.
    **Apply:** `Ezra.10.28` la: `a Benai Joannes` → `a Bebai Joannes`
2. **10:22** *Elionais* → *Elioenais*: Elioenai (אֶלְיוֹעֵינַי), the same Hebrew name as 8:4 (אֶלְיְהוֹעֵינַי) and 10:27
   (אֶלְיוֹעֵנַי), where 1738 prints *Elioenais*; another man of the name. 1573 also prints *Elionais* here (canvas 311)
   and *Elioenais* at 8:4, 10:27 and six times in 1 Chronicles (MDZ OCR). The Greek has Ἐλιωναΐ at both 10:22 and
   10:27, so the Greek does not explain the one form without *e*: most likely a letter dropped in Castellio's first
   printing and carried on. Recommended, but weaker than fix 1 (another man; Castellio does spell one Hebrew name two
   ways for two men in one verse, *Malcias, … Melchias* 10:25).
    **Apply:** `Ezra.10.22` la: `Phashure Elionais, Maasejas` → `Phashure Elioenais, Maasejas`

**Not proposed** (Castellio's other transliterations, kept as Nathan kept 2 Kings' *Netophatita* and *Reblatham*):
*Zathu* 2:8 beside *Zattu* 10:27 (Zattu, זַתּוּא; 1573 *Zathu*, *Zatu*; marked *Zathū*, *Zattū*); *Phahatmoabo* 2:6
beside *Phahathmoab-* 8:4, 10:30 (the *th*); *Meremotho* 8:33 beside *Meremotus* 10:36; *Elipheletus* 10:33 beside
*Elīphelethus* 8:13 (the settled 2 Sam 23:34 form); *Hasumo* 2:19 beside *Hasomo* 10:33 (Hashum, חָשֻׁם with qibbuts;
1573 *Hasomo* too); *Beguai* 2:2, 2:14 beside *Begui* 8:14 (Bigvai; 1573 the same); *Bennois* 8:33 beside *Bennuis*
10:30, 10:38 (Binnui; 1573 *Bénois*); *Samajas* 8:13 beside *Semejās* 10:21, 10:31 (Shemaiah); *Malcias* beside
*Melchias* 10:25 (two men named Malchijah in one verse); *Eddonem, Eddoni* 8:17 beside *Addōnis* 5:1, 6:14 (two men,
and two Hebrew spellings, אִדּוֹ and עִדּוֹא). Against the settled books: *Jerechone* 2:34 (the settled *Hierichūs*),
*Berzelai, Berzelais* 2:61 (the settled *Berzellæus*), *Basaleel* 10:30 (the settled *Beselēl*), *Anathotenses* 2:23
(the settled *Anāthōth-*), *Esarhaddonis* 4:2 (the settled *Ēsaraddōn*): each kept, marked by the settled stem where it
has one.

## The readers' questions

| Name (reader) | Hebrew · Greek | Decided | Why |
|---|---|---|---|
| **The list's first-declension ablatives** (r1, r3): *Jesua, Nehemia, Reeleja* 2:2, *Sephatia* 2:4, *Senaa* 2:35, *Jadaja* 2:36, *Hatita* 2:42, *Siha, Hasupha* 2:43, *Siaa* 2:44, *Lebana, Hagaba* 2:45, *Raaja* 2:47, *Necoda* 2:48, *Uza, Phasea* 2:49, *Asna* 2:50, *Hacupha* 2:51, *Mahira, Harsa* 2:52, *Thama* 2:53, *Nasīa, Hatipha* 2:54, *Pharuda* 2:55, *Jala* 2:56, *Saphatia* 2:57, 8:8, *Thelmela* 2:59, *Habaja* 2:61, *Atersatha* 2:63, *Jesua* 2:40, 10:18, *Sechenia* 8:3, *Ahava* 8:31, *Jaazia* 10:15 | | ***-ā*** on every one (36 rows) | Each is governed by *ā/ab*, *cum*, *ex*, *prōgnātī*, *nātī* or an ablative absolute (r1, r3, checked again in context): the first-declension ablative, long. **2 Kings and 2 Chronicles mark it on names every time** (by script over the settled text and 2 Chronicles' preview: 2 Kings *ā Baalsālisā, ab Ēlīā, cum Amasīā, cum Ēsajā, ab Helciā, ā Gabā*, and r8's *Haphsībā, Idīdā* with *mātre*; 1 Kings *ā Sarēdā, ab Adōniā, cum Baasā*; 2 Chronicles *ab Ābīā, cum Ochoziā, ab Ezechiā, cum Semejā, ā Jojādā*, and its rows *Jecholiā, Daniā, Sephathā*); in the settled OT the only unmarked ones are six slips (Noticed). The stem marks follow the Hebrew as for any name. Two in *-aa* take two marks, *Senāā*, *Sīaā*, as the settled *Gabāā* and *Saraā* (Judg 13:2). The preview's *Ezechiā*, *Jorā* (→ ***Jōrā***, holem, Ἰωρά) and *Ārā*, and the merged *Sarajā, Baanā, Harāmā, Gabā, Sīsarā* already had it; ***Nasīā*** overrides r1's *Nasīa* |
| *Ab Ārā* 2:5 (r1) | אָרַח · — | ***Ārā*** **confirmed** (no row) | Arah: the qamets, and the ablative. The preview reached the right marks by taking the altar (*āra*); the settled *Āra* is the altar (1 Kgs 13:2) |
| *Elionais* 10:22, *Eliœnais* 8:4, 10:27 (r3) | אֶלְיוֹעֵינַי; אֶלְיְהוֹעֵינַי; אֶלְיוֹעֵנַי · Ἐλιωναΐ | ***Eliōēnais*** ×3 | draft fix 2 for 10:22; the *o* and *e* are two vowels (holem, tsere), not a diphthong, so not the preview's ligature *œ*: written apart and marked, as the settled *Jōēl, Dōēgus, Arōēr, Gelbōe* (call 5) |
| *Benai* 10:28 (r3) | בֵּבָי · Βαβεΐ | ***Bēbai*** | draft fix 1; *Bē-* the tsere, as 2:11, 8:11 *Bēbai*, *Bēbais* |
| *Jesuajoabi* 2:6 (r1) | יֵשׁוּעַ יוֹאָב · Ἰησουὲ Ἰωάβ | ***Jēsūajōābī***, one word | 1738 *Iesuaioabi*; 1573's OCR has no such word (the page not looked at). Castellio makes Jeshua-Joab one family (*ex Jesuajoabi nātīs*, genitive with *nātīs* as 2:40 *Odaviæ nātīs*); kept one word as printed. Marks: *Jēsūa-* as 2:2's *Jēsūā*, *-jōāb-* as the settled *Jōābō* |
| *Lodadide* 2:33 (r1) | לֹד חָדִיד · Λοδαδί | ***Lōdādīde***, one word | Lod and Hadid as one place; 1573 prints *Lodadide* too (MDZ OCR, canvas 306), so Castellio's. Holem; qamets, hireq-yod |
| *Machmantini* 2:27 (r1) | מִכְמָס | ***Machmāntīnī*** | the settled *Machmās, Machmāntis* (1 Sam 13:2, 14:5) with *-īnus* (as *Cahathīnī*); 1573 *Machmantini* |
| *Netophænses* 2:22 (r1) | נְטֹפָה | ***Netōphænsēs*** | the settled *Netōphātīta*, *Nethōphātēnsis* (*ō*), *-ēnsēs* as *Bēthēlēnsēs* (2:28) |
| *Anathotenses, Berothenses, Sebaimenses* 2:23–57 (r1) | עֲנָתוֹת; בְּאֵרוֹת; הַצְּבָיִים | ***Anāthōtēnsēs, Bērōthēnsēs, Sebāimēnsēs***; ***Cephīrānī*** 2:25 | the settled *Anāthōth-*, *Bērōthēnsis*, *Caphīra*; *Sebāim-* the qamets |
| *Jerechone* 2:34, *Berzelai, Berzelais* 2:61 (r1) | יְרֵחוֹ; בַרְזִלַּי | ***Jerēchōne***; *Berzelai(s)* kept unmarked | Castellio's other forms beside the settled *Hierichūs* and *Berzellæus*, kept (Not proposed); *Jerēchōne* on the Hebrew (tsere, holem); Barzillai has no long vowel |
| *Elamo* 2:7, 2:31, 8:7, 10:2, 10:26 (r1) | עֵילָם | ***Elamō*** | the settled *Elamus* (Gen 10:22) unmarked though the Hebrew has tsere-yod and qamets (settled first); the ablative's *-ō* |
| *Asapho* 2:41, 3:10 (r1) | אָסָף | ***Āsāphō*** | the settled *Āsāphī*, 2 Chronicles' *Āsāphō* |
| *Mithridātem* 1:8, *Mithridātēs* 4:7 (r1, r2) | מִתְרְדָת | **confirmed** | Gaffiot *Mithridātēs* |
| *Sasbasari, Sasbasar* 1:8, 1:11, 5:14, 5:16 (r1, r2) | שֵׁשְׁבַּצַּר · Σασαβασάρ | kept unmarked | Castellio's first *a* stands for the tsere (not marked), the rest patah |
| *Jesua, Jesuæ* (r1, r2) | יֵשׁוּעַ | ***Jēsūa*** (nominative ×5), ***Jēsūā*** (ablative ×3), ***Jēsūæ*** ×2 | *Jēsū-* as the settled *Jēsūs* (the same Hebrew name) and 2 Chronicles' *Jēsūa* |
| *Josedeci* 3:2, 3:8, 5:2, 10:18 (r1, r2) | יוֹצָדָק · Ἰωσεδέκ | ***Jōsedecī*** | holem and ω; Castellio's *e* for the qamets unmarked |
| *Cadmiele, Cadmiel* 2:40, 3:9; *Henadabo* 3:9 (r1) | קַדְמִיאֵל; חֵנָדָד · Ἠναδάδ | ***Cadmīēle, Cadmīēl, Hēnādābō*** | Hebrew (and η); Castellio's *b* for the last *d* kept |
| *Odaviæ* 2:40 | הוֹדַוְיָה · Ὠδουΐα | ***Ōdaviæ*** | holem, ω |
| *Esarhaddonis* 4:2 (r2) | אֵסַר חַדֹּן | ***Ēsarhaddōnis*** | the settled *Ēsaraddōn* (2 Kgs 19:37, the same king), Castellio's *rh* kept |
| *Assuērī* 4:6 (r2) | אֲחַשְׁוֵרוֹשׁ | **confirmed** | Gaffiot *Assŭērus* |
| *Bislamus, Tabeel* 4:7 (r2) | בִּשְׁלָם; טָבְאֵל · Ταβεήλ | ***Bislāmus, Tābeēl*** | Hebrew |
| *Rehumus, -o, -um* 2:2, 4:8–23 (r2) | רְחוּם | ***Rehūm-*** ×5 | shureq |
| *Samsais, Samsai, Samsaim* 4:8–23 (r2) | שִׁמְשַׁי | kept unmarked | no long vowel |
| 4:9's peoples (r2) | Aramaic דִּינָיֵא, אֲפַרְסַתְכָיֵא, טַרְפְּלָיֵא, אֲפָרְסָיֵא, אַרְכְּוָיֵא, שׁוּשַׁנְכָיֵא, דֶּהָיֵא | ***Dīnæī, Apharsathacæī, Tharphelæī, Aphārsæī, Arcavæī, Sūsanechæī, Deanī***; 5:6, 6:6 ***Apharsechæī*** | **the nominative plural's *-ī*** the preview left short (as its own *Babylōniī* beside them); *Dī-, -phār-* Hebrew, *Sū-* as Gaffiot *Sūsa*; *Elamitæ* as settled (Acts 2:9) |
| *Asenaphar* 4:10 (r2) | אָסְנַפַּר | kept unmarked | the first vowel a qamets-hatuf (closed, unstressed: KJV Asnapper) |
| *Haggæo* 5:1, 6:14; *Zacharīā, Addōnis* (r2) | חַגַּי; עִדּוֹא | ***Haggæō***; the others **confirmed** | the ablative absolute's *-ō*; *Zacharīā* (Gaffiot *Zachărīās*, the settled Luke 1:13), *Addōnis* the settled (1 Kgs 4:14, the same Latin name) |
| *Salathiēlis, Zorobabel-* (r2) | | **confirmed** | the settled Luke 3:27, Matt 1:12–13 |
| *Thathanais, -ai; Stharbozanais, -ai* 5:3–6:13 (r2) | תַּתְּנַי; שְׁתַר בּוֹזְנַי | *Thathanai(s)* kept; ***Stharbōzanai(s)*** ×4 | holem in Shethar-bozenai; Tattenai has no long vowel |
| *Ecbatanīs* 6:2 (r2) | אַחְמְתָא | **confirmed** | Gaffiot *Ecbătăna, ōrum* |
| *Adaris* 6:15 (r2) | אֲדָר | ***Adāris*** | qamets; as the settled *Adār* (Josh 15:3, the same Latin name) |
| 7:1–5's genealogy (r2) | | ***Achitōbum, Marajōthum, Abīsūam***; *Sarajam, Āzariam, Helciam, Sellumum, Sadōcum, Amariam, Zarajam, Ozim, Boccim, Phīneem, Eleāzarum, Aharōnem* kept | the settled *Achitōbī*, *Sarajam*, *Āzariam*, *Helciam*, *Sellumus*, *Sadōcum*, *Phīneem*, *Eleāzarum*; *Ozim*, *Boccim* unmarked as the settled *Boccis* (Num 34:22, the same Hebrew בֻּקִּי); *Marajōthum* (holem, Μαρεώθ), *Abīsūam* (hireq-yod, shureq) Hebrew |
| *Esdrās, Esdræ, Esdram, Esdra* (r2) | עֶזְרָא | ***Esdrā*** 7:25; the rest **confirmed** | Gaffiot *Esdrās, æ*; the vocative of a name in *-ās* is *-ā*, as the settled *Ēlīā* (1 Kgs 19:9, 19:13) and *Jūdā* (Luke 22:48, Gen 49:8) |
| *Artaxerxēs, -is, -ī, -em, -e* (r2) | | **confirmed** | Gaffiot *Artaxerxēs, is*; the ablative *Artaxerxe* (7:1, 8:1) short |
| *Mēdiā* 6:2 (r2's row) | מָדַי | **confirmed** | Gaffiot *Mēdĭa*; the settled 2 Kgs 17:6 *Mediā* is a slip (Noticed) |
| *Eddonem, Eddoni* 8:17 (r3) | אִדּוֹ | ***Eddōnem, Eddōnī*** | holem; *-dō-* as the settled *Addōnis*; Castellio's *E* kept |
| *Moholi* 8:18 (r3) | מַחְלִי · Μοολί | kept unmarked | the settled *Moholis* (Num 3:20) unmarked |
| *Merārī, Nāthanem, Nāthan, Zābūdus, Daniēl, Ūris, Jōhannēs, Jōhannis* (r3) | | **confirmed** | the settled *Merārī*, *Nāthan-*, *Zābūdus* (1 Kgs 4:5, the same Latin name), *Daniēle* (Gaffiot *Dănĭēl*), *Ūris*, *Jōhann-* |
| *Tēlemus* 10:24 (r3) | טֶלֶם | ***Telemus*** | segol, segol; the settled *Telem* (Josh 15:24) unmarked; the preview's *ē* came from no source of the name |
| *Nēbōne* 2:29, 10:43 (r3) | נְבוֹ · Ναβού | ***Nebōne*** | sheva, holem (Gaffiot *Nebō*); the preview's *ē* is the verb *nēbō* |
| *Uel* 10:34 (r3's fix) | אוּאֵל · Οὐήλ | ***Ūēl*** | the preview still reads the word *Vel*; shureq, tsere, η |
| *Adna* 10:30 (r3's row) | עַדְנָא | **confirmed** | nominative, the final qamets the ending |
| 2 Chronicles' families in Ezra | | ***Jōzābādus*** ×3, ***Zābādus*** ×3, ***Jehīēl*** ×3, ***Jehīēlis*** ×2, ***Jahazīēlis, Jejēl, Jeremōthus*** ×2, ***Mosollām-*** ×3, ***Secheniās*** ×2, ***Zabadiās*** ×2, ***Amariās, Mattaniās*** ×5, *Semejās, Semejam* kept | 2 Chronicles' rows (the settled *Jōzābādō* for Jozabad); 2 Chronicles' *Samariam* (Shemariah) followed for ***Samariās*** 10:32, 10:41, not the city's *Samarīa* |

## Hard calls (for Nathan)

1. **The ablative *-ā* on the list's names** (36 rows, the readers' main question): marked everywhere, as 2 Kings and
   2 Chronicles mark it (above). The settled OT has six unmarked ones, all slips beside marked forms in the same verse
   or chapter (Noticed); if Nathan wants them made one, Apply lines can follow.
2. **10:28 *Benai* → *Bebai*** (draft fix 1): recommended. If kept as Castellio's: drop the fix and the 10:28 row
   (*Benai* then has no long vowel to mark, the preview's *Benai* stands).
3. **10:22 *Elionais* → *Elioenais*** (draft fix 2): recommended, but Nathan's call. If kept: drop the fix and the
   10:22 row, and write *Eliōnais* (holem) in its place.
4. **Marked on the Hebrew alone** (154 rows; no settled form, Gaffiot or Greek long vowel, as 2 Kings' call 4, which
   Nathan kept, and 2 Chronicles' call 5): most of the list's names (*Ādīne, Adōnīcāmō, Ātēre, Belsāne, Hāgābō,
   Hānāne, Hārimō, Lōdādīde, Pharōsō, Phashūre, Rehūm-, Tabbāōthō* …), the Levites and laymen of ch. 10 (*Cēlajās,
   Calīta, Bēdiās, Mallūchus, Merēmōt-, Eliāsīb-, Zebīna* …) and the Persian officials (*Bislāmus, Tābeēl,
   Stharbōzanai(s)*). Many have the Greek's ω/η too (*Adōnīcāmō* Ἀδωνικάμ, *Tabbāōthō* Ταβαώθ, *Talmōne* Τελμών,
   *Phādōne* Φαδών, *Darcōne* Δαρκών, *Necōdā* Νεκωδά, *Ōnōne* Ὠνώ, *Ōdaviæ* Ὠδουΐα, *Nōadiās* Νωαδία, *Jōrā* Ἰωρά,
   *Hēnādābō* Ἠναδάδ, *Merēmōthō* Μεριμώθ, *Tābeēl* Ταβεήλ, *Arīēlem* Ἀριήλ, *Ūēl* Οὐήλ). If Hebrew-only marks are
   dropped, these rows go (the endings' *-ā, -ō, -ī* in the same rows stay).
5. **The preview's ligature *œ* for two vowels**: *Eliœnais* (Elioenai: holem, tsere), *Zathœ* 8:5 (the Greek Ζαθόης:
   ό, η), *Cerœ* 2:44 (Keros, קֵרֹס: tsere, holem; 1738 and 1573 *Ceroe*): the orthography's *oe → œ* reached names
   where *o* and *e* are separate vowels. Rows write them apart (***Eliōēnais, Zathoē, Cērōe***), as the settled
   *Jōēl, Dōēgus, Arōēr, Gelbōe* (as 2 Chronicles' *Adōraemam* for *æ*). If the rule keeps applying to them after
   the rows, the same word-scope exception as 2 Chronicles' call 1 (*obedi*) would be needed; check the preview after
   merging.
6. **2:59 *Thēlharsa* nominative**: *Ā Thelmela autem profectī, Thelharsa, Cherubus, Addan et Emmer, nōn potuēre …*:
   *Cherubus* is a nominative, so the four are read as the subjects (people), only *Thelmela* as the place left
   (***Thēlmelā***, ablative). The Hebrew has five places; if Nathan reads *Thelharsa* as a second place after *Ā*, it
   takes *-ā* (*Thēlharsā*).
7. **Kept spellings** (Not proposed, above): *Zathu/Zattu, Hasumo/Hasomo, Beguai/Begui, Bennois/Bennuis,
   Samajas/Semejās, Phahatmoab-/Phahathmoab-, Meremotho/Meremotus*, and *Jerechone, Berzelai, Basaleel, Anathotenses,
   Esarhaddonis* beside the settled forms. Say if any should be made one.

## The rest (checked, kept)

| Person / place / people | Preview | Settled |
|---|---|---|
| Kings and empires | *Cȳrus, -ī, -ō; Dārīus, -ī, -ō, -um; Artaxerx-; Assuērī; Nabūchodonosor, -ōrī; Persārum; Babylōn-, Babylōni-, Babylōnic-; Assyriæ; Chaldæōrum; Mēdiā; Ecbatanīs; Syriā, Syriæ, Syriam, Syriacō* | Gaffiot *Cȳrus, Dārīus, Artaxerxēs, Assŭērus, Ecbătăna, Mēdĭa*; the settled *Nabūchodonosor, Babylōn-, Assyriæ* |
| Judah, Israel and Jerusalem | *Jūdæ-, Jūdā, Jūdās, Isrāēl-, Isrāēlīt-, Isrāēlītic-, Hierosolym-, Hierosolymītān-, Benjāmīn, Benjamīt-, Benjamīticārum, Samarīæ, Samarīam, Bēthlehemō, Cariathjārīmō, Harāmā, Gabā, Bēthēlēnsēs, Hajēnsēs, Libanō, Sīdōniīs, Tyriīs, Jopicum, Chananæ-* | the same (r1, r2's capitals) |
| Priests and Levites | *Aharōnem, Eleāzar-, Phīne-, Gērsōmus, Lēv-, Lēvīt-, Merārī, Āzariam, Helciam, Sadōcum, Sarajam, Ūrīæ, Godoliās, Banajas, Semeis, Asaēlis, Thecuæ, Jonathān-* | the same |
| The laymen of ch. 8 and 10 | *Jōābō, Abdiās, Athaliæ, Ēsajās, Ēsajam, Michaēlis, Zacharī-, Jōhann-, Elīphelethus, Zābūdus, Eliezer-, Nāthan-, Ēlīās, Ozīās, Ismaēl, Nathanaēl, Sellumus, Ūris, Eleāzarus, Amrāmus, Bānis, Sarāis, Jōsēphus, Jōēl, Manasses, Simeōn, Hanānis, Mathathiās* | the same (*Sarāis* the settled Latin name of Sarai, Gen 11:30, here Sharai שָׁרָי; *Ūris*, *Zābūdus*, *Jōēl* likewise) |
| Moses, David, Solomon | *Mōsis, Mōsaicā, Dāvīde, Solomōnis, Solomōniīs* | the same |
| The nations of 9:1 | *Chananæōrum, Hettæōrum, Pherezæōrum, Jebūsæōrum, Ammonītārum, Mōabītārum, Ægyptiōrum, Amorræōrum* | the same |
| Unmarked by the Hebrew (no long vowel, or Castellio's vowel not the Hebrew's) | *Beguai, Begui, Samlai, Gahare, Dalajæ, Zarahiæ, Hasabiam, Amariam, Zarajam, Ebedus, Baani, Hattus, Abdis, Maadais, Mattenais, Jaasaus, Machnadebais, Zabbais, Athlais, Mattatta, Jaddaus, Sebethai, Samsai(s,m), Thathanai(s), Asenaphar, Sasbasar(i), Bennois, Berzelai(s), Moholi, Ozim, Boccim, Zorobabel-* | *Hattus* (חַטּוּשׁ shureq) left: the *-us* may be the Latin ending; *Jaasaus* follows the Kethiv (unpointed) |

## Noticed, not changed

- **Settled 2 Kgs 17:6 *in Mediā*** against Gaffiot *Mēdĭa*, the settled *Mēdicæ* (2 Kgs 18:11), *Mēdī* (Acts 2:9) and
  this book's *Mēdiā* (6:2, r2's row): a slip of 2 Kings' (the common *mediā* "middle"). For Nathan's hand, if wanted
  (checked to occur once):
  **Apply:** `2Kgs.17.6` la: `in Mediā apud` → `in Mēdiā apud`
- **Settled first-declension ablatives left short** beside marked ones: Num 26:23 *ā Phuva* (beside *ā Thōlā*), 26:38
  *ā Bela*, 26:44 *ā Imma* (beside *ā Berīā*); Gen 36:10, 36:12, 36:16 *ex Ada* (beside *ex Basemathā* 36:10). Found by
  the script over the settled OT; every other name after *ā/ab/ex/cum/dē* in a settled OT book has *-ā* (2 Kings 42,
  1 Kings 36, 1 Samuel 30, Joshua 53 …), *cum* + nominative aside.
- **Settled *Sarāis*** (Gen 11:30 …, Sarai שָׂרַי): the long mark on the second *a* (the patah), none on the first
  (the qamets): Genesis was settled before decision 52; left, and 10:40's Sharai keeps the same Latin name's form.
- **1573 at 10:37** reads *Mattenias* (MDZ OCR, canvas 311; the page not looked at) where 1738 prints *Mattenais*
  (מַתְּנַי, as 10:33 *Mattenai*): if the OCR is right, 1738 corrected 1573; nothing to change in the draft.
- The preview's names taken for common words (each fixed by a row): *Accubō* (the verb *accubō*, 2:42, 2:45),
  *Nēbōne* (*nēbō*), *Vel* (*vel*, 10:34), *Tōbīæ* (W against Gaffiot *Tobĭās*), *Tēlemus*; *Ārā* (the altar) came out
  right.

## Report

- **Rows**: 268 in `names-forms.tsv` (*Jēsūa* 5, *Elamō* 5, *Mattaniās* 5, *Jōsedecī* 4, *Hārimō* 4, *Maasejās* 4, the
  rest one to three each); 1 overrides a merged row (r1's *Nasīa*), 267 replace preview forms. Two rows assume the
  draft fixes (10:22, 10:28).
- **Draft fixes proposed** (2, 2 Apply lines): *Benai → Bebai* (10:28), *Elionais → Elioenais* (10:22).
- **For Nathan**: calls 1 (the ablative *-ā*), 2 (*Bebai*), 3 (*Elioenais*), 4 (Hebrew-only marks, 154 rows), 5 (*œ*
  split in three names), 6 (2:59 *Thēlharsa*), 7 (kept spellings); Noticed: 2 Kgs 17:6 *Mēdiā* (an Apply line) and six
  settled short ablatives.
