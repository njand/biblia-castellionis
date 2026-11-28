# Ezra 1–10: light notes (Old Testament search)

Built 2026-11-27 in phase 2 of decision 85 (PLAN.md §4), beside `propose`, by the process in `../ot-notes-process.md`
(decisions 1A–4A), as 2 Chronicles' (`../2chr1-36-phase2/notes-a.md`, `notes-b.md`, proposed 2026-11-26), 2 Kings'
(settled 2026-11-23 with one note, 3:27, a construal near the bar) and 1 Kings' (three notes, 2026-11-22), with the bar
as it now stands (Nathan, 2026-11-19: no note for a departure without plot or theological significance, a name, place or
number included; 2026-11-21: a note where the book would contradict itself and the Hebrew does not; `../num-notes.md`
§F: a construal the context sets right is left out). Kind A when the NRSVue and the BSB both leave the Hebrew (or
Aramaic) for an ancient version and Castellio keeps it; kinds B and C where his reading or his text departs from the
Hebrew against the NRSVue, the BSB and the Hebrew agreeing, and nobody calls the passage uncertain. One reader, chapters
1–10 in the KJV's numbering (1738's 8:1–2 are the KJV's 7:27–28). Castellio's 1554 annotations on Ezra and the 1554
text's margins, read on the page in this pass, are in `notes-1554.md`. Names in note text as the preview has them
(`text/draft/EZR.preview.usfm`); the Apply lines are checked against the preview (`python -m pipeline review check
data/review/ezra1-10-phase2/notes.md --to text/draft/EZR.preview.usfm`: the two proposed, `2 ok`; the two "only if
accepted" lines, which the tool does not parse in that form, checked on a scratch copy with them made plain Apply lines:
`4 ok`).

**Sources read:**
- `../ezra-notes-candidates.md` (`python -m pipeline notes Ezra`): Castellio's marks 8:4 (the OCR's place for 8:5's),
  8:5, 8:10; the BSB *against MT* 2:25, 8:5, 8:10, 8:14, 10:38; *with MT* 10:25; *other* 5:4, 6:3; 15 numbers (2:7,
  2:14, 2:31, 2:40, 2:64, 2:69, 3:8, 6:3, 6:4, 6:15, 6:17, 6:22, 7:9, 7:14, 7:22); one short verse (2:50).
- The NRSVue (Bible Gateway, read 2026-11-27) for chapters 1–10 with all its footnotes (not stored): 1:9, 3:1, 3:4,
  3:9, 4:7, 5:1, 5:4, 6:3, 7:12, 7:22 (twice), 8:5, 8:10, 8:21, 8:26, 9:8, 10:6, 10:16, 10:25, 10:38, 10:44; chapter 2
  has cross-references only. The NET (Bible Gateway's notes) for 5:4, 7:12, 9:9 and 10:15. Every verse of 1–10 read in
  the preview against the BSB, and the verses below against the WLC, the Clementine Vulgate, Brenton's LXX and the KJV
  (`sources/parallel/`); the printed text `text/orig/draft/EZR.usfm`; the draft fixes `../ezra1-10-draft-fixes.md`;
  the verse readers' reports `r1.md`–`r3.md` (r1 the numbers of 1:9–11, 2:3–69 and 2:63's footnote; r2 *Chananæa*
  4:10–11, 7:12, 6:3, 4:22, 5:3–5; r3 9:9, 10:28, the numbers of ch. 8, 9:8's footnote) and the names reader's
  `names.md`.
- 1738's 2 footnotes and 2 asterisks, from phase 1 (`data/witnesses/read-1738/Ezra1-10.tsv`,
  `../ezra1-10-transcription.md` § For phase 2).
- The printings: 1738 as printed (`text/orig/draft/EZR.usfm`), **1554** (canvases 259–265, 834–835) on page images read
  here (`notes-1554.md`), **1573** through the MDZ search API and the hOCR of canvas 311 only (no 1573 page image read).

The yield is **2 notes proposed in 10 chapters** (0.2 a chapter), both places where what the Hebrew says happens is
not what the Latin says. **9:9** is in Ezra's prayer of confession: the Hebrew has God not forsaking his people in their
bondage; Castellio has the people not forsaking God, and so the prayer says "we did not forsake our God" one verse
before "we have forsaken your commandments" (9:10, the same verb). **10:15** is near the bar, a construal as 2 Kgs 3:27
was: the four men the Hebrew names as the only opponents of the divorces are in Castellio the officials put in charge
of them. No kind A passes; Castellio's *G. … H.* marks (8:5, 8:10) are readings the modern Bibles print too. Two places
near the bar are recommended left out with Apply lines ready: 7:12 (with 4:10–11), where Castellio's *Chananæa* for the
Aramaic "and now" makes Ezra *eximius Chananæus*, and 5:4, the one kind A by the letter.

## A. Modern Bibles follow the versions (kind A)

None proposed. Where the NRSVue and the BSB both leave the Hebrew:
- **8:5** *Ex Zathoē Secheniās*, **8:10** *Ex Baani Solōmīthus*: both add the family name from the Greek (the NRSVue
  "Gk: Heb lacks *of Zattu*", "Gk: Heb lacks *Bani*"; the BSB "Some LXX manuscripts (see also 1 Esdras 8:32/8:36)").
  So does Castellio, marking both *G. … H.* in 1554 (canvas 263, zoom `sources/mdz-1554/z263-8_5-10.jpg`), 1573 (canvas
  310, search API) and 1738; the marks are out of the draft (`../ezra1-10-draft-fixes.md` §2). He reads as the modern
  Bibles: no note, as at 2 Chr 1:5 and Gen 4:8.
- **2:25** *Ā Cariathjārīmō*: the BSB Kiriath-jearim (LXX, Neh 7:29), the NRSVue the Hebrew's "Kiriatharim": not both,
  and Castellio with the BSB.
- **5:4** (§C item 4): the one place where both leave the Aramaic and Castellio keeps it. Recommended left out.

## B. Castellio's reading departs from the Hebrew (kind B)

**Decision:**

1. **9:9** *Sumus enim servī: cumque in servitūte Deum nostrum nōn relīquerimus: conciliāvit nōbīs rēgum Persārum
   clēmentiam*: "For we are slaves; and since in our servitude **we did not forsake our God**, he won us the favour of
   the kings of Persia." The Hebrew וּבְעַבְדֻתֵנוּ לֹא עֲזָבָנוּ אֱלֹהֵינוּ, "and in our bondage **our God has not forsaken us**"; the BSB
   "our God has not forsaken us in our bondage", the NRSVue the same (no note at 9:9; its note in the chapter is 9:8,
   "Heb *our God*"), the NET the same, the KJV "yet our God hath not forsaken us", the Clementine Vulgate *non
   dereliquit nos Deus noster*, Brenton's LXX οὐκ ἐγκατέλιπεν ἡμᾶς Κύριος ὁ Θεὸς ἡμῶν. Nobody calls the Hebrew uncertain.
   Castellio read the consonants עזבנו as עָזַבְנוּ, "we forsook", with אֱלֹהֵינוּ as its object: the form of 9:10's כִּי עָזַבְנוּ
   מִצְוֺתֶיךָ, "for we have forsaken your commandments", which he renders *posteāquam tua præcepta relīquimus*.
   **Castellio's own, not 1738's**: 1554 *Sumus enim ſerui, cumq; | in ſeruitute Deum noſtrum non reliquerimus,*
   (canvas 264, zoom `sources/mdz-1554/z264-9_8-9.jpg`), 1573 the same (canvas 311, search API; r3), 1738 *quumque …
   reliquerimus:*. No annotation on it (`notes-1554.md` §1).
   **Why it passes the bar**: it is theological, and the book contradicts itself where the Hebrew does not. In the
   Hebrew, Ezra's confession (9:6–15) rests the people's survival on God's faithfulness to the guilty: they are slaves
   "for our iniquities" (9:7), and yet God has not forsaken them. In the Latin the kings' favour is the reward of the
   people's own faithfulness (*cum … nōn relīquerimus*, causal), inside a prayer whose every other verse confesses
   their guilt (9:6 *culpārum nostrārum multitūdō*, 9:7, 9:13 *tanta crīmina*), and one verse before *tua præcepta
   relīquimus*: "we did not forsake our God", then "we have forsaken your commandments", the same verb. A reader with
   any modern Bible meets the opposite subject. Not a construal the context sets right: the context argues against
   Castellio's reading, but the Latin cannot be read the Hebrew's way.
   **Recommendation (Claude): accept.** Words checked with `pipeline latin macron-check` (*Hebraicē* as the settled
   notes have it; the formula of the settled Gen 49:6 and Lev 11:21, *Castelliō … legit*).
   **Apply:** `Ezra.9.9` la: `nōn relīquerimus: conciliāvit` → `nōn relīquerimus\f + \fr 9:9 \ft Hebraicē לֹא עֲזָבָנוּ אֱלֹהֵינוּ, ‘nōn relīquit nōs Deus noster’; Castelliō עָזַבְנוּ, ‘relīquimus’, legit.\f*: conciliāvit`

2. **10:15** *Igitur præfectīs huic negōtiō Jonathāne Asaēlis, et Jaaziā Thecuæ fīliō, adjūtōribus Mosollāmō et
   Sebethai Lēvītā, pāruērunt exsulēs*: "So, with Jonathan son of Asahel and Jahzeiah son of Tikvah **put in charge of
   this business**, and Meshullam and Shabbethai the Levite **as their helpers**, the exiles obeyed." The Hebrew אַךְ
   יוֹנָתָן בֶּן־עֲשָׂהאֵל וְיַחְזְיָה בֶן־תִּקְוָה עָמְדוּ עַל־זֹאת וּמְשֻׁלָּם וְשַׁבְּתַי הַלֵּוִי עֲזָרֻם, "**only** Jonathan … and Jahzeiah … **stood against
   this**, and Meshullam and Shabbethai the Levite supported them"; the BSB "(Only Jonathan … opposed this plan.)", the
   NRSVue "opposed this", no note, the NET "were against this" (its only note: "Heb 'stood'"). Castellio's construal is
   the old one: the KJV "were employed about this matter: and Meshullam and Shabbethai the Levite helped them", the
   Clementine Vulgate *steterunt super hoc … adjuverunt eos*, Brenton's LXX μετʼ ἐμοῦ περὶ τούτου ("with me about this"). **Castellio's own**: 1554 *Igitur præfectis huic negocio
   Ionathane | Aſaelis, & Iaazia Thecuę filio, adiutorib. Mo-* (canvas 264, zoom `sources/mdz-1554/z264-10_15.jpg`),
   1573 the same (canvas 311, search API), 1738 the same.
   **Why it passes the bar (near it)**: it changes what happens. In the Hebrew, as every modern Bible reads it, the
   assembly's decision to send away the foreign wives (10:12–14) meets open opposition from four named men, the one
   dissent the book records; in Castellio the same four are the officials who carry it out, and the decision is
   unanimous. Against it: עָמַד עַל can mean "stand over, be in charge of", the KJV and the Vulgate read it so, and it is
   a construal of a short phrase, not another text; but the modern consensus is unanimous, the NRSVue and the NET call
   nothing uncertain, and *אַךְ*, "only", sets the four against the rest. The same kind as 2 Kgs 3:27 (accepted: a
   construal that changes who does what), not 1 Kgs 8:12 (left out: the sense the same either way).
   **Recommendation (Claude): accept, as near the bar.** Words checked with `pipeline latin macron-check`.
   **Apply:** `Ezra.10.15` la: `et Sabbethai Lēvītā,` → `et Sabbethai Lēvītā\f + \fr 10:15 \ft Hebraicē עָמְדוּ עַל־זֹאת … עֲזָרֻם, ‘huic reī restitērunt … eōsque adjūvērunt’.\f*,`

## C. Places near the bar (recommended left out)

**Decision:**

3. **7:12** *“Artaxerxēs rēx rēgum, Esdræ sacerdōtī lēgis Deī cælestis professōrī eximiō Chananæō.*, with **4:10**
   *reliquīque in Syriā et Chananæā dēgentēs* and **4:11** *hominēs ejus in Syriā et Chananæā servī*: the Aramaic
   וּכְעֶנֶת, "and now" (the letter-writer's "and so forth" before the body of a letter: the KJV "and at such a time", the
   NRSVue "And now", the BSB folding it into "Greetings"), taken by Castellio as a form of Canaan (כְּנַעַן): the province
   Beyond the River becomes *Syria et Chananæa*, and at 7:12 גְּמִיר וּכְעֶנֶת ("perfect, and now"; the NRSVue "Peace. And
   now", note "Syr Vg: Aram *Perfect*"; the NET: the phrase variously read) becomes *eximiō Chananæō*, so that the king
   calls Ezra "an eminent Canaanite". He does not do it at 4:17, where the same phrase is spelled וּכְעֶת (*cēterīs in
   Syriā dēgentibus*). No source has Canaan: the Vulgate *in pace* (4:10), *doctissimo, salutem* (7:12); Brenton's LXX nothing at 4:10–11 and *τετελέσθω λόγος καὶ ἡ ἀπόκρισις* at 7:12.
   **Castellio's own**: 1554 *in Syria & Chananæa degen-|tes. Artaxerxi regi homines eius in Syria & | Chananæa ſerui*
   (canvas 261, zoom `sources/mdz-1554/z261-4_10-11.jpg`) and *profeſſori eximio Cha-|nanæo* (canvas 262, zoom
   `z262-7_12.jpg`), 1573 the same (canvases 308, 309, search API). His annotation on 7:6 (*Acute eruditus*,
   `notes-1554.md` §1) explains *professor* but says nothing of *Chananæus*.
   4:10–11 is a place, dropped by the rule of 2026-11-19. 7:12 is the near one: the epithet is attached to the book's
   hero, an Aaronite (7:1–5) whose mission ends in separating Israel from the peoples whose abominations are the
   Canaanites' (9:1 *Chananæōrum … flāgitia*), so a reader could take it as a contradiction the Aramaic lacks (the rule
   of 2026-11-21). But in Castellio's own usage *Chananæa* here is the name of the province (4:10–11), so *Chananæus*
   reads as "of the province", a title, not a lineage; nothing happens differently, and nothing turns on it.
   **Recommendation (Claude): leave out.** If a note is wanted, it is the first on an Aramaic passage: *Chaldaicē* is
   Castellio's own word for it (his 6:2 annotation, *In Chaldæo est … aliter Chaldaicè*; Morpheus *Chaldaicē*, not in
   Gaffiot), or *Hebraicē* as every settled note has it; Nathan's call.
   **Apply (only if accepted against the recommendation):** `Ezra.7.12` la: `eximiō Chananæō.` → `eximiō Chananæō\f + \fr 7:12 \ft Chaldaicē וּכְעֶנֶת, ‘et nunc’, ut 4:10, 4:11; Castelliō Chananæam intellegit.\f*.`

4. **5:4** *Ad quæ nōs ita respondimus, nōmina indicantēs auctōrum ejus ædificātiōnis*: kind A by the letter. The
   Aramaic אֱדַיִן כְּנֵמָא אֲמַרְנָא לְּהֹם מַן־אִנּוּן שְׁמָהָת גֻּבְרַיָּא, "then **we** said to them thus, what are the names of the men …";
   the NRSVue "They also asked them" (note "Gk Syr: Aram *We*"), the BSB "They also asked" (note "LXX and Syriac; Aramaic
   *Then we told them*"), the NET the same (one Hebrew manuscript, the LXX and the Syriac); the KJV and the Vulgate (*Ad
   quod respondimus eis, quæ essent nomina*) keep the Aramaic's "we". Castellio keeps it too, construed as the Jews'
   answer giving the builders' names. Nothing turns on it: either way Tattenai learns the names, as his letter says
   (5:10 *eōsque dē eōrum nōminibus percontātī sumus*), and the context sets the scene; 1554 (canvas 261, zoom
   `z261-5_3.jpg`: *Ad quæ nos ita reſpõdimus, nomina indican-*) and 1573 (canvas 308) the same.
   **Recommendation (Claude): leave out.**
   **Apply (only if accepted against the recommendation):** `Ezra.5.4` la: `auctōrum ejus ædificātiōnis,` → `auctōrum ejus ædificātiōnis\f + \fr 5:4 \ft Versiōnēs antīquæ habent ‘Tum illī rogāvērunt, quæ nōmina essent virōrum, quī id ædificium exstruerent’.\f*,`

5. **6:3** *ut Hierosolymītānum templum cōnstruerētur, ubi sacrificia fierent, eā amplitūdine*: no words for the
   Aramaic וְאֻשּׁוֹהִי מְסוֹבְלִין (the KJV "and let the foundations thereof be strongly laid", the BSB "and let its foundations
   be firmly laid"). The NRSVue reads it otherwise ("and burnt offerings are brought") and notes "Meaning of Aram
   uncertain": disputed, so no note (`../ot-notes-process.md` §3). 1554 lacks it too (canvas 262, zoom `z262-6_3.jpg`):
   Castellio's own, not 1738's. **Recommendation (Claude): leave out** (no Apply line).

## D. 1738's footnotes (recommended: none printed)

**Decision:**

1738 prints 2 lettered footnotes in Ezra (`%` rows of `data/witnesses/read-1738/Ezra1-10.tsv`). As in Joshua through
2 Chronicles, the edition prints no glosses (brief.md: "No marginal notes or commentary"). **Both are 1554's margins**,
and 1573 has both (`notes-1554.md` §3):

- **2:63** *d) qui ex Dei oraculo (adhibito Aharonis monili, in quo CLARITAS ET INTEGRITAS scriptum erat) sciscitaretur,
  an illi ex sacerdotum genere essent* (on *pontifex clāritātis et integritātis*, Castellio's Urim and Thummim: the high
  priest who would ask the oracle whether they were of priestly descent). Commentary; the Latin's *clāritās et
  integritās* is his settled rendering (1 Sam 14:41's note has *Clāritātem … Integritātem*).
- **9:8** *a) firmitatem et mansionem.* (on *pālum*, the Hebrew's יָתֵד, "a tent peg": "a firm and lasting place").
  Commentary.

None calls for a note. **Recommendation (Claude):** print none.

## E. 1738's asterisks

1738's two asterisks with no footnote in Ezra **each stand at the lemma of one of Castellio's two 1554 annotations**
(canvases 834–835, *IN ESDRAM*; `notes-1554.md` §§1–2), as in Ruth through 2 Chronicles:

- **6:2** (*Ecbatanis \**): the annotation on *Inventusque est Ecbatanīs*, the Aramaic's Achmetha (אַחְמְתָא) as the old Latin
  and Josephus render it, Ecbatana (commentary; the NRSVue and the BSB "Ecbatana" too).
- **7:6** (*acute eruditus, \**): the annotation on *acūtē ērudītus* for the Hebrew's סֹפֵר מָהִיר, "a ready scribe": *celeritas*
  for *acumen*, and ספר as *doctus*, *legisperitus*, *professor*, *scrība* (commentary).

The edition prints no asterisks.

## F. Considered and left out

- **The tool's candidates**, besides the items above: **8:14** *Ūthais et Zābūdus* (the Hebrew's written Zabbud, with the
  KJV; the BSB and the NRSVue Zaccur, the Qere and the versions: a name in a list); **10:38** *Bānis, Bennūis, Semeis*
  (the Hebrew's three names; the BSB and the NRSVue "of the descendants of Binnui: Shimei" from the Greek: names in a
  list); **10:25** *Melchiās* (the Hebrew's Malchijah, with the BSB; the NRSVue Hashabiah, Gk: not both, and a name);
  **2:50** (the short verse: *Asnā, Mūnīmō, Nephūsīmō*, the list's "the descendants of" left out as everywhere in it;
  nothing lost); **6:3**'s BSB note (the Syriac's dimensions; neither modern Bible follows it, and Castellio has the
  Aramaic's 60 by 60).
- **The numbers**: all 15 candidates are the tool's misreadings, and every number in Ezra matches the Hebrew (with r1
  for 1:9–11 and 2:3–69, r3 for 8:3–35): 2:7, 2:31, 2:40 (the Latin's *quatuor* not read as 4); 2:14, 2:64, 2:69 (the
  Hebrew's dual אַלְפַּיִם and its myriads רִבּוֹא counted otherwise: *duo mīllia*, *quadrāgintā duo mīllia trecentī
  sexāgintā*, *ūnum et sexāgintā mīllia* are 2,056, 42,360 and 61,000, as the Hebrew); 3:8 (*secundō … secundō*, the
  ordinals not counted on the Latin side); 6:3, 6:4, 6:15, 6:17, 7:14, 7:22 (Aramaic: the tool reads no Aramaic
  numeral; the Latin's 60, three rows and one, the 3rd of Adar in the 6th year, 100 / 200 / 400 / 12, seven
  counsellors, 100 talents, 100 cors, 100 baths each, are the Aramaic's); 6:22 (*septemdiālia*, seven days in one word);
  7:9 (the arrival on the first of the fifth month is in Castellio's 7:8, *prīmō diē mēnsis quīntī*).
- **The NRSVue alone** (the BSB with the Hebrew, or the note an alternative): 1:9 (*cultrī*, "Meaning of Heb
  uncertain"), 3:1 ("in their towns", Castellio *suīs … in oppidīs*, with it), 3:4 ("Or *Tabernacles*"), 3:9 ("Binnui
  and Hodaviah" for "sons of Judah": Castellio *Jūdā prōgnātī*, the Hebrew's, with the BSB), 4:7 (the Aramaic
  heading), 5:1 (Gk: Castellio *vāte … vāte*, the Aramaic's), 7:22 (measures), 8:21 ("Or *fast*"), 8:26 (the number of
  talents: Castellio *centum talentōrum*, the Hebrew's, with the BSB), 9:8 ("Heb *our God*": Castellio *Deus noster*,
  the Hebrew's), 10:6 ("spent the night", 1 Esdras: Castellio *cubiculum petīvit*, the Hebrew's "went", with the BSB),
  10:16 (Syr "Ezra … selected men": Castellio *dēlēctīque Esdrās sacerdōs, et hominēs … prīmāriī*, the Hebrew's "were
  set apart", where the BSB too has "Ezra the priest selected men" without a note; Ezra presides either way: no plot),
  10:44 ("Meaning of Heb uncertain").
- **His construals the context sets right, or the same sense**: **4:22** *Cavēte, nē istud nōn fīat: nē inde oriātur
  damnum* (the Aramaic's question, "why should damage grow …?", as a purpose clause: the same sense; r2; 1554 the same,
  canvas 261, hOCR); 5:3–5's "we" (below); 8:3 *Ex Sechenia per Pharōsum* and 8:18 *perītum quendam hominem … et
  Sērēbiam* (r3: a family joined, a man made two; names in a list); 2:6 *Jēsūajōābī* and 2:33 *Lōdādīde* (two names as
  one; names); 7:13 *sacerdōtum Lēvītārum* without *et* (r2; 1554's hOCR shows no *&* either: `notes-1554.md` §4).
- **Names**: 10:28 *Benai* (Bebai; 1554, 1573 and 1738 alike: the names reader's call 2, not a note), 10:22 *Elionais*
  (call 3), 2:5 *Ārā* (Arah), the list's spellings: names, dropped.
- **Castellio's marks**: 8:5 and 8:10 only (§A); none other in 1554's hOCR of Ezra.

**For the edition summary (not a note):** one place where 1738's wording is not Castellio's, read on the page in 1554
(`notes-1554.md` §4): **5:3** 1554 *Eo tempore uenerunt ad eos Thatha-|nais … qui ex eis quęſiuerunt* (canvas 261,
zoom `sources/mdz-1554/z261-5_3.jpg`), 1573 *venerunt ad eos* (canvas 308, search API), 1750 *ad eos*
(`../ezra1-10-transcription.md` § For phase 2), the Aramaic אֲתָא עֲלֵיהוֹן, the KJV "came to them", the Vulgate *venit
ad eos*, Brenton's LXX ἐπʼ αὐτούς; **1738 alone *venerunt ad nos***, beside its own *qui ex eis quæsiuerunt* ("came to
us, who asked *them*"): a later editor's smoothing toward 5:4's "we" (1726 not checked), half done. A question for
Nathan, as 2 Chr 6:13 *genibus* and 1 Kgs 3:7 *necdum*: restore *ad eōs* by a draft fix (`Ezra.5.3` la: `venerunt ad
nos Thathanais` → `venerunt ad eos Thathanais`; r2's layout row for 5:3, `data/decisions/Ezra.layout.tsv`, spells *ad
nos* and would need the same change, and its reason "told in the first person" then holds from 5:4 only, as in the
Aramaic), or keep 1738's. Recommended: restore, since the Latin of 1738 contradicts itself in the verse and Castellio
printed *ad eos* in 1554 and 1573 has it. The printed text keeps 1738's *ad nos* either way (decision 58).
