# Nehemiah 1–13: light notes (Old Testament search)

Built 2026-11-27 in phase 2 of decision 85 (PLAN.md §4), beside `propose`, by the process in `../ot-notes-process.md`
(decisions 1A–4A), as Ezra's (`../ezra1-10-phase2/notes.md`) and 2 Chronicles' (`../2chr1-36-phase2/notes-a.md`,
`notes-b.md`), both proposed and not yet decided, 2 Kings' (settled 2026-11-23 with one note, 3:27, a construal near the
bar) and 1 Kings' (three notes, 2026-11-22), with the bar as it now stands (Nathan, 2026-11-19: no note for a departure
without plot or theological significance, a name, place or number included; 2026-11-21: a note where the book would
contradict itself and the Hebrew does not; `../num-notes.md` §F: a construal the context sets right is left out). Kind
A when the NRSVue and the BSB both leave the Hebrew for an ancient version and Castellio keeps it; kinds B and C where
his reading or his text departs from the Hebrew against the NRSVue, the BSB and the Hebrew agreeing, and nobody calls
the passage uncertain. One reader, chapters 1–13 in the KJV's numbering (1738's chapters 2 and 8 begin inside the
KJV's 1:11 and 7:73; the Hebrew's 3:33–38 and 4:1–17 are the KJV's 4:1–23, its 10:1–40 the KJV's 9:38–10:39).
Castellio's 1554 annotations on Nehemiah and the 1554 text's margins, read on the page in this pass, are in
`notes-1554.md`. Names in note text as the preview has them (`text/draft/NEH.preview.usfm`); the Apply lines are checked
against the preview (`python -m pipeline review check data/review/neh1-13-phase2/notes.md --to
text/draft/NEH.preview.usfm`: the one proposed, `1 ok`; the three "only if accepted" lines, which the tool does not
parse in that form, checked on a scratch copy with them made plain Apply lines: `4 ok`).

**Sources read:**
- `../neh-notes-candidates.md` (`python -m pipeline notes Neh`): the BSB *against MT* 3:18, 9:17, 9:22, 11:14, 12:4,
  12:14; *with MT* 3:15; *other* 12:15; 15 numbers (3:1, 7:11, 7:12, 7:19, 7:23, 7:34, 7:43, 7:66, 7:71, 7:72, 8:18,
  10:32, 11:17, 11:18, 13:20); no short verse; no *G. … H.* mark (the tool reads *G.* only; Castellio's *L. … H.* at 9:7
  came from phase 1).
- The NRSVue (Bible Gateway, read 2026-11-27) for chapters 1–13 with all its footnotes (not stored): 2:10, 2:19 ("Heb
  *servant*"), 3:2, 3:5, 3:7 ("Meaning of Heb uncertain"), 3:9, 3:12, 3:14–17, 3:18 (twice: "Gk Syr: Heb *Bavvai*"),
  3:19, 3:26 (Cn), 3:31, 4:1, 4:2 (uncertain), 4:5 (uncertain), 4:7, 4:12 (twice: "Cn: Heb *you return*"; "Compare Gk Syr:
  Meaning of Heb uncertain"), 4:13 (uncertain), 4:23 ("Cn: Heb *each his weapon the water*"), 6:2, 6:6, 6:16, 7:3, 7:68
  ("Gk and margins of some Heb mss: MT lacks"), 7:69, 8:14–17 ("Or *tabernacles*"), 8:18 ("Heb *he*"), 9:1, 9:6 ("Gk:
  Heb lacks *And Ezra said*"), 9:9, 9:22 (uncertain), 9:38, 10:1, 11:5 (Cn), 11:8 (Gk mss), 12:38 (Cn); its wording of
  1:1, 3:8, 3:20, 4:2, 4:12–13, 4:21–23, 5:14, 6:9, 7:43, 7:63–70, 8:10, 8:15, 9:5–7, 9:17, 9:22, 10:26, 10:31–32,
  10:38, 11:14, 11:17, 12:36, 12:39, 13:24, 13:28 taken down. The NET was not read. Every verse of 1–13 read in the
  1738 text against the BSB, and the verses below against the WLC, the Clementine Vulgate, Brenton's LXX (2 Esdras
  11–23 in `sources/parallel/lxx/Ezra.tsv`: Brenton's Nehemiah is there, numbered as the Hebrew) and the KJV
  (`sources/parallel/`); the printed text `text/orig/draft/NEH.usfm`; the draft fixes `../neh1-13-draft-fixes.md`; the
  verse readers' reports `r1.md`–`r4.md` (r1 1:1, 3:8, 3:13, 3:20 and 3:7's footnote; r2 6:9, 4:2, 4:4, 4:13, 7:19,
  7:43; r3 9:7, 9:17, 9:22, 8:10, 8:18; r4 10:26, 11:8, 11:14, 12:36, 12:39, 13:24, 13:28). The names reader's
  `names.md` was not yet written (its `names-forms.tsv` seen).
- 1738's 9 footnotes and its asterisk, from phase 1 (`data/witnesses/read-1738/Neh1-13.tsv`,
  `../neh1-13-transcription.md` § For phase 2).
- The printings: 1738 as printed (`text/orig/draft/NEH.usfm`), **1554** (canvases 265–273, 835) on page images read
  here (`notes-1554.md`), **1573** through the MDZ search API and the hOCR of canvas 745 only (no 1573 page image read).

The yield is **1 note proposed in 13 chapters** (0.08 a chapter), and that one is not a departure of Castellio's but of
the edition's: **1:1**, the Hebrew's superscription "The words of Nehemiah son of Hacaliah", which Castellio printed as
the book's heading in 1554 (*Nehemiæ Hachaliæ filij historia*) and 1738 keeps in its chapter summary, both of which the
edition drops (decision 50). Without it nothing in chapters 1–7 names the first-person narrator, and if the book is
titled *Esdræ Liber Secundus* (`../neh1-13-transcription.md` point 3) after Ezra's own first-person memoir (Ezra
7:27–9:15), the reader takes the "I" for Ezra. No kind A passes; Castellio's two 1554 annotations (4:12, 4:23) correct
the Hebrew where the NRSVue corrects it the same way by conjecture, and his *L. inquit Esdrās, H.* (9:7) is the
Greek's "And Ezra said", which the NRSVue prints too. Three places near the bar are recommended left out with Apply
lines ready: 6:9 (Nehemiah's prayer "strengthen my hands" read as narrative, with the Greek and the Vulgate), 10:32
(a quarter-shekel for the Hebrew's third) and 9:17 (the one kind A by the letter). For the edition summary: one place
where 1738's wording is not Castellio's (7:43 *ex Cadmiele*, 1554 and 1573 *&*).

## A. Modern Bibles follow the versions (kind A)

None proposed. Where the NRSVue, the BSB or both leave the Hebrew:
- **9:7** *“Tū Jōva Deus es,” inquit Esdrās, “quī Abrāmum ēlēgistī*: Castellio's *L. inquit Esdras, H.* (1554, canvas
  269, crop `sources/mdz-1554/z269-9_7.jpg`; 1573, canvas 316, search API; 1738; the mark dropped by the draft fixes §2,
  the words kept, and made the prayer's speech tag by r3). Not in the Hebrew, the BSB, the KJV or the Clementine
  Vulgate (*Tu ipse, Domine Deus, qui elegisti Abram*). Brenton's LXX has it one verse earlier, at the start of the
  prayer (2 Esdras 19:6 Καὶ εἶπεν Ἔσδρας, σὺ εἶ αὐτὸς Κύριος μόνος), and **the NRSVue prints it there**: "And Ezra said,
  'You are the Lord, you alone …'" (9:6, "Gk: Heb lacks *And Ezra said*"). So Castellio reads as one modern Bible: the
  prayer is Ezra's. The difference of a verse (in Castellio the Levites still speak 9:6's doxology, which his 1738 verse
  division gives to them, and Ezra begins at "You are the LORD, the God who chose Abram") changes nothing. His mark is
  *L.*, a Latin text, not *G.*; which Latin he followed was not found (the Clementine lacks it). The BSB keeps the
  Hebrew, so no consensus either way: **no note**, as Ezra 8:5 and 8:10.
- **4:12** *in quibus nōbīs accolēbant* and **4:23** *suum quisque tēlum dextrā tenentēs*: Castellio's two 1554
  annotations, each correcting the Hebrew (4:12 "you return" made third person, with the old Latin; 4:23 "the water"
  read "the right hand", מים as ימין). **The NRSVue makes both corrections**, by conjecture ("From all the places where
  they live they will come up against us", "Cn: Heb *you return*"; "each kept his weapon in his right hand", "Cn: Heb
  *each his weapon the water*"), and calls 4:12 uncertain besides; the BSB keeps the Hebrew both times. No note
  (`notes-1554.md` §1).
- **9:22** *Sēhōnis Hesebōniī rēgis … terrās*: "the land of Sihon king of Heshbon", as the BSB (one Hebrew manuscript and
  the LXX; most manuscripts "the land of Sihon and the land of the king of Heshbon") and the NRSVue ("the land of King
  Sihon of Heshbon"; its note on the verse, "Meaning of Heb uncertain", is on "every corner"). Castellio reads as both.
- **7:68** *equī septingentī trīgintā sex: mūlī ducentī quadrāgintā quīnque*: the horses and mules, which the Masoretic
  text lacks (the WLC has no such verse); the NRSVue ("Gk and margins of some Heb mss: MT lacks") and the BSB print
  them, and so does Castellio.
- **12:38** *Alter ordo sinistrorsus ībat*: "to the left", the NRSVue's conjecture ("Cn: Heb *opposite*") and the BSB's
  wording ("proceeded to the left"): Castellio reads as both.
- **11:14** *Gedolimi fīliō*: the BSB and the NRSVue "Zabdiel son of Haggedolim", as Castellio (the KJV "the son of one of
  the great men"). The BSB's own note there is on "his associates" (Hebrew "their"), where Castellio has the Hebrew's
  *eōrum cognātī*: nothing turns on it.
- **3:18** *Bavais Henadadī fīlius*: the Hebrew's Bavvai, where the NRSVue ("Gk Syr: Heb *Bavvai*") and the BSB read
  Binnui: both leave the Hebrew and Castellio keeps it, but a name in a list, dropped by the rule of 2026-11-19.
- **9:17** (§C item 4): the one place where both leave the Hebrew for a version in a passage that matters, and Castellio
  keeps it. Recommended left out.

## B. Castellio's text departs from the Hebrew (kind C)

**Decision:**

1. **1:1** *Annō vīcēsimō, mēnse Casleu, cum ego in arce Sūsīs essem:* the book begins with the date. The Hebrew begins
   דִּבְרֵי נְחֶמְיָה בֶּן־חֲכַלְיָה, "The words of Nehemiah son of Hacaliah"; the BSB "These are the words of Nehemiah son of
   Hacaliah:", the NRSVue "The words of Nehemiah son of Hacaliah." (no note), the KJV the same, the Clementine Vulgate
   *Verba Nehemiæ filii Helchiæ*, Brenton's LXX ΛΟΓΟΙ Νεεμία υἱοῦ Χελκία. **Castellio did not leave the words out**: 1554
   prints them as the chapter's heading under *CAPVT I.*, ***Nehemiæ Hachaliæ filij historia.*** (canvas 265, hOCR;
   `notes-1554.md` §4), and 1738 keeps them in its summary of chapter 1 (*Nehemiæ Hachaliæ filii historia, luctus,
   precatioque ad Iouam*, the 1738 OCR, `sources/archive/1738/text.txt`); 1738's book title is *ESDRAE LIBER II.* The
   edition prints neither heading nor summary (decision 50, 2026-11-12), so in its text the words are gone, the first
   time a book's opening clause is lost that way (r1 noted it).
   **Why it passes the bar (near it)**: it changes who does everything in the book. Nehemiah is a first-person memoir;
   the Hebrew names its "I" in its first words. Without them, nothing in chapters 1–7 of the edition names the narrator:
   he is the king's cupbearer (1:11), then governor (5:14 *mihi mandāta Jūdææ prætūra est*); 7:65's footnote *Is erat
   Nehemias* is not printed; the first name is 8:9 *Nehemiās, quī idem est Athersātha*, in the third person, and 10:1
   *Nehemiās Atersātha Hachaliæ fīlius*. With the title the transcription recommends, *Esdræ Liber Secundus* (point 3,
   not yet decided), the book follows Ezra 7:27–9:15, where Ezra speaks in the first person, and a reader takes the "I"
   of *Esdræ II* 1:1 for Ezra, until 8:9 sets Ezra and Nehemiah side by side. Every modern Bible names Nehemiah in
   verse 1. Against it: it is the edition's omission, not Castellio's (he printed the words, as a heading), and with the
   title *Nehemias* the reader loses only the father's name (given at 10:1). Not a name in a list: the name of the
   speaker of the whole book (the rule of 2026-11-21, a name that changes who did what).
   **Recommendation (Claude): accept**, the more so if the title is *Esdræ Liber Secundus*; if the title stays
   *Nehemias*, Nathan's call (the note then only restores the Hebrew's first words). The alternative is to print 1554's
   heading *Nehemiæ Hachaliæ fīliī historia* above chapter 1 (an `\s` or `\d` line, which no settled book has), against
   decision 50's reasoning. Words checked with `pipeline latin macron-check` (*Hebraicē* as the settled notes; *Nehemiæ*,
   *Hachaliæ* as the preview has them, not yet marked by the names reader).
   **Apply:** `Neh.1.1` la: `Annō vīcēsimō, mēnse` → `Annō vīcēsimō\f + \fr 1:1 \ft Hebraicē liber incipit דִּבְרֵי נְחֶמְיָה בֶּן־חֲכַלְיָה, ‘Verba Nehemiæ Hachaliæ fīliī’; Castelliō ea prō titulō posuit.\f*, mēnse`

## C. Places near the bar (recommended left out)

**Decision:**

2. **6:9** *Omnēs enim terrēbant nōs, eō cōnsiliō, ut omitterētur ā nōbīs opus, neque efficerētur. Itaque cōnfirmāvī
   ipse mē.*: "So I strengthened myself." The Hebrew וְעַתָּה חַזֵּק אֶת־יָדָי, "But now, strengthen my hands", pointed as an
   imperative, one of Nehemiah's short prayers; the NRSVue "But now, strengthen my hands." (no note), the BSB "But now,
   my God, strengthen my hands.", the KJV "Now therefore, O God, strengthen my hands." Castellio reads it as narrative
   with the old versions: the Clementine Vulgate *quam ob causam magis confortavi manus meas*, Brenton's LXX καὶ νῦν
   ἐκραταίωσα τὰς χεῖράς μου (the consonants חזק allow an infinitive standing for a finite verb). **Castellio's own**:
   1554 *[con]firmaui ipſe me* (canvas 268, hOCR); 1738 the same (r2).
   Near the bar: one of the book's prayers becomes Nehemiah's own resolve, and with it a little of what the book says of
   his dependence on God. But nothing happens differently (he goes on with the work either way, 6:10–15), the book's
   other prayers stand (4:4–5, 5:19, 6:14, 13:14, 13:22, 13:29, 13:31), and the reading is the Greek's and the
   Vulgate's, so not one the context contradicts.
   **Recommendation (Claude): leave out.**
   **Apply (only if accepted against the recommendation):** `Neh.6.9` la: `Itaque cōnfirmāvī ipse mē.` → `Itaque cōnfirmāvī ipse mē\f + \fr 6:9 \ft Hebraicē וְעַתָּה חַזֵּק אֶת־יָדָי, ‘nunc autem cōnfirmā manūs meās’.\f*.`

3. **10:32** *Hīs quoque nōs imperātīs subjēcimus, ut nōbīs singulī siclī quadrantēs quotannīs imperārentur ad templī Deī
   nostrī mūnia*: "a quarter of a shekel each, yearly". The Hebrew שְׁלִשִׁית הַשֶּׁקֶל, "a third of a shekel"; the BSB "a third
   of a shekel", the NRSVue "one-third of a shekel" (no note), the KJV "the third part of a shekel", the Clementine
   Vulgate *tertiam partem sicli*, Brenton's LXX τρίτον τοῦ διδράχμου. Castellio knows *quadrāns* as the quarter (his 1 Sam
   9:8 *quadrāns siclī argenteī* for רֶבַע שֶׁקֶל; Exod 30:13 *siclī sacrī sēmissem*). **Castellio's own**: 1554 *ſinguli
   ſicli quadran[tes]* (canvas 271, hOCR), 1573 *ſinguli ſicli quadrantes* (canvas 317, search API), 1738 the same. No
   annotation explains it.
   Near the bar: it is what the covenant binds the people to pay (the rule's "what a law requires"), and the one fixed
   sum in the pledge. But it is an amount, the kind of departure dropped on 2026-11-19 (a number, a material: 1 Kgs
   10:27's gold for silver was left out); the duty itself (a yearly levy for the temple's service, 10:32–33) is the
   same, and nothing in the book turns on the fraction.
   **Recommendation (Claude): leave out.**
   **Apply (only if accepted against the recommendation):** `Neh.10.32` la: `siclī quadrantēs quotannīs` → `siclī quadrantēs\f + \fr 10:32 \ft Hebraicē שְׁלִשִׁית הַשֶּׁקֶל, ‘tertiam partem siclī’.\f* quotannīs`

4. **9:17** *ducem sibi ad suum repetendum cultum contumāciter creāverint*: kind A by the letter. The Hebrew וַיִּתְּנוּ־רֹאשׁ
   לָשׁוּב לְעַבְדֻתָם בְּמִרְיָם, "and appointed a leader to return to their bondage **in their rebellion**"; the BSB "to return
   them to their bondage **in Egypt**" (note "LXX and a few Hebrew manuscripts; MT *to return them to their bondage in
   their rebellion*"), the NRSVue "to return to their slavery in Egypt" (no footnote seen on Bible Gateway; its
   cross-reference Num 14:4), the KJV "in their rebellion"; the Clementine Vulgate *ut reverterentur ad servitutem suam
   quasi per contentionem*, Brenton's LXX ἐν Αἰγύπτῳ. Castellio keeps the Hebrew's "rebellion" (*contumāciter*) and takes
   עֲבֹדָה as "worship" (*ad suum repetendum cultum*, "to go back to their own worship"), not "bondage". **Castellio's own**:
   1554 *[du]cem ſibi ad ſuum repetendũ cultum contuma[citer]* (canvas 270, hOCR), 1573 the same (canvas 316, search
   API).
   Nothing turns on "in Egypt": either way the leader is to take them back to Egypt (Num 14:4, which the prayer
   recalls), and the prayer's point, that God did not forsake them, stands. *Cultum* for "bondage" is a construal the
   next verse (9:18's calf) makes natural.
   **Recommendation (Claude): leave out.**
   **Apply (only if accepted against the recommendation):** `Neh.9.17` la: `repetendum cultum contumāciter creāverint:` → `repetendum cultum contumāciter creāverint\f + \fr 9:17 \ft Versiōnēs antīquæ habent ‘ad suam in Ægyptō servitūtem repetendam’.\f*:`

5. **7:19** *Ā Beguai duo mīllia sescentī septem*: 2,607, where the Hebrew of Nehemiah has 2,067 (אַלְפַּיִם שִׁשִּׁים וְשִׁבְעָה;
   the BSB, the NRSVue, the KJV, the Vulgate *duo millia sexaginta septem* and the LXX the same) and Ezra 2:14 has 2,056.
   **Castellio's own**: 1554 *A Be-|guai duo millia ſexcenti ſeptẽ.* (canvas 268, crop `sources/mdz-1554/z268-7_19.jpg`),
   1573 the same (canvas 315, search API), 1738 and 1750 the same. His 1554 annotation on 4:12 says he saw that
   Nehemiah 7 and Ezra 2 often differ in numbers and names and left them so (`notes-1554.md` §1). A number in a list,
   dropped by the rule of 2026-11-19; the total (7:66, 42,360) is the Hebrew's, and the Hebrew's own lists already
   disagree with Ezra's, so the edition contradicts itself no more than the Hebrew does. Every other number in the book
   matches the Hebrew (§F). **Recommendation (Claude): leave out** (no Apply line).

## D. 1738's footnotes (recommended: none printed)

**Decision:**

1738 prints 9 lettered footnotes in Nehemiah (`%` rows of `data/witnesses/read-1738/Neh1-13.tsv`). As in Joshua through
Ezra, the edition prints no glosses (brief.md: "No marginal notes or commentary"). **All nine are 1554's margins**, at
the same words (`notes-1554.md` §3; 1738 adds the verse numbers to the two cross-references):

- **1:1** *b) scilicet regni Artaxerxis.* (on *ANNO*): the twentieth year of Artaxerxes' reign (2:1 says so).
- **3:7** *c) vsque ad eum locum, secundum quem solium prætoris erat.* (on *ūsque ad solium prætōris Syriæ*; r1: the
  mark not placed on the page): commentary on a phrase the NRSVue calls uncertain.
- **4:12** *d) sæpe.* (on *deciēs*): "ten times" means "often". Commentary.
- **5:14** *e) collato a populo cellæ nomine, vt solebat prætoribus conferri.* (on *victū prætōriō*): the governor's
  food allowance, levied from the people. Commentary.
- **7:63** *f) Galaadita factus fuerat.* (on *in illōrum nōmen concesserat*): he had taken the Gileadite's name.
  Commentary.
- **7:65** *g) Is erat Nehemias, vt sequenti capite declaratur.* (on *Atersāthā*): the Tirshatha is Nehemiah, as 8:9
  says. Commentary (but see §B item 1: it is the source's one naming of the narrator before 8:9).
- **8:15** *h) hæc extra vrbem fieri iusserat Deus, Sed hic metuebantur hostes.* (on *umbrācula*): the booths, built in
  the city for fear of enemies. Commentary (r3).
- **10:31** *i) vide Deuteron, 15, 1.* (on *dēbitum*) and **10:38** *k) vide Numer. 18, 8. et infra.* (on *Pontifex*):
  cross-references.

None calls for a note. **Recommendation (Claude):** print none.

## E. 1738's asterisk

1738's one asterisk with no footnote in Nehemiah, **4:12** (*accolebant, \**), **stands at the lemma of the first of
Castellio's two 1554 annotations** (canvas 835, *IN NEHEMIAM*; `notes-1554.md` §§1–2), as in Ruth through Ezra: the
Hebrew's second person ("you return") made third, with the old Latin, a correction the NRSVue makes too (§A). The second
annotation's lemma, **4:23** *suum quisque tēlum dextrā tenentēs* ("right hand" for the Hebrew's "water", the NRSVue's
conjecture too), has no asterisk in 1738 (Ezra's two annotations had one each). The edition prints no
asterisks.

## F. Considered and left out

- **The tool's candidates**, besides the items above: **12:4** *Genthon* (Ginnethon, with the BSB; the written Hebrew
  Ginnethoi), **12:14** *Secheniæ* (Shecaniah, the variant the BSB names), **12:15** *Merajōthī* (Meraioth, the Hebrew's,
  as the BSB), **3:15** *Sellum* (the Hebrew's Shallun, as the BSB): names in lists.
- **The numbers**: of the 15 candidates only 7:19 (§C item 5) is a real difference; the rest are the tool's misreadings:
  7:11, 7:66, 7:71, 7:72 (the dual אַלְפַּיִם and the myriads רִבּוֹא counted otherwise: 2,818, 42,360, 20,000 and 2,200,
  20,000, 2,000 and 67, as the Hebrew); 7:12, 7:23, 7:34, 7:43, 11:18 (*quatuor* not read as 4: 1,254, 324, 1,254, 74,
  284); 3:1 (*turrim centēnāriam*, the Tower of the Hundred, the Hebrew's article not counted); 8:18 (*septemdiālī
  fēstō*, seven days in one word); 10:32 (*quadrantēs* not read as a fraction: §C item 3); 11:17 (*secundæ … dignitātis*,
  an ordinal); 13:20 (*semel atque iterum*, "once or twice"). Every number of 7:7–72, 11:6–19 and 12 checked against the
  BSB's figures by script: only 7:19 differs.
- **Omissions against the Hebrew** (1738, 1750 and 1554 alike; from the transcription and r2, r4): **10:26** *Achiās,
  Anān* (the Hebrew's Ahijah, Hanan, Anan: one name lost; 1554 *Achias, Ana[n]*, canvas 270, hOCR), **12:36** no
  *Gilalai* (1554 *Malalai, Maai*, canvas 272, hOCR), **13:28** no "the Horonite" (Sanballat is *Hōrōnius* at 2:10 and
  2:19; 1554 the same, canvas 273, hOCR): names and an epithet, dropped. **4:13** has no gap: *in fossīs* renders
  בצחחיים (the KJV "on the higher places", the NRSVue "in open places" with "Meaning of Heb uncertain").
- **The NRSVue alone** (the BSB with the Hebrew, or the note an alternative): 2:10, 2:19 ("Heb *servant*": Castellio
  *servus Ammonīta*, the Hebrew's), 3:7, 4:2, 4:5, 4:13 (uncertain), 3:26 (Cn "were living": Castellio *Ōphel
  incolentēs*), 6:2 ("Or *Chephirim*": *in pāgīs*), 6:6 (Gashmu: *Gesemus/Gosemus*), 8:18 ("Heb *he*": the reading
  passive, *liber … recitārētur*, r3), 11:5 (Cn Shilonite), 11:8 (Gk mss "his brothers": Castellio the Hebrew's names,
  *Gabbaisallais* as one word, r4), 9:6 (§A).
- **His construals the context sets right, or the same sense**: **3:20** *ad montem* for הֶחֱרָה "earnestly" (read as
  הָהָרָה, with the Vulgate's *in monte*; the NRSVue has no word for it at all; a place, r1); **3:8** *Ananīās Haracaimi
  fīlius* (the perfumers as a family name; a name, r1); **3:8** *ad dīrutum mūrum* for "the Broad Wall" (a place);
  **4:2** *idne permittētur eīs, ut sacrificent? ut aliquandō perficiant?* (the NRSVue "Meaning of Heb uncertain"; r2);
  **4:4** *ut captīvī in aliquā regiōne sint contemtuī* (the same curse; r2); **6:10** *quæ domus erat sēmōta ab aliīs*
  (the Hebrew's "who was shut in" said of the house, not of Shemaiah); **6:19** Nehemiah's words reported to Tobiah made
  the report that Tobiah sent letters (a construal; nothing turns on it); **9:3** *quater in diē … quater* ("four times
  a day" for "a quarter of the day"); **11:14** *Gedolimi* (§A); **12:39** *turrim Meam* (the Tower of the Hundred as
  a name, beside 3:1's *centēnāriam*; a place, r4); **13:24** *eōrumque nātōs Semiazōticē loquentēs* (the children speaking
  "half-Ashdodite" for "half of their children spoke Ashdodite": a construal, and the word Castellio's transparent
  coinage beside *Jūdaicē*, 1554 *ſemiazotice*, canvas 273; r4); 8:10 *in Jōvānā lætitiā* (r3).
- **Castellio's marks**: 9:7 only (§A); none other in 1554's hOCR of Nehemiah.

**For the edition summary (not a note):**

- **7:43, 1738's wording not Castellio's** (`notes-1554.md` §4): 1554 *Leuitæ Ieſua & [Cad]miele prognati ex natis
  Odauiæ* (canvas 268, crop `sources/mdz-1554/z268-7_43.jpg`), 1573 *Leuitę Ieſua & Cadmiele prognati* (canvas 315,
  search API), 1750 *et* (`../neh1-13-transcription.md` § For phase 2), Ezra 2:40 *Jēsūā et Cadmīēle*; the Hebrew
  לְקַדְמִיאֵל, the KJV "of Kadmiel"; **1738 alone *Iesua ex Cadmiele*** (leaf 545, read in phase 1), which makes
  Jeshua a descendant of Kadmiel. Presumably a compositor's misreading of *&* (1726 not checked). A question for
  Nathan, as Ezra 5:3 *ad eōs*: restore *et* by a draft fix (`Neh.7.43` la: `Jesua ex Cadmiele prognati` → `Jesua et
  Cadmiele prognati`, against the draft's spelling; r2's forms rows for 7:43, `r2-forms.tsv`, need no change beyond the
  reason's *Jēsūā ex Cadmīēle*), or keep 1738's. Recommended: restore, since Castellio printed *&* in 1554 and 1573
  has it. The printed text keeps 1738's *ex* either way (decision 58).
- **The title and 1:1** (§B item 1): the note's need depends on the title the transcription summary asks about
  (point 3).
