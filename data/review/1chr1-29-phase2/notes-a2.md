# 1 Chronicles 1–12: light notes under decision 88, reader A2

Built 2026-11-28 in phase 2 of decision 85 (PLAN.md §4), a second reading of `notes-a.md` (2026-11-27: no note
proposed in chapters 1–12) **under the bar Nathan set on 2026-11-27** (decision 88, `../ot-notes-process.md` §2). Chapters
13–29 are reader B's (`notes-b.md`). Names in note text are the preview's current forms, after the unification passes
(`unify1–3.md`, `screen1–3.md`; `text/draft/1CH.preview.usfm`), and every Apply line is against the preview.

**The bar** (Nathan, 2026-11-27): "I don't want to leave out any name whatsoever. I just don't want to bother with
truly trivial minor names in lists that don't have anything to do with anything. But if there are obvious
contradictions or it could lead to confusion in any way, please do add a note." So a note:
- where Castellio's text leaves out a name the Hebrew gives, or that the modern Bibles both give where the Hebrew
  itself has lost it (his own examples: 6:28 Joel, 11:40 Gareb);
- where the book contradicts itself, or another book, over who is who;
- where a reader could be confused about who or where.

A name merely spelled Castellio's way, or a minor name in a list given another form, still gets none. I read "who is
who" as covering persons the story knows (Saul's house, David's, the kings, Korah, Zerubbabel, David's heroes) and
not clans and towns, which are the "truly trivial minor names in lists". Two kinds are kept apart below, because
the bar's words could take in either and the edition's notes so far have all been on Castellio's text against the
Hebrew:
- **§B1, Castellio's text against the Hebrew or the modern Bibles' consensus**: a name the Hebrew or both moderns
  give that his text lacks, or that his text gives differently from the Hebrew, so that his book contradicts itself
  or another book. These meet the bar however it is read.
- **§B2, contradictions the Hebrew itself has** (Castellio follows the Hebrew, and so do the NRSVue and the BSB, with
  no note in either): a person who has another father, another name or another deed in another book. They meet the
  bar only if "obvious contradictions" covers the Hebrew's own. **Question 1 for Nathan.**

**Sources read for this pass** (besides `notes-a.md` and `notes-1554-a.md` whole, and the settled notes of 2 Samuel,
1 Kings and 2 Kings, `\f + \fr` in `text/2SA.usfm`, `text/1KI.usfm`, `text/2KI.usfm`, and `notes-b.md` §B for the
form):
- The preview, chapters 1–12, against the BSB (`sources/parallel/bsb/1Chr.tsv`) verse by verse, with a count of the
  names in each verse on both sides to find a name dropped (every verse where the BSB has more read); the WLC, the
  Clementine Vulgate, Brenton's LXX and the KJV (`sources/parallel/`) for each verse below.
- The **NRSVue** on Bible Gateway (read 2026-11-28, not stored) for 1:17, 1:36, 1:39, 2:7, 2:9, 2:13–15, 2:17, 2:24,
  2:42, 2:50, 2:52, 2:54, 3:5, 3:6, 3:8, 3:15, 3:19, 3:22, 4:13–14, 4:23, 4:40–41, 6:22, 6:26–28, 6:33, 6:57,
  6:59–61, 6:66–70, 6:77–81, 7:6, 8:29–34, 9:15, 9:35–40, with their footnotes.
- Castellio's settled text of the other books named in the notes: Gen 10:22–23, 36:11–12; Exod 6:18, 6:21; Josh 7:1,
  21:16–17, 21:23–24, 21:34–35; 1 Sam 8:2, 9:1, 14:51, 16:10–11, 17:12; 2 Sam 2:8, 3:3, 4:4, 9:6, 17:25, 23:8–11,
  23:38; 2 Kgs 23:30–31 (`text/*.usfm`). Ezra and Haggai are cited from the Hebrew only
  (Matt 1:12 settled: *Jōāchin genuit Salathiēlem. Salathiēl Zorobabelem*).
- Words checked with `python -m pipeline latin macron-check --text` (§D).

**The yield**: §B1 eight notes recommended (1:17, 2:24, 2:50, 4:13, 4:41, 6:28, 8:29, 11:40), §B2 eight more if
Nathan's bar covers the Hebrew's own contradictions (2:15, 3:15, 3:19, 6:22, 8:33 twice, 8:34, 11:12). Far above the
0.2–0.4 a chapter of `ot-notes-process.md` §5, as the new bar means.

## B1. Castellio's text against the Hebrew or both moderns

**Decision:** accept all (Nathan, 2026-11-28, "Accept all 22", decision 88)

1. **1:17** *Sēmī fīliī fuērunt Elamus, Assur, Arphaxadus, Lydus, Arāmus, Usus, Hul, Gether et Masechus*: Castellio
   makes Uz, Hul, Gether and Meshech **sons of Shem**, where his own Gen 10:23 makes them sons of Aram (*Arāmus fīliōs
   habuit Usum, Hulem, Getherem et Massum*). The Hebrew (WLC) has the same bare list as Castellio (and the KJV, the
   Vulgate *Filii Sem: Ælam … et Aram, et Hus, et Hul, et Gether, et Mosoch*); the NRSVue "and Aram. The sons of Aram:
   Uz, Hul, Gether, and Meshech" (note "Cn: Heb omits *and Aram. The sons of*"), the BSB the same (note "One Hebrew
   manuscript and some LXX manuscripts (see also Genesis 10:23); most Hebrew manuscripts do not include *The sons of
   Aram*"). Both moderns supply the words, and the book contradicts Genesis over whose sons these are. 1554 as 1738
   (`notes-1554-a.md` §4). `notes-a.md` §F left it out as a list of names; under decision 88 a contradiction with
   another book over who is who. **Recommendation (Claude): accept.**
   **Apply:** `1Chr.1.17` la: `Arāmus, Usus,` → `Arāmus,\f + \fr 1:17 \ft Hebraicē nōn est ‘Arāmī fīliī’; Usus, Hul, Gether et Masechus Arāmī fīliī sunt (Gen. 10:23).\f* Usus,`

2. **2:24** *Post Hesrōnis obitum Cālēbus cum Ephrāthā congressus est*: Castellio drops the **place Caleb-ephrathah**,
   where Hezron died, and has Caleb go in to Ephrathah. The Hebrew וְאַחַר מוֹת־חֶצְרוֹן בְּכָלֵב אֶפְרָתָה, "after the death of Hezron
   in Caleb-ephrathah"; the NRSVue "After the death of Hezron in Caleb-ephrathah, Abijah wife of Hezron bore him Ashhur"
   (no note), the BSB "After Hezron died in Caleb-ephrathah" (note: "Or *… Caleb had relations with Ephrathah …*; see
   also LXX"), the KJV "in Caleb-ephratah". Castellio follows the LXX (*ἦλθε Χαλὲβ εἰς Ἐφραθά*) and the Vulgate (*ingressus
   est Caleb ad Ephratha*), and says so in 1554 (*Et hic eosdem secutus sum interpretes*; 1738's asterisk, row 150;
   `notes-1554-a.md` §1). Evidence and the printings (1554, 1573, 1738 alike) in `notes-a.md` §C item 2, where it was
   left out as genealogy without plot. Under decision 88: a name (a place) the Hebrew gives that his text lacks, kind
   C (the Hebrew, the NRSVue and the BSB agree against him). **Recommendation (Claude): accept.**
   **Apply:** `1Chr.2.24` la: `Cālēbus cum Ephrāthā congressus est.` → `Cālēbus cum Ephrāthā congressus est.\f + \fr 2:24 \ft Hebraicē וְאַחַר מוֹת־חֶצְרוֹן בְּכָלֵב אֶפְרָתָה, ‘post mortem Hesrōnis in Cālēb Ephrāthā’; Castelliō Septuāgintā sequitur, ut Vulgāta.\f*`

3. **2:50** *Hōs fīliōs habuit Cālēbus Hūris fīlius, Ephrāthæ prīmōgenitus*: "Caleb **son of Hur**", where 2:19 (*dūxit
   Cālēbus Ephrātham, ex quā sustulit Hūrem*) and 4:4 (*Hūre … Ephrāthæ prīmōgenitō*) make Hur Caleb's son. The Hebrew
   בְּנֵי כָלֵב בֶּן־חוּר בְּכוֹר אֶפְרָתָה reads as Castellio (the KJV "the sons of Caleb the son of Hur"); the LXX *Οὗτοι ἦσαν υἱοὶ Χαλέβ· υἱοὶ Ὢρ
   πρωτοτόκου Ἐφραθά* and the Vulgate *filii Hur primogeniti Ephratha* read "sons of Hur"; so the NRSVue "These were the
   descendants of Caleb. The sons of Hur the firstborn of Ephrathah" (no footnote on the page) and the BSB the same
   (note "LXX and Vulgate; Hebrew *son*"). **Kind A**, and Castellio's book contradicts itself over who is whose son.
   `notes-a.md` §C item 5 left it out because the Hebrew contradicts itself too; under decision 88 an obvious
   contradiction that both moderns remove. 1554 as 1738. **Recommendation (Claude): accept.**
   **Apply:** `1Chr.2.50` la: `Cālēbus Hūris fīlius,` → `Cālēbus Hūris fīlius,\f + \fr 2:50 \ft Hebraicē בֶּן־חוּר, ‘Hūris fīlius’; Septuāgintā et Vulgāta ‘fīliī Hūris’, nam Hūr Cālēbī fīlius est (2:19).\f*`

4. **4:13** *Cenezī fīliī fuērunt Othonīēl et Saraiās. Othonīēlis Hathathus*: the next verse begins *Meōnōthais genuit
   Ophram*, with **Meonothai** never introduced. The Hebrew (WLC) וּבְנֵי עָתְנִיאֵל חֲתַת, "the sons of Othniel: Hathath", as
   Castellio and the KJV; the Vulgate *Porro filii Othoniel, Hathath, et Maonathi*; the NRSVue "Hathath and Meonothai"
   (note "Gk Vg: Heb lacks *and Meonothai*"), the BSB the same (against MT, `../1chr-notes-candidates.md`). Brenton's
   LXX has *Ἀθάθ* alone. **Kind A**: a name the Hebrew has lost and both moderns give, Nathan's own case. **Recommendation
   (Claude): accept.**
   **Apply:** `1Chr.4.13` la: `Othonīēlis Hathathus.` → `Othonīēlis Hathathus.\f + \fr 4:13 \ft Versiōnēs antīquæ addunt ‘et Meōnōthais’ (4:14); Hebraicē nōn est.\f*`

5. **4:41** *illōrumque tabernācula, et quæ exstābant ædificia, funditus ēvertērunt*: the Simeonites under Hezekiah
   destroy "their tents and the buildings that were there", where the Hebrew names a **people, the Meunim**: וַיַּכּוּ
   אֶת־אָהֳלֵיהֶם וְאֶת־המעינים אֲשֶׁר נִמְצְאוּ־שָׁמָּה (ketiv המעינים, qere הַמְּעוּנִים, the people of 2 Chr 26:7). The NRSVue "attacked their tents and
   the Meunim who were found there" (no note), the BSB "They attacked the Hamites and Meunites there in their
   dwellings"; Brenton's LXX *καὶ τοὺς Μιναίους*. Castellio construes it as dwellings, with the Vulgate (*et habitatores qui
   inventi fuerant ibi*) and the KJV ("the habitations that were found there"). Not a list: a people the story says
   were destroyed, named by the Hebrew (as read) and both moderns. Kind C by the test (the Hebrew, the NRSVue and the
   BSB together), though the ketiv leaves room for his reading, which is why the note names the Vulgate. 1554 and 1573
   not checked for this verse. **Recommendation (Claude): accept**, the weakest of §B1.
   **Apply:** `1Chr.4.41` la: `et quæ exstābant ædificia,` → `et quæ exstābant ædificia,\f + \fr 4:41 \ft Hebraicē הַמְּעוּנִים, populī nōmen, ut Septuāgintā Μιναίους; Castelliō ‘habitācula’ intellegit, ut Vulgāta.\f*`

6. **6:28** *Samuēlis fīliī fuērunt, prīmus Vasnis et Ābīās*: **Joel**, Samuel's firstborn, is missing, and *Vasnis*
   (וַשְׁנִי, "and the second") stands in his place, where Castellio's own 6:33 has *Hēmān cantor, Jōēlis fīlius, Samuēlis
   nepōs* and his 1 Sam 8:2 *quōrum grandiōrī Jōēl, alterī Ābīās nōmen erat*. Kind A (the NRSVue "Joel his firstborn,
   the second Abijah", notes "Gk Syr: Heb lacks *Joel*" and "Lucianic Syr: Heb *Vashni, and Abijah*"; the BSB "Joel his
   firstborn and Abijah his second son", with its note). Evidence and the printings in `notes-a.md` §C item 1 (1554,
   1573, 1738 alike; the Vulgate *primogenitus Vasseni, et Abia*, the KJV "the firstborn Vashni"). Nathan's own example
   for decision 88. The wording is new: notes-a's draft said the Hebrew "can be read" as *secundus*; this one says what
   the versions read. **Recommendation (Claude): accept.**
   **Apply:** `1Chr.6.28` la: `prīmus Vasnis et Ābīās.` → `prīmus Vasnis\f + \fr 6:28 \ft Hebraicē Jōēlis nōmen dēest, et וַשְׁנִי, ‘et secundus’, nōmen vidētur; versiōnēs antīquæ habent ‘prīmus Jōēl, secundus Ābīās’, ut 6:33 et Sam. I 8:2.\f* et Ābīās.`

7. **8:29** *Gabaōnem autem incoluērunt Abīgabaōn, quī uxōrem habuit nōmine Maacham*: Castellio makes "the father of
   Gibeon" a name, **Abigabaon**, where 9:35, the same family in the same words, has *Gabaōnītārum pater Jechīēl, quī
   uxōrem habuit nōmine Maacham*: one man under two names in his book. The Hebrew אֲבִי גִבְעוֹן, "the father of Gibeon", with
   no name here (9:35 adds יעואל); the Vulgate *Abigabaon* as Castellio, the KJV "the father of Gibeon"; the NRSVue
   "Jeiel the father of Gibeon" (note "Heb lacks *Jeiel*"), the BSB the same (note "Some LXX manuscripts (see also
   1 Chronicles 9:35)"). Kind A, and the book is confusing over who; `notes-a.md` §F left it out as a list name.
   **Recommendation (Claude): accept.**
   **Apply:** `1Chr.8.29` la: `Abīgabaōn,` → `Abīgabaōn,\f + \fr 8:29 \ft Hebraicē אֲבִי גִבְעוֹן, ‘pater Gabaōnis’, nōmine omissō; is est Jechīēl (9:35).\f*`

8. **11:40** *Īra Jethrius,*: Castellio lists one Ithrite where the Hebrew has two, עִירָא הַיִּתְרִי גָּרֵב הַיִּתְרִי, "Ira the Ithrite,
   **Gareb the Ithrite**"; every witness has Gareb (the NRSVue, the BSB, the KJV, the Vulgate *Ira Jethræus, Gareb
   Jethræus*, Brenton's LXX *Γαβὴρ ὁ Ἰεθρὶ*), and so does Castellio's settled 2 Sam 23:38 (*Īra Jethrius, Garebus
   Jethrius*). The omission is Castellio's (1554 and 1573 lack him too: `notes-a.md` §C item 3), so the words stay and
   the note names it. Nathan's own example for decision 88. The preview now reads *Jethrius* (unified), so the note
   gives 2 Samuel's *Garebus Jethrius*. **Recommendation (Claude): accept.**
   **Apply:** `1Chr.11.40` la: `Īra Jethrius,` → `Īra Jethrius,\f + \fr 11:40 \ft Hebraicē sequitur גָּרֵב הַיִּתְרִי, ‘Garebus Jethrius’ (Sam. II 23:38), quem Castelliō omittit.\f*`

## B2. Contradictions the Hebrew itself has (if the bar covers them: question 1)

In each, Castellio translates the Hebrew as it stands, the NRSVue does the same without a footnote (read on
the page for each verse 2026-11-28; 11:12 in `notes-a.md`'s reading, which lists no footnote there) and the BSB
without a note naming a version (`../1chr-notes-candidates.md`), and the contradiction is with another passage of his own Bible. A note here
explains, it does not report a departure; the edition has none of this kind yet. I kept to persons the story knows
(the rule of the header); the clans and towns are in §C.

**Decision:** accept all (Nathan, 2026-11-28, "Accept all 22", decision 88)

1. **2:15** *sextum Asomum, septimum Dāvīdem*: David **the seventh** son of Jesse, where Castellio's 1 Sam 16:10–11 has
   seven sons brought before Samuel and David the youngest left out (*addūxit Īsæus … septem fīliōs suōs … restāre nātū
   minimum*) and 1 Sam 17:12 *quī Īsæus octō fīliōs habēbat*. The Hebrew דָּוִיד הַשְּׁבִעִי, the Vulgate, the LXX, the KJV, the
   NRSVue ("David the seventh") and the BSB alike. **Recommendation (Claude): accept, if question 1 is yes.**
   **Apply:** `1Chr.2.15` la: `septimum Dāvīdem.` → `septimum Dāvīdem.\f + \fr 2:15 \ft Sīc Hebraicē; Sam. I 16:10–11 et 17:12 Īsæus octō fīliōs habet.\f*`

2. **3:15** *Jōsīæ fīliī fuēre, prīmus Jōhannēs: alter Jōācimus: tertius Sedecīās: quārtus Sellumus*: **Shallum** is the
   king Castellio's 2 Kgs 23:30–31 calls *Jōāchazus*, who reigned three months after Josiah (Jer 22:11 names him
   Shallum son of Josiah, "who reigned instead of Josiah his father"). The Hebrew, the versions, the NRSVue and the BSB
   all have Shallum here, without a note. A reader of Kings meets a fourth son he does not know. **Recommendation
   (Claude): accept, if question 1 is yes.**
   **Apply:** `1Chr.3.15` la: `quārtus Sellumus.` → `quārtus Sellumus.\f + \fr 3:15 \ft Sellumus est Jōāchazus (Rēg. II 23:30; Jer. 22:11).\f*`

3. **3:19** *Phadaiæ Zorobabel et Simeis*: **Zerubbabel son of Pedaiah**, where Ezra 3:2, Hag 1:1 and Matt 1:12 make Zerubbabel the son of Shealtiel. The Hebrew וּבְנֵי פְדָיָה זְרֻבָּבֶל, the LXX *Φαδαΐας*,
   the Vulgate *De Phadaia orti sunt Zorobabel*, the KJV, the NRSVue and the BSB alike. **Recommendation (Claude):
   accept, if question 1 is yes.**
   **Apply:** `1Chr.3.19` la: `Phadaiæ Zorobabel et Simeis.` → `Phadaiæ Zorobabel\f + \fr 3:19 \ft Sīc Hebraicē; aliās Zorobabel Salathiēlis fīlius est (Esdr. I 3:2; Hagg. 1:1; Matth. 1:12).\f* et Simeis.`

4. **6:22** *Cahathī autem fīlius fuit Ammīnādābus. Ammīnādābī Cōra*: **Korah son of Amminadab**, where 6:37–38 of
   the same chapter (*Cōræ trinepōtis. Isaāris fīliī*) and Castellio's Exod 6:21 (*Isaāris fīliī fuēre Cōra …*) make him
   the son of Izhar, the rebel of Num 16. The Hebrew, the Vulgate, the KJV, the NRSVue ("Amminadab his son, Korah his
   son") and the BSB alike. **Recommendation (Claude): accept, if question 1 is yes.**
   **Apply:** `1Chr.6.22` la: `fīlius fuit Ammīnādābus.` → `fīlius fuit Ammīnādābus.\f + \fr 6:22 \ft Sīc Hebraicē; Cōra Isaāris fīlius est (6:38; Exod. 6:21).\f*`

5. **8:33** *Nēr genuit Cīm. Cīs Saūlum*: **Ner the father of Kish**, Saul's grandfather, where Castellio's 1 Sam 9:1
   has Kish the son of Abiel (*Cīs, fīlius Abīēlis*) and 1 Sam 14:51 Ner the son of Abiel (*Abnēris pater erat Nēr,
   Abīēlis fīlius*), Kish's brother. Again at 9:39. The Hebrew, the versions, the KJV, the NRSVue and the BSB alike.
   **Recommendation (Claude): accept, if question 1 is yes** (one note, at the first place).
   **Apply:** `1Chr.8.33` la: `Nēr genuit Cīm.` → `Nēr genuit Cīm.\f + \fr 8:33 \ft Sīc Hebraicē, ut 9:39; Sam. I 9:1 et 14:51 Cīs et Nēr Abīēlis fīliī sunt.\f*`

6. **8:33** *Saūlus Jonathānem, Malchīsūam, Abīnādābum et Esbaalem*: **Esh-baal** is the son Castellio's 2 Sam 2:8
   calls *Īsbōsethus*, Saul's heir under Abner (the Hebrew's -bosheth, "shame", for -baal). Again at 9:39. The Hebrew
   אֶשְׁבָּעַל, the Vulgate *Esbaal*, the KJV, the NRSVue ("Esh-baal") and the BSB alike, without a note. A reader of Samuel
   does not know him under this name. **Recommendation (Claude): accept, if question 1 is yes.**
   **Apply:** `1Chr.8.33` la: `Abīnādābum et Esbaalem.` → `Abīnādābum et Esbaalem.\f + \fr 8:33 \ft Esbaal est Īsbōsethus (Sam. II 2:8).\f*`

7. **8:34** *Jonathānī fīlius fuit Merībbaal*: **Merib-baal** is Jonathan's lame son, Castellio's *Mephībōsethus* (2 Sam
   4:4, 9:6). Again at 9:40. The Hebrew מְרִיב בָּעַל, the Vulgate *Meribbaal*, the KJV, the NRSVue ("Merib-baal") and the BSB
   alike. **Recommendation (Claude): accept, if question 1 is yes.**
   **Apply:** `1Chr.8.34` la: `fīlius fuit Merībbaal.` → `fīlius fuit Merībbaal.\f + \fr 8:34 \ft Merībbaal est Mephībōsethus (Sam. II 4:4; 9:6).\f*`

8. **11:12–14** *Secundum hunc fuit Eleāzarus … Hic cum Dāvīde fuit apud Phasdammīmum … cōnstitērunt in quōdam fundō,
   quī ibi hordeō plēnus erat*: the stand in the barley field is given to **Eleazar**, where Castellio's 2 Sam 23:11–12
   gives the stand in the field to **Shammah son of Agee**, the third of the Three, whom Chronicles never names (the
   Hebrew of Chronicles has lost 2 Sam 23:9b–11a, as the two texts show). Castellio saw it: his 1554 annotation on
   *Eleazarus.)* (canvas 834, column 363; 1738's asterisk at 11:12) *Quod hic Eleazaro tribuitur … id 2.Reg.23. Sammæ
   ascribitur, cuius hic nulla fit mentio, cum tamen tres esse præcipui dicantur. Videtur hic locus esse mutilatus*
   (`notes-1554-a.md` §1). The Hebrew, the versions, the KJV, the NRSVue and the BSB as Castellio, with no note. Who did
   what among David's heroes: the plainest case of §B2, and Castellio's own remark. **Recommendation (Claude): accept,
   if question 1 is yes.**
   **Apply:** `1Chr.11.12` la: `Secundum hunc fuit Eleāzarus` → `Secundum hunc fuit Eleāzarus\f + \fr 11:12 \ft Quæ 11:13–14 dē hordeī fundō nārrantur, ea Sam. II 23:11–12 Samma gessit, quī hīc nōn nōminātur; Castelliō locum mutilum esse putat.\f*`

## B3. The Levites' town counts (Nathan, 2026-11-28: one note for the passage)

Added by Claude on Nathan's answer to question 3 (the recommendation, under his standing "everything I didn't comment
on"). Counted in the preview: 6:57–60 name eleven towns (Hebrōn, Lebna, Jattīr, Estemōa, Hōlōn, Dabīr, Āsān, Bēthsemes;
Gaba, Almōn, Anāthōtha) for 6:60's *tredecim*; 6:66–70 name eight for 6:61's *decem*; 6:77–81 ten for 6:63's
*duodecim*. Castellio's Josh 21:16–17 (settled) has *Jōtam* and *Gabaōnem*, which the list here lacks. The Hebrew's
own lists; the BSB supplies the two towns at 6:59–60, the NRSVue does not (§C).

**Decision:** accept all (Nathan, 2026-11-28, question 3 as recommended)

1. **6:60**, one note for 6:60, 6:61 and 6:63. Macrons checked (`latin macron-check`: nothing flagged but *Hebraicē*,
   *Jōsua*, the edition's own forms; *Gabaōnem* quoted from Joshua).
   **Apply:** `1Chr.6.60` la: `summa est tredecim,` → `summa est tredecim,\f + \fr 6:60 \ft Hebraicē ūndecim tantum nōminantur (6:57–60): ‘Jōtam’ et ‘Gabaōnem’ (Jōs. 21:16–17) hīc dēsunt. Item octō prō decem (6:61, 66–70), et decem prō duodecim (6:63, 77–81).\f*`

## C. Considered and left out

**Decision:** reject all (Nathan, 2026-11-28, as recommended)

**Names read as words** (each a name the Hebrew gives, which Castellio construes as a common noun with the Vulgate or
the KJV; a minor person or place in a list, and the sense is given). Left out as the "truly trivial minor names";
Apply lines ready for the two persons, if Nathan reads "any name whatsoever" more strictly (**question 2**):
1. **9:15** *Bacbaccar faber*: the Hebrew וּבַקְבַּקַּר חֶרֶשׁ וְגָלָל, "Bakbakkar, **Heresh**, and Galal" (the KJV, the NRSVue and the BSB
   "Heresh", Brenton's LXX *Ἀρής*); Castellio reads חֶרֶשׁ as "craftsman", with the Vulgate *Bacbacar quoque carpentarius*.
   A Levite in a list.
   **Apply** (only if accepted against the recommendation): `1Chr.9.15` la: `et Bacbaccar faber,` → `et Bacbaccar faber,\f + \fr 9:15 \ft Hebraicē חֶרֶשׁ, nōmen virī; Castelliō ‘faber’ intellegit, ut Vulgāta.\f*`
2. **2:52** *Habuit etiam fīliōs Sōbāl, Cariathjārīmī pater, dīmidiæ Manuhōtæ vātēs*: the Hebrew הָרֹאֶה חֲצִי הַמְּנֻחוֹת, "**Haroeh**,
   half of the Menuhoth" (the KJV, the NRSVue and the BSB "Haroeh"; Brenton *Ἀραὰ*); Castellio reads "the seer", as the
   Vulgate *qui videbat*. A clan name (the same man as 4:2's *Raiās*).
   **Apply** (only if accepted against the recommendation): `1Chr.2.52` la: `dīmidiæ Manuhōtæ vātēs.` → `dīmidiæ Manuhōtæ vātēs.\f + \fr 2:52 \ft Hebraicē הָרֹאֶה, ‘vātēs’, quod versiōnēs recentiōrēs nōmen virī esse putant.\f*`
- **2:54** *ōrnāmenta domūs Jōābī*: the place Atroth-beth-joab (the NRSVue), "Ataroth, the house of Joab" (the KJV);
  Castellio's 1554 annotation says he cannot construe the verse (`notes-1554-a.md` §1). No Apply line.
- **4:23** *habitātōrēs satōrum sēpiumque*: the places Netaim and Gederah (the NRSVue, the BSB; Brenton *Ἀταῒμ καὶ
  Γαδιρὰ*); "among plants and hedges" in the KJV, *in plantationibus et in sepibus* in the Vulgate. No Apply line.
- **4:14** *auctōrem vallis fabrōrum: nam fabrī fuērunt*: Ge-harashim, given by its meaning with the Hebrew's own
  explanation (the NRSVue's note "That is, *valley of artisans*"). Nothing lost.

**Names in Castellio's text that only one modern Bible changes** (not the consensus of the test):
- **6:27** (no *Samuel*): the NRSVue adds "Samuel his son" (note "Gk mss: Heb lacks *Samuel his son*"); the BSB keeps
  the Hebrew ("Elkanah his son", note "some LXX manuscripts include *and Samuel his son*"). Samuel is named in 6:28 and
  his line in 6:33–34, so nobody is lost.
- **1:36** *Cenazus, Thamna et Amālēcus*: Timna among the sons of Eliphaz, where Castellio's Gen 36:12 makes her
  Eliphaz's concubine and Amalek's mother, and 1:39 Lotan's sister. The BSB "and by Timna, Amalek" (LXX); the NRSVue
  keeps the Hebrew's "Kenaz, Timna, and Amalek" with no note. A minor figure; §B2's question would take it in only if
  Nathan wants clans too.
- **8:30** (no *Ner*, which 9:36 has): neither the NRSVue nor the BSB adds him (BSB note only).
- **3:6** *Elīsāmam* (twice in 3:6–8; 2 Sam 5:15 Elishua): the BSB "Elishua", the NRSVue "Elishama". A list.
- **6:59–60, 6:61, 6:63** (the counts of the Levites' towns): 6:60 says *tredecim* with eleven named (Josh 21:16–17,
  Castellio's own, adds *Jōtam* and *Gabaōnem*, which the BSB supplies here and the NRSVue does not); 6:61's ten has
  eight in 6:66–70 (Josh 21:23 *Eltecē, Gebbethōnem* of Dan), 6:63's twelve has ten in 6:77–81 (Josh 21:34–35 four of
  Zebulun for two). The Hebrew's own counts, towns in lists. Left out, though the caller's brief named "counts that
  don't match the names" (**question 3**).

**The Hebrew's own, minor persons or clans** (outside §B2 by the header's rule; listed for question 1):
- **2:7** *Charmis autem Āchar, is quī turbāvit Isrāēlītās*: Achar for Joshua's *Āchān* (Josh 7:1), the Hebrew's pun on
  "trouble"; the verse itself says who he is.
- **2:9** *Calūbaim* (the NRSVue's note "Or *Caleb*"): Caleb son of Hezron, named *Cālēbus* from 2:18.
- **2:17** *ex Jethre Ismaēlītā*: Castellio's 2 Sam 17:25 *Jethris cujusdam Isrāēlītæ*. The Hebrews of the two books
  differ, and a note, if any, belongs at 2 Sam 17:25 (settled, no note).
- **3:1** *Secundus Daniēl ex Abīgaile*: 2 Sam 3:3 *Cheleābus*.
- **7:6** *Benjāmīnis fīliī fuēre trēs, Bela, Becher et Jedīaēl*: 8:1–2 gives five, Gen 46:21 ten; a clan list.
- **11:11** *trecentōs* where 2 Sam 23:8 has *octingentōs*: a number, the Hebrew's.

**Kept from `notes-a.md`** without change: §C item 4 (2:18, the modern Bibles have Castellio's sense), the §F list of
names in another form, the numbers, the construals the context sets right (11:11 and 11:20–21's Three and Thirty,
12:14, 12:33), the Hebrew uncertain, 6:57's cities of refuge (the Hebrew's plural), 10:13 *Apollinis* (his
vocabulary), and §E's asterisks (all at 1554 annotations; 11:12's is now §B2 item 8).

## D. Checks

- Apply lines: all 18 (§B1 8, §B2 8 with two at 8:33, §C 2) checked with `python -m pipeline review apply
  notes-a2.md --all --write --to <scratch copy of the preview>`: **18 ok**, 18 footnotes placed (2026-11-28). Not
  written to the preview. (`notes-a.md`'s *Apply (only if accepted …):* lines do not match `pipeline/review.py`'s
  pattern, which wants `**Apply** (…):`, so they were never checked; the same lines here are rewritten in that form.)
- Macrons: the 18 notes' Latin with `python -m pipeline latin macron-check --text`: nothing flagged but *Hebraicē*
  (as the settled notes), and names in the preview's forms (*Usus*, *Cōra*, *Ābīās*, *Nēr*; *Cālēb* indeclinable in
  the place name *Cālēb Ephrāthā*, as the Hebrew's כָלֵב). Unknown to the sources: names (preview forms; *Garebus* and
  *Īsbōsethus*, *Mephībōsethus*, *Jōāchazus*, *Salathiēlis* from the settled books) and the book abbreviations.
  The Hebrew is the WLC's, without accents. *Hēres* and *Harōē*, first drafted as glosses for 9:15 and 2:52, were
  dropped as coinages; 4:41 quotes the LXX's Μιναίους rather than coin a Latin form.

## Questions for Nathan

1. **§B2**: does decision 88's "obvious contradictions" take in contradictions the Hebrew itself has (David the seventh
   son, Zerubbabel's father, Korah's father, Esh-baal and Merib-baal for Ish-bosheth and Mephibosheth, Shallum for
   Jehoahaz, Eleazar for Shammah), where Castellio follows the Hebrew and the modern Bibles print it without a note? If
   yes, eight notes; and the same question then comes for every book (Samuel and Kings, settled, have such places
   with no note).
2. **Names read as words** (9:15 Heresh, 2:52 Haroeh; 2:54 and 4:23 places): left out as trivial; Apply lines ready for
   the two persons.
3. **The Levites' town counts** (6:60, 6:61, 6:63): left out as the Hebrew's own lists.
4. **Citing another book in a note**: the settled notes cite only the same book (*(23:19)*); these cite *Gen 10:23*,
   *1 Sam 8:2*, *2 Sam 23:38*, *2 Rēg 23:30*, *Exod 6:21*, *Esdr 3:2*, *Agg 1:1*, *Matth 1:12*, *Jer 22:11*, as reader B's
   20:3 line wrote *2 Sam 12:31*. A form for book names in the Latin notes (*1 Sam* or *1 Samuēlis*, *2 Rēg* for
   2 Kings by the edition's *Regum*) is Nathan's to fix once.
