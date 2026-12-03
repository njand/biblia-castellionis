# Psalms: one form per person, place and people (names reader, 2026-12-02)

**Progress:** done, Psalms 1–151 with the titles (verse 0): 75 rows in `names-forms.tsv`, 13 draft fixes proposed, one
capital rule (35 words) for the layout rows.

Job's method (`../job1-42-phase2/names.md`) and decision 88's rules (`../names-2chr-neh-2026-11-28.md`: S the settled
form wins; B the form the book uses most, or the Hebrew's; H a tie, the form nearer the Hebrew; M marks only; J the
identity a judgment; P a slip of 1738's; unified only where the Hebrew is the same and the person or place the same).

**Method.** Every capitalized word of `text/draft/PSA.preview.usfm` (propose's preview; the readers' rows not merged)
not opening a sentence, every capitalized word the settled books do not have, and every lower-case word the settled
books have only capitalized or not at all (2,600 keys, read by eye for names and name-adjectives), each checked
against: the settled forms (`data/gold/`, every settled book, by unmarked key; scripts in the scratch folder
`…/scratchpad/names/`: `inv.py`, `low.py`, `look.py`, `show.py`, `check.py`), Gaffiot and Wiktionary
(`pipeline latin macron`), the Hebrew (WLC vowels: qamets, tsere, holem, shureq, hireq-yod long, decision 52), 1738 as
printed (`text/orig/PSA.usfm`), and 1573 (the cached hOCR `sources/mdz-1573/375–428.hocr`, searched for every name
discussed here). The readers' forms rows were read for names: they did the case endings (*Jōvā* after prepositions,
*Palæstīna* 60:8, 83:7, *Æthiopiā* 87:4, *chananæa* 135:11) and left the stems to this pass; three rows here (*chamēā*
105:23, 105:27, 106:22) supersede r16's *chameā*, which carried the ending only.

**Output**: `names-forms.tsv`, **75 rows**, only where the decided form differs from the preview (all 75 say what they
replace; 70 words unknown to the preview, 5 marked wrongly or not at all). Every row's form, unmarked, spells one word
of its verse in `text/draft/PSA.usfm` (checked by script; the draft writes *ae* for the preview's *æ*), except the
six that assume a draft fix below (**14:7, 20:1, 24:6** fix 3; **60:7** fix 1; **108:7** fix 2; **71:0** fix 5):
**apply those fixes before merging those rows.** Seven rows name what they become if a recommended S fix is accepted
(88:0, 89:0 *Ezrāītæ*; 138:0, 146:0, 148:0 *Haggæī*; 110:4 *Melchisedechī*; 151:0 *Goliathō*), and 106:28 gives way to
one *Baalphegōre* row. Hebrew-only marks (decision 52, as 2 Kings' call 4 and Job's call 4): 7 rows (*Githīth*,
*Gittīth* ×2, *Mūthlabbēn*, *Higājōn*, *Alāmōth*, *Gebālēnsēs*); the others carry a settled stem, mark or ending, or
the Greek's (*Hezechiēlis*, η). No row changes a capital (a forms row cannot): the capitals are below, for the layout
rows. The printed text (`text/orig/PSA.usfm`) keeps 1738's spellings and lower case whatever is decided here.

## The capitals: one rule for the Psalms

1738 prints 35 name-adjectives and names in lower case in the Psalms (the draft keeps them so). **1573 capitalizes
every one of them** that its hOCR shows (*Iordanensi, Tanensi, Chamea* ×2, *Chameis, Hermonius, Basani-, Ophirio,
Sionios, Sionium, Sionius* ×3, *Stygiæ, Arabicum, Ægyptiam, Cilicas, Nephthalenses, Iudæam, Iudæi, Sinaiensis* ×2,
*Cedarianis, Ifraelitica, Ifraeliticas, Ifraeliticam, Chananæam, Chananæa, Dauidicum, Iouanum, Hebræo, Iacobea,
Satan*), so the lower case is 1738's printer's, not Castellio's.

**The settled books** capitalize the same words nearly everywhere: *Isrāēlītic-* 101 times (none lower), *Dāvīdic-*
21, *Jōvān-* 24, *Nephthālēns-* 25, *Chananæ-* 140-odd, *Jūdæ-* 700-odd, *Ægypti-* about 150, *Hebræ-* 38, *Cilic-*, *Jācōbē-*,
*Jōsēphē-*, *Mōabītic-*, *Galaadītic-*, *Bāsānēnse*, *Ophīriēnsis*. The exceptions, all kept from 1738's lower case:
Gen 36:34 *thēmāniā*, Gen 37:28 *madiānītīs*, Exod 31:6 *daniā*, Job 28:16 *ophīreō*, 28:19 *æthiopicus*, 32:2 *rāmiā*
(Job's names reader left them to the layout rows, which kept 1738), Heb 7:11 *lēvīticō*.

**Proposed rule:** capitalize every proper name and every adjective formed from one (gentilic or possessive:
*Isrāēlīticus, Jācōbēus, Sīōnius, Jordānēnsis, Sīnajēnsis, Chamēus, Cēdariānus, Hermōnius, Bāsānicus, Ophīrius,
Arabicus, Tanēnsis, Ægyptius, Chananæus, Jūdæus, Nephthālēnsis, Dāvīdicus, Jōvānus, Hebræus, Cilix, Stygius*), as
1573 and the settled books do; keep lower case the Latin common nouns for the underworld and the winds, as the settled
books have them (*orcus* 18:5, 141:7 etc.; settled 20 lower against 2; *tartara* 9:17, 55:15; *eurus* 48:7, *eurō, austrō*
78:26, as Job's *eurus*), and *phrygiīs* 45:14 (embroidered, as the settled *phrygia, phrygiōnis*, Exod 35:35, 26:1).
*Satan* (109:6) and the cherubim are separate calls (2, 3 below).

**The changes** (one word each; the layout rows' text is the draft's, so *ae*):

| Verse | Draft | Capitalized |
|---|---|---|
| 22:12 | *basanici* | *Basanici* |
| 22:23 | *israelitica* | *Israelitica* |
| 42:6 | *jordanensi* | *Jordanensi* |
| 45:9 | *ophirio* | *Ophirio* |
| 48:7 | *cilicas* | *Cilicas* |
| 68:8 | *sinajensis* | *Sinajensis* |
| 68:17 | *sinajensis* | *Sinajensis* |
| 68:27 | *judaei*, *nephthalenses* (two words) | *Judaei*, *Nephthalenses* |
| 72:15 | *arabicum* | *Arabicum* |
| 78:12 | *tanensi* | *Tanensi* |
| 78:43 | *tanensi* | *Tanensi* |
| 78:51 | *chameis* | *Chameis* |
| 78:55 | *israeliticas* | *Israeliticas* |
| 78:68 | *judaeam* | *Judaeam* |
| 81:5 | *aegyptiam* | *Aegyptiam* |
| 96:0 | *davidicum* | *Davidicum* |
| 98:3 | *israeliticam* | *Israeliticam* |
| 105:11 | *chananaeam* | *Chananaeam* |
| 105:23 | *chamea* | *Chamea* |
| 105:27 | *chamea* | *Chamea* |
| 106:22 | *chamea* | *Chamea* |
| 116:3 | *stygiae* | *Stygiae* |
| 120:5 | *cedarianis* | *Cedarianis* |
| 126:1 | *sionios* | *Sionios* |
| 128:5 | *sionius* | *Sionius* |
| 133:3 | *hermonius* | *Hermonius* |
| 134:3 | *sionius* | *Sionius* |
| 135:4 | *jacobeus* | *Jacobeus* |
| 135:11 | *chananaea* | *Chananaea* |
| 135:21 | *sionius* | *Sionius* |
| 137:3 | *sionium* | *Sionium* |
| 137:4 | *jovanum* | *Jovanum* |
| 151:0 | *hebraeo* | *Hebraeo* |

That is 33 verses, 34 words; with call 2 (*Satan*) 35. **114:1 *Jacobea*** is already capital in the draft (1738
*iacobea*, r17; 1573 *Iacobea*): the rule keeps it. Where a reader's layout row already covers one of these verses,
the merge changes only the word's case in that row.

## Proposed draft fixes

The old words occur once in their verse of `text/draft/PSA.usfm` (checked by script). Fixes 1–3 are 1738's slips
(rule P, 1573 against them); 4 and 7–11 are decision 88's rule S (the same person or place, the same Hebrew, the
settled form); 5, 6 and 12 bring one word to one form inside the Psalms.

**Decision:** (for Nathan)

1. **60:7** *Gaaladus* → *Galaadus*: Gilead (גִּלְעָד). 1738 prints *Gaaladus* only here (the read line, as
   `text/orig/PSA.usfm`); **1573 *Galaadus*** (canvas 394, with its margin *Galaadite*) and at 108:8 (canvas 413);
   108:8 in 1738 *Galaadus*; the settled *Galaādus* (Gen 31:48), *Galaād-*. The *a* and *l* changed places. Recommended.
   **Apply:** `Ps.60.7` la: `Meus est Gaaladus, meus` → `Meus est Galaadus, meus`
2. **108:7** *Sochota* → *Sochotha*: Succoth (סֻכּוֹת). 1738 *Sochota* here, *Sochotha* at 60:6 (the same words);
   **1573 *Sochotha* in both** (canvases 393, 413); the settled *Sochōtha* (2 Chr 4:17), *Sochōthis*. Recommended.
   **Apply:** `Ps.108.7` la: `vallemque Sochota dimetiar` → `vallemque Sochotha dimetiar`
3. **14:7, 20:1, 24:6** *Jacobaei, Jacobaeorum* → *Jacobei, Jacobeorum*: Castellio's adjective of Jacob, which 1738
   prints *-eus* in the other 17 places (*Jacobei* 53:6, the same verse as 14:7; *Jacobeorum* ×8, *Jacobeos* ×4,
   *Jacobeis* ×2, *Jacobea* 114:1, *jacobeus* 135:4). **1573 *Iacobei* (14:7), *Iacobeorum* (20:1, 24:6)** (canvases
   378, 380, 382); the settled *Jācōbēī, Jācōbēōrum* (Deut 32:9, 2 Sam 23:1). Recommended.
   **Apply:** `Ps.14.7` la: `exsultent Jacobaei, laetentur` → `exsultent Jacobei, laetentur`
   **Apply:** `Ps.20.1` la: `nomen Dei Jacobaeorum.` → `nomen Dei Jacobeorum.`
   **Apply:** `Ps.24.6` la: `videlicet Jacobaeorum, qui` → `videlicet Jacobeorum, qui`
4. **83:11** *Salmunam* → *Salmanam*: Zalmunna (צַלְמֻנָּע), the king of Midian with Zebah, the same man as Judg 8:5–21,
   settled *Salmana, Salmanam* (and *Zebam*, which this verse already has as there). Castellio wrote *Salmunam* here
   (1573 the same, canvas 403). Rule S; recommended. No marks either way (qibbuts, patah).
   **Apply:** `Ps.83.11` la: `ut Salmunam omnes` → `ut Salmanam omnes`
5. **71:0** *Ionadabitarum* → *Jonadabitarum*: the *I* is consonantal (Jehonadab), which the edition writes *j*, as
   the settled *Jōnādābus* (2 Kgs 10:15, the same man; 1573 *Ionadabidarum* per r10, 1738 *Ionadabitarum*). Recommended
   (the row assumes it unless the merge folds *i/j*).
   **Apply:** `Ps.71.0` la: `cantio Ionadabitarum, et` → `cantio Jonadabitarum, et`
6. **8:0** *Githith* → *Gittith*: the same Hebrew word (הַגִּתִּית) as 81:0 and 84:0, which Castellio writes *Gittith*
   (1573 *Githith* here, canvas 377, *Gittith* at 81:0, canvas 402: his own variation). Rule B (the book's form, two to
   one, and the Hebrew's doubled *t*). Recommended, lightly; if accepted the 8:0 row becomes *Gittīth*.
   **Apply:** `Ps.8.0` la: `ad Githith cantio` → `ad Gittith cantio`
7. **88:0, 89:0** *Ezrahitae* → *Ezraitae*: the Ezrahite (הָאֶזְרָחִי), Ethan in 89:0 the same man as 1 Kgs 4:31,
   settled *Ēthānem Ezrāītam*; Heman in 88:0 of the same family. Rule S; recommended. Castellio's *h* is the Hebrew's
   *ḥ* (1573 *Ezrahita*, canvas 404); Job's names reader kept Castellio's *h* in *Sūhīta* only because there was no
   settled form of the same person. If accepted, the two rows become *Ezrāītæ*.
   **Apply:** `Ps.88.0` la: `Hemanis Ezrahitae.` → `Hemanis Ezraitae.`
   **Apply:** `Ps.89.0` la: `Ethanis Ezrahitae.` → `Ethanis Ezraitae.`
8. **138:0, 146:0, 148:0** *Aggaei* → *Haggaei*: the prophet Haggai, the settled *Haggæō* (Ezra 5:1, 6:14). The titles
   come from the Greek (*G. … H.*; Ἀγγαίου; 1573 *Aggai*, canvases 421, 424), and decision 46 gives one form per person,
   the Old Testament's, against a Greek one (*Agar → Hagar*). Recommended. If accepted, the rows become *Haggæī*.
   **Apply:** `Ps.138.0` la: `cantio Aggaei et` → `cantio Haggaei et`
   **Apply:** `Ps.146.0` la: `G. Aggaei et` → `G. Haggaei et`
   **Apply:** `Ps.148.0` la: `G. Aggaei et` → `G. Haggaei et`
9. **106:28** *Baale Phegore* → *Baalphegore*: Baal-peor (בַּעַל פְּעוֹר), the settled *cum Baalphegōre* (Num 25:3,
   the same event and construction), *Baalphegōrem* (Deut 4:3). Castellio declines Baal here (1573 *Phegore*, canvas
   411). Rule S; recommended. If accepted, the row is `Ps.106.28 Baalphegōre`, replacing the *Phegōre* row.
   **Apply:** `Ps.106.28` la: `cum Baale Phegore copulati` → `cum Baalphegore copulati`
10. **110:4** *Melchisedeci* → *Melchisedechi*: the settled *Melchisedechī* (7 times in Hebrews, 5:6 the first, the NT
    quoting this verse) and *Melchisedechus* (Gen 14:18). 1573 *Melchisedeci* (canvas 413): Castellio's. Rule S;
    recommended. If accepted, the row becomes *Melchisedechī*.
    **Apply:** `Ps.110.4` la: `ad rationem Melchisedeci.` → `ad rationem Melchisedechi.`
11. **151:0** *Golia* → *Goliatho*: Goliath, the settled *Goliathus, -ī, -um* (1 Sam 17:4, 21:9; 2 Sam 21:19; 1 Chr
    20:5). Castellio's notice to Psalm 151 has *cum Golia* (1573 the same, canvas 425), the Greek psalm's name.
    Rule S; recommended, the more lightly since the notice is about the Greek text. If accepted, the row becomes
    *Goliathō*.
    **Apply:** `Ps.151.0` la: `certamine cum Golia pugnasset.` → `certamine cum Goliatho pugnasset.`
12. **53:0** *Mahalat* → *Mahalath*: the same Hebrew word (מָחֲלַת) as 88:0 *Mahalath*; 1573 has both (canvases 391,
    404). Rule H (the settled *Mahalatham*, 2 Chr 11:18, the same Hebrew name of a woman, writes *th*). Optional.
    **Apply:** `Ps.53.0` la: `ad Mahalat Davidis` → `ad Mahalath Davidis`

**Not proposed** (not the same person or place, or another Hebrew form):
- *Hezechiēlis* 67:0 (Ezekiel) beside the settled *Hezechēlī* (1 Chr 24:16, Jehezkel, the same Hebrew name, another
  man): Castellio's spelling of the prophet kept, the settled *-ēl* mark taken (and the Greek's η).
- *Gebālēnsēs* 83:7 (Gebal, גְּבָל) beside the settled *terra Giblæa* (Josh 13:5, the gentilic הַגִּבְלִי): another
  Hebrew form; Hebrew-only marks.
- *Cōrānidārum* (×11, Castellio's patronymic) beside the settled *Cōrānī, Cōrānīs*: another word-formation of the same
  people, not a spelling; the settled marks taken.
- *Solymīs* 76:2 (Salem) beside the settled *Solymæ* (Gen 14:18): Castellio's plural *Solyma, -ōrum* (Gaffiot
  *Sŏlўma, ōrum*), a form, not a spelling. No mark to add.
- *Ēndōr* 83:10 beside the settled *Ēndōre* (1 Sam 28:7): Castellio's undeclined form kept, the settled marks taken.
- *Sophēnēs* 60:0: Castellio's Greek genitive of *Sophēnē* (Gaffiot *Sŏphēnē, ēs*) beside the settled *Sophēnæ*:
  a case ending, kept.
- *Mahalat(h)* 53:0, 88:0: no marks, as the settled *Mahalatham* (S over the qamets; the same Hebrew name, as Job's
  *Elīphas* took the settled marks of another man's name).

## Questions for Nathan

1. **The capital rule** (above): recommended, with 1573 and the settled books. It leaves the seven settled lower-case
   name-adjectives (*thēmāniā, madiānītīs, daniā, ophīreō, æthiopicus, rāmiā, lēvīticō*) out of line with the Psalms;
   if the rule is accepted, a proposal against those settled verses would bring them to it (not made here).
2. **109:6 *satan*** (*eīque satan ad dextram adstet*): 1738 lower case, 1573 *Satan*. The Hebrew has no article here
   (*śāṭān*, "an accuser": the BSB; the KJV *Satan*). Job's call 1 was settled with capitals (`data/gold/Job.tsv`:
   *Satanem* 2:1, *Satanī* 1:7), and 1 Chr 21:1 *Satan*. Recommended: capitalize (*Satan*), one more layout word.
   Hebrew-only reading: lower case as "an adversary". No mark either way (the settled *Satan*).
3. **The cherubim's capital**: 18:10 *in Cherubo* (1738 and 1573 capital) and 99:1 *Cherubis insidet* (after a colon;
   1738 and 1573 capital), against 80:1 *cherubis insidens* (lower in both). The settled text has the same verse as
   18:10 lower (2 Sam 22:11 *cherubo*) and *cherūb-* lower 27 times against 6 capital; Gaffiot *chĕrub* lower. A common
   noun: recommended lower case at 18:10 and 99:1 (two layout words). The 18:10 row's *Cherubō* stands either way.
4. **Hebrew-only marks** (7 rows: *Githīth, Gittīth* ×2, *Mūthlabbēn, Higājōn, Alāmōth, Gebālēnsēs*): as 2 Kings'
   call 4 (kept by Nathan) and Job's call 4. If dropped, those rows go (*Gebalēnsēs* keeps its *-ēnsēs*).
5. **The adjective in *-eus*** (*Jācōbēus, chamēus*): the rows mark the *e* long, with the settled *Jācōbēī, Jācōbēōrum,
   Jācōbēōs* (Deut 32–33, Num 23:21, 2 Sam 23:1) and *Jōsēphēōs* (Ps 80:1 in the preview; settled once). Job's names
   reader marked *ophīreō* short ("as *aureus*"), settled. The Psalms follow the larger settled use; the two settled
   usages differ, which a later sweep could settle one way.
6. **135:4 *jacobeus Jova*** (1738, 1750) against 1573 *Iacobeos* (r21's question): the row follows the draft; if 1573
   is taken, it becomes *Jācōbēōs*.
7. The draft fixes 1–12 above (1–3 and 5 recommended plainly; 4, 7–11 by rule S; 6 lightly; 12 optional).

## Noticed, not changed

- **2 Sam 22:11** settled *cherubo īnsidēbat* lacks the long *-ō* of the dative (W/M); the Psalms' row marks
  *Cherubō*. For a proposal against the settled text, if Nathan wants one.
- **63:0** *Dāvīdis cantiō, cum esset in silvīs Jūdææ. 1 Reg. 23, 14.*: a reference (1 Samuel 23:14, *Regum I*) inside
  the title, *Reg* capitalized as an abbreviation; for the verse readers or the notes (whether a title keeps it).
- **70:0** *G. ad Servet mē Dominus. H.*: the capital *Servet* opens a quoted incipit, not a name; left.
- *Æthiopem Jemīniēnsem* 7:0, *Æthiopia* 68:31, 87:4 (Gaffiot *Æthĭops, Æthĭŏpĭa*): no long vowel; confirmed.
  *Arabicum* 72:15: Gaffiot and W unmarked (M *Ārabicus*, alone): left unmarked. *Stygiæ* 116:3: Gaffiot *Stўgĭus*, no
  long vowel; the capital only. *Tyrus, Tyriīs, Tyrum*, *Syrīsque*, *Assyriī*: short *y* (Gaffiot), confirmed.
- **Confirmed as the preview has them** (the settled form or mark): *Jōva, Jōvæ, Jōvam* (the *-ā* ablatives are the
  readers' rows), *Dāvīd-, Isrāēl, Isrāēlīt-, Sīōn-, Jācōb-, Jōsēph-, Jūdæ-, Jūdās, Ægypt-, Hierosolym-, Āsāphī,
  Aharōn-, Mōs-, Abrāhām-, Isaacō, Absālōm-, Saūl-, Doēgus, Abimelechum, Nāthan, Jōābus, Idūmæ-, Ismaēlīt-, Mōabīt-,
  Ammonītæ, Amālēchītæ, Palæstīn-, Tyri-, Amorræōrum, Chananæōrum, Sēhōnem, Ōgum, Bāsān-, Pharaōn-, Hōrēbō, Dāthānem,
  Phīnees, Samuēl, Jābīnī, Sīsaræ, Cisōnem, Madiānītīs, Ōrēbum, Zēbum, Zebam, Lōtō, Gethæ, Zīphæī, Hēmānis, Ēthānis,
  Jedūthūnī, Benjāmīn, Benjamītās, Ephrāim-, Ephrātæ, Manasses, Manassēnsēs, Zabulōniī, Galaādus* (108:8),
  *Sichemam, Sochōtha* (60:6), *Cadem, Libanus, Hermōn, Tābōr, Salmōne* (Zalmon, holem), *Babylōn-, Arabēs, Sabæīque,
  Ciliciæ, Græcōs, Jēremīæ, Zacharīæ, Jemīniēnsem, Īsæī, Solomōn-, Lēvis, Sēla, Hallēlūia*.
- *orcus, tartara, eurus, auster, aquila, silvānī* (72:9, 74:14: wood-dwellers), *phrygiīs*: Latin words, lower case
  as settled; no row.

## Report

- **Rows**: 75 in `names-forms.tsv` (*Cōrānidārum* 11, *Jācōbidārum* 6, *Jācōbidās* 2, *Jācōbidæ* 1, *Jācōbēōrum* 2,
  *Jācōbēī, Jācōbēa, jācōbēus* 1 each, *Aggæī* 3, *sīōnius* 3, *sīōniōs, sīōnium, Sīōniī* 1 each, *chamēā* 3,
  *chamēīs* 1, *tanēnsī* 2, *sīnajēnsis* 2, *Ezrāhītæ* 2, *Gittīth* 2, *Mōabus* 2, *Idūmum* 2, one each: *Githīth,
  Mūthlabbēn, Higājōn, Cherubō, bāsānicī, Sariōn, jordānēnsī, ophīriō, Alāmōth, Bethsabā, Mesopotamiānīs, Sophēnēs,
  Galaādus, Hezechiēlis, Jōnādābītārum, Hagārēnōrum, Gebālēnsēs, Ēndōr, Abīrāmīque, Phegōre, Sochōtha, Melchisedecī,
  cēdariānīs, hermōnius, Goliā*); 6 assume a draft fix (1, 2, 3, 5); 8 change if an S fix is accepted.
- **Draft fixes proposed**: 12 items, 17 Apply lines (1–3 slips of 1738 against 1573; 4, 7–11 rule S; 5 the *j*;
  6 and 12 one form in the book).
- **Capitals for the layout rows**: the rule above, 34 words in 33 verses, plus *Satan* 109:6 (call 2) and the
  cherubim lowered at 18:10, 99:1 (call 3).
- **For Nathan**: calls 1 (the rule), 2 (*Satan*), 3 (cherubim), 4 (Hebrew-only marks), 5 (*-ēus*), 6 (135:4), 7 (the
  fixes).
