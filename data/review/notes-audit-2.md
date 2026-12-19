# Every footnote, audited again: claims, Latin, form

Proposed 2026-12-19 (Claude), at Nathan's request: "a thorough audit of all footnotes", "especially … stringent on
checking that the Latin sounds natural, and not like an English calque". Nothing in `text/` is changed until a
**Decision** line accepts its items. Each **Apply** line has been checked to match its verse exactly once
(`python -m pipeline review check`).

## What was read, and how

All **483** notes in `text/*.usfm` (72 books): 341 in the Old Testament and the Apocrypha, 142 in the New. The
audit of 2026-11-18 (`notes-audit.md`) read the 169 there were then; the other 314 came with the books settled since
(decision 88's Chronicles, the Psalms' titles, the prophets, the Apocrypha's head notes). The working files are in
`data/review/notes-audit-2/`:

- `notes.tsv`: every note, with the words before its caller.
- `mechanical.tsv`: every `\f` closed and with one `\fr` and one `\ft`; every `\fr` the verse it stands in (Jude's
  `\fr 1:22–23`, covering two verses, is the one exception, deliberate); two notes in one verse at 1 Chr 8:33 and
  Esth 3:13 (each says a different thing; left); callers after their punctuation (§5, S10).
- `quotes.tsv`: every Hebrew, Aramaic and Greek word quoted in a note looked up in the WLC, Brenton's LXX, the
  SBLGNT (*Cōdicēs antīquiōrēs*) or the TR (*Græcē*), in the verse or the verse it names. 25 not found; all but one
  are words quoted from another book, a manuscript's or a reading tradition's form (the qere), or the Greek the
  older manuscripts lack (*sine …*). The one error is John 19:38 (§1).
- `latin.md`: Claude's reading of every note for its Latin; `latin macron-check --all` on all of them.
- `claims-001-160.md`: notes 1–160 (Genesis–Esther), each claim checked against the WLC, LXX, Vulgate, BSB, the edited
  text of every verse cited, and the review file that proposed the note (a reader, 2026-12-19). 157 true as written;
  the other three in §1 and §6.
- `claims-161-341.md`: Esther 9:26–2 Maccabees, the same way, with the head notes' counts recounted in `text/orig/`
  (a second reader). 175 true as written; the other six in §1. Notes resting on Castellio's own *G.* / *L.* marks
  where Brenton's Greek or the Clementine Vulgate lacks the words (Gen 32:29, Exod 2:22, 1 Kgs 2:12, 2 Chr 33:13;
  Ps 1:0, 67:0, 72:0, 100:0, 103:0, 139:0) are true as reports of his marks, and left.

The New Testament's 142 notes were checked against the SBLGNT and TR here (their Greek, and their Latin read with the
rest); their readings were audited in `notes-audit.md` and the NT audit's ruling 8 (`nt-audit-notes.md`), and were not
read again verse by verse.

## The rule behind §4

*Hebraicē*, *Græcē*, *Chaldaicē* are adverbs of language: "in Hebrew". Before quoted words they are the humanists'
idiom (*Græcē est …*, the brief's model *Græcē κάμηλος*), and they stay; so do *Hebraicē nōn exstat*, *Chaldaicē
scrīptus est*, *Hebraicē … dīcitur*, *sequitur*. Where a note says what a text **contains or lacks**, the 53 *Hebraicē
nōn est* and their kin, the adverb is the English "not in the Hebrew" put into Latin. Latin names the text:
Jerome's *in Hebræō nōn habētur*; Castellio's own margin at 1 Macc 8:8, quoted in its note, *Et in Græcō et in Latīnō
legitur*; his *Hāctenus ex Hebræō* (Tob 13:6); the notes' own *ex Hebræō 23:31* (Prov 23:30). So *in Hebræō nōn est*,
*in Hebræō nūllus est*, *in Chaldæō*, *in Græcō*; and *Græcē et Vulgāta ‘…’*, an adverb coordinated with a noun, becomes
*In Græcō et in Vulgātā ‘…’*. The front matter's list of formulas (`text/FRT.usfm`, *Notæ*) doesn't name these, so it
needs no change.

## 1. Claims corrected

**Decision:** accept (Nathan, 2026-12-19, "Accept all"); applied
1. **1Sam 13:17** (note 45): D: ēditiōnēs omnēs rests on three printings seen (1554, 1573, 1738; 1sam-saulis.md): the decided formula for a slip; C: a region compared to a man's name.
    **Apply:** `1Sam.13.17` la: `Hebraicē שׁוּעָל, regiō, ut Paral. I 7:36 ‘Sūālem’ virī nōmen; ēditiōnēs omnēs ‘Saulis’ habent.` → `Hebraicē שׁוּעָל, regiōnis nōmen (idem virī nōmen Paral. I 7:36, ‘Sūālem’); Castelliōnis ēditiōnēs ‘Saulis’.`
2. **1Chr 4:41** (note 101): D: the Vulgate has habitatores, not dwellings; the verse's word is ædificia.
    **Apply:** `1Chr.4.41` la: `Hebraicē הַמְּעוּנִים, populī nōmen, ut Septuāgintā Μιναίους; Castelliō ‘habitācula’ intellegit, ut Vulgāta.` → `Hebraicē הַמְּעוּנִים, populī nōmen, ut Septuāgintā Μιναίους; Castelliō ædificia intellegit.`
3. **Lam 5:22** (note 267): D: the reason given (the synagogue's custom) has no source seen (claims-161-341.md); cut, or keep it if a source is recorded; B: ā verbō trīstī fīniat; S10: the caller before the punctuation, as the other 310.
    **Apply:** `Lam.5.22` la: `.\f + \fr 5:22 \ft Versus 21 hīc iterātur. Hebraicē scrīptus nōn est; Hebræī tamen in lēctiōne pūblicā versum 21 post versum 22 repetunt, nē liber ā verbō trīstī fīniat. Hanc repetītiōnem Castelliō servat.\f*` → `\f + \fr 5:22 \ft Versus 21 hīc iterātur, ut in ēditiōnibus Castelliōnis; in Hebræō nōn est.\f*.`
4. **Ezek 40:44** (note 275): D: as written it says the Hebrew lacks ‘cantōrum’; it is Castellio who lacks it (claims-161-341.md).
    **Apply:** `Ezek.40.44` la: `‘duo’ Castelliō ex Græcō addit; Hebraicē ‘cēnācula cantōrum’, ‘cantōrum’ nōn habet.` → `‘duo’ Castelliō ex Græcō (δύο ἐξέδραι) habet, ubi Hebraicē לִשְׁכוֹת שָׁרִים, ‘cēnācula cantōrum’; ‘cantōrum’ omittit.`
5. **Dan 3:1** (note 279): S1; D: read as a contradiction; Brenton ἔτους ὀκτωκαιδεκάτου, 1573 marks the year G., his number's source unknown (dan1-12-phase2/notes.md item 1).
    **Apply:** `Dan.3.1` la: `‘Annō ūndēvīcēsimō’ Castelliō ex Græcō habet (Græcē ‘duodēvīcēsimō’); Chaldaicē annus nōn nōminātur.` → `Annum Castelliō ex Græcō addit, sed ūndēvīcēsimum: Græcē est ‘duodēvīcēsimō’; in Chaldæō annus nōn nōminātur.`
6. **Hos 13:14** (note 287): D: the quoted words were Castellio's own (pestis, luēs); Brenton ποῦ ἡ δίκη σου θάνατε; ποῦ τὸ κέντρον σου ᾅδη; S5.
    **Apply:** `Hos.13.14` la: `Græcē est ‘ubi est pestis tua, ō mors? ubi luēs tua, ō orce?’, quod Paulus sequitur (Cor. I 15:55).` → `Septuāgintā habent ‘ubi est vindicta tua, ō mors? ubi stimulus tuus, ō orce?’, quod Paulus sequitur (Cor. I 15:55).`
7. **Tob 1:0** (note 312): S2 (decision 80); S6; D: the marks stand in 91 verses (G., L. or H.; counted in text/orig/TOB.usfm), not 76 (those with G. or L. only); S6.
    **Apply:** `Tob.1.0` la: `Castelliō in præfātiōne hunc librum ex Hebræō sermōne vertisse sē dīcit, quod vērior vīsus esset; quæ in Græcō aut Latīnō ad rem pertinentia invēnit nec in Hebræō erant, ea litterīs G et L notāvit (H, ubi Hebræus redit), et quæ minus cohærēbant, hīs notīs ( ) inclūsit. Notæ ūsque ad 13:2 in septuāgintā sex versibus stant; hīc omittuntur, in textū, ut impressus est, servantur.` → `Castelliō in præfātiōne hunc librum ex Hebræō sermōne vertisse sē dīcit, quod vērior vīsus esset; quæ in Græcō aut Latīnō ad rem pertinentia invēnit nec in Hebræō erant, ea litterīs G et L notāvit (H, ubi Hebræus redit), et quæ minus cohærēbant, hīs notīs ( ) inclūsit. Notæ usque ad 13:2 in nōnāgintā ūnō versibus stant; hīc omittuntur; in textū, ut impressus est, servantur.`
8. **Jdt 1:1** (note 317): S2 (decision 80); D: 129 verses (6:2 L, quis est iste, missed by the earlier count; counted in text/orig/JDT.usfm); S2.
    **Apply:** `Jdt.1.1` la: `Castelliō in admonitiōne ad lēctōrēs hunc librum, quī Hebraicē nōn exstat, ex Græcō sē trānstulisse dīcit; quæ autem amplius in Vulgātā invēnit, ea interseruit et litterā L notāvit, ūsque ad G, quā ad Græcum redītur. Notæ in centum vīgintī octō versibus stant, ā 1:4 ad 16:27; hīc omittuntur; in textū, ut impressus est, servantur.` → `Castelliō in admonitiōne ad lēctōrēs hunc librum, quī Hebraicē nōn exstat, ex Græcō sē trānstulisse dīcit; quæ autem amplius in Vulgātā invēnit, ea interseruit et litterā L notāvit, usque ad G, quā ad Græcum redītur. Notæ in centum vīgintī novem versibus stant, ā 1:4 ad 16:27; hīc omittuntur; in textū, ut impressus est, servantur.`
9. **John 19:38** (note 389): D: the TR reads τοῦ Ἰησοῦ (the SBLGNT αὐτοῦ).
    **Apply:** `John.19.38` la: `Græcē sequitur ἦλθεν οὖν καὶ ἦρεν τὸ σῶμα αὐτοῦ, ‘vēnit igitur et corpus ejus sustulit’.` → `Græcē sequitur ἦλθεν οὖν καὶ ἦρε τὸ σῶμα τοῦ Ἰησοῦ, ‘vēnit igitur et Jēsū corpus sustulit’.`

## 2. Errors of spelling and grammar

**Decision:** accept (Nathan, 2026-12-19, "Accept all"); applied
10. **Jer 10:11** (note 262): B: Ītalicē → Italicē (Gaffiot Ĭtălĭcus; the text Italica); C: Hæc Latīna … sunt.
    **Apply:** `Jer.10.11` la: `Hic versus Hebraicē Chaldaicē scrīptus est; Castelliō, ut Jēremīam imitārētur, Ītalicē vertit: ‘Cosi gli direte: Gli iddij, i quali non hanno fatto il cielo & la terra, saranno tolti de la terra, & di sotto’l cielo’. Hæc Latīna ex ejus annotātiōne sunt.` → `Hic versus in Hebræō Chaldaicē scrīptus est; Castelliō, ut Jēremīam imitārētur, Italicē vertit: ‘Cosi gli direte: Gli iddij, i quali non hanno fatto il cielo & la terra, saranno tolti de la terra, & di sotto’l cielo’. Latīna verba ex ejus annotātiōne sūmpta sunt.`
11. **Dan 7:9** (note 285): S1; B: nōtat → notat (Gaffiot nŏtō).
    **Apply:** `Dan.7.9` la: `‘Atque … gerēbat’ Castelliō ex Græcō (ut ipse nōtat) addit; Chaldaicē hōc locō nōn est, sed 7:21.` → `‘Atque … gerēbat’ Castelliō ex Græcō (ut ipse notat) addit; in Chaldæō hōc locō nōn est, sed 7:21.`
12. **1Macc 1:1** (note 331): S2 (decision 80); B: Machabæ- → Māchabæ- (the title, decision 134).
    **Apply:** `1Macc.1.1` la: `Castelliō in admonitiōne ad lēctōrēs Machabæōrum librōs, quī Hebraicē nōn exstant, ex Græcō sē trānstulisse dīcit. Quæ ab Esdræ temporibus ūsque ad Machabæōs, et inde ūsque ad Chrīstum gesta sunt, ex Jōsēphō supplēvit, nōn ut prō sacrīs litterīs habērentur; quæ ante hunc librum et post alterum impressit, ēditiō Lipsiēnsis omittit, nec hīc habentur.` → `Castelliō in admonitiōne ad lēctōrēs Māchabæōrum librōs, quī Hebraicē nōn exstant, ex Græcō sē trānstulisse dīcit. Quæ ab Esdræ temporibus usque ad Māchabæōs, et inde usque ad Chrīstum gesta sunt, ex Jōsēphō supplēvit, nōn ut prō sacrīs litterīs habērentur; quæ ante hunc librum et post alterum impressit, ēditiō Lipsiēnsis omittit, nec hīc habentur.`
13. **1Thess 4:1** (note 433): B: sē gerere needs its reflexive (the verse: vōs gerere).
    **Apply:** `1Thess.4.1` la: `Cōdicēs antīquiōrēs addunt καθὼς καὶ περιπατεῖτε, ‘quemadmodum et geritis’.` → `Cōdicēs antīquiōrēs addunt καθὼς καὶ περιπατεῖτε, ‘quemadmodum et vōs geritis’.`

## 3. Calques and unclear Latin

**Decision:** accept (Nathan, 2026-12-19, "Accept all"); applied
14. **Gen 11:12** (note 3): C: the 11:13 Hebrew given as a quotation.
    **Apply:** `Gen.11.12` la: `Hebraicē וַיּוֹלֶד אֶת־שָׁלַח, ‘genuit Salam’, et 11:13 post eum vīxit annōs quadringentōs trēs; Caīnānem Castelliō ex Septuāgintā addit.` → `Hebraicē וַיּוֹלֶד אֶת־שָׁלַח, ‘genuit Salam’, et 11:13 ‘vīxit post eum annōs quadringentōs trēs’; Caīnānem Castelliō ex Septuāgintā addit.`
15. **2Sam 8:17** (note 64): C: 20:25 read as 1 Samuel's.
    **Apply:** `2Sam.8.17` la: `Sīc Hebraicē, ut Paral. I 24:6; Sam. I 22:20 contrā Abiāthār Achīmelechī fīlius est, et 20:25 Abiāthār ipse pontifex.` → `Sīc Hebraicē, ut Paral. I 24:6; 20:25 Abiāthār ipse pontifex est, Sam. I 22:20 contrā Achīmelechī fīlius.`
16. **1Chr 6:28** (note 103): S1; C: Syrus (the Syrian) → versiō Syra, as Jer 27:1.
    **Apply:** `1Chr.6.28` la: `Hebraicē Jōēlis nōmen dēest, et וַשְׁנִי, ‘et secundus’, nōmen vidētur; Syrus et Græcī quīdam cōdicēs habent ‘prīmus Jōēl, secundus Ābīās’, ut 6:33 et Sam. I 8:2.` → `In Hebræō Jōēlis nōmen dēest, et וַשְׁנִי, ‘et secundus’, nōmen vidētur; versiō Syra et cōdicēs Græcī quīdam habent ‘prīmus Jōēl, secundus Ābīās’, ut 6:33 et Sam. I 8:2.`
17. **2Chr 11:18** (note 121): S1; C: ut 11:19 ūna uxor est.
    **Apply:** `2Chr.11.18` la: `Hebraicē ‘et’ nōn est; Abīchāil Mahalathæ māter intellegitur, ut 11:19 ūna uxor est. Castelliō Septuāgintā sequitur, ut Vulgāta.` → `In Hebræō ‘et’ nōn est; Abīchāil Mahalathæ māter intellegitur, ita ut 11:19 dē ūnā uxōre dīcātur. Castelliō Septuāgintā sequitur, ut Vulgāta.`
18. **Ezek 28:14** (note 271): S4: Castelliō est → Castelliōnis est.
    **Apply:** `Ezek.28.14` la: `Hebraicē ‘et posuī tē; in monte sānctō Deī fuistī’; ‘ut sīs deus’ Castelliō est, nec Vulgāta nec Septuāgintā ‘deus’ habent.` → `Hebraicē ‘et posuī tē; in monte sānctō Deī fuistī’; ‘ut sīs deus’ Castelliōnis est: nec Vulgāta nec Septuāgintā ‘deus’ habent.`
19. **Dan 2:4** (note 278): S4.
    **Apply:** `Dan.2.4` la: `Ab hōc locō ad 7:28 liber Chaldaicē, nōn Hebraicē, scrīptus est; ‘syriacē’ Castelliō est ‘Chaldaicē’.` → `Ab hōc locō ad 7:28 liber Chaldaicē, nōn Hebraicē, scrīptus est; ‘syriacē’ Castelliō prō ‘Chaldaicē’ dīcit.`
20. **Dan 3:25** (note 281): S4: his annotation quoted (1554 canvas 861, 1573 canvas 605; dan1-12-phase2/notes.md B6).
    **Apply:** `Dan.3.25` la: `Chaldaicē בַּר־אֱלָהִין, ‘fīliō deōrum’ (Vulgāta et Septuāgintā ‘fīliō Deī’); ‘Deō nātī’ Castelliō in annotātiōnibus ‘Deō aut dīvīnō’ est, ut ‘homine nātus’ ‘homō’.` → `Chaldaicē בַּר־אֱלָהִין, ‘fīliō deōrum’ (Vulgāta et Septuāgintā ‘fīliō Deī’); Castelliō in annotātiōnibus: ‘Deō nātus pōnitur prō Deō aut dīvīnō, sīcut homine nātus prō homine’.`
21. **Dan 5:2** (note 283): S4.
    **Apply:** `Dan.5.2` la: `Chaldaicē אֲבוּהִי, ‘pater ejus’ (Vulgāta ‘pater’); ita 5:11, 5:13, 5:18 ‘pater’, et 5:22 ‘fīlius’; ‘avus’, ‘avō’, ‘nepōs’ Castelliō est.` → `Chaldaicē אֲבוּהִי, ‘pater ejus’ (Vulgāta ‘pater’); ita 5:11, 5:13, 5:18 ‘pater’, et 5:22 ‘fīlius’; ‘avus’, ‘avō’, ‘nepōs’ Castelliōnis sunt.`
22. **Zech 8:6** (note 295): C: versiōnēs … interrogant.
    **Apply:** `Zech.8.6` la: `Hebraicē גַּם־בְּעֵינַי יִפָּלֵא, ‘etiam mihi arduum erit’; versiōnēs antīquæ et interpretēs nostræ ætātis interrogant, ‘num etiam mihi arduum erit?’` → `Hebraicē גַּם־בְּעֵינַי יִפָּלֵא, ‘etiam mihi arduum erit’; versiōnēs antīquæ et interpretēs nostræ ætātis per interrogātiōnem efferunt: ‘num etiam mihi arduum erit?’`
23. **Sir 1:1** (note 321): S2 (decision 80); S6; C: Græcī (the Greeks) → Græca exemplāria, his own word.
    **Apply:** `Sir.1.1` la: `Castelliō in admonitiōne ad lēctōrēs hunc librum, quī Hebraicē nōn exstat, ex Græcō sē trānstulisse dīcit; quæ autem amplius in Latīnō invēnit, ea interseruit et litterā L notāvit, ūsque ad G, quā ad Græcum redītur. Notæ in ducentīs sexāgintā sex versibus stant, ā 1:2 ad 51:27; hīc omittuntur, in textū, ut impressus est, servantur. Librō autem ipsī præmīsit: ‘Quæ sunt inclūsa hīs duābus notīs ( ), nōn in omnibus exstant Græcīs exemplāribus. Neque tamen id ubīque notāvimus, præsertim ubi eadem Latīnē exstant.’ Capita 30–36 ōrdine Latīnō sunt; Græcī aliter collocant.` → `Castelliō in admonitiōne ad lēctōrēs hunc librum, quī Hebraicē nōn exstat, ex Græcō sē trānstulisse dīcit; quæ autem amplius in Latīnō invēnit, ea interseruit et litterā L notāvit, usque ad G, quā ad Græcum redītur. Notæ in ducentīs sexāgintā sex versibus stant, ā 1:2 ad 51:27; hīc omittuntur; in textū, ut impressus est, servantur. Librō autem ipsī præmīsit: ‘Quæ sunt inclūsa hīs duābus notīs ( ), nōn in omnibus exstant Græcīs exemplāribus. Neque tamen id ubīque notāvimus, præsertim ubi eadem Latīnē exstant.’ Capita 30–36 ōrdine Latīnō sunt; Græca exemplāria aliter collocant.`

## 4. *in Hebræō*, *in Græcō*, *in Chaldæō* for what a text contains (S1)

**Decision:** accept (Nathan, 2026-12-19, "Accept all"); applied
24. **Exod 2:22** (note 10): S1.
    **Apply:** `Exod.2.22` la: `‘Item alterum … līberāsset’ Castelliō ex Græcō addit; Eliezer Hebraicē prīmum 18:4 nōminātur.` → `‘Item alterum … līberāsset’ Castelliō ex Græcō addit; Eliezer in Hebræō prīmum 18:4 nōminātur.`
25. **Num 10:6** (note 23): S1.
    **Apply:** `Num.10.6` la: `‘Cum tertium … septentriōnēs’ Castelliō ex Græcō addit; Hebraicē nōn est.` → `‘Cum tertium … septentriōnēs’ Castelliō ex Græcō addit; in Hebræō nōn est.`
26. **Josh 16:10** (note 35): S1.
    **Apply:** `Josh.16.10` la: `‘dōnec Pharaō … dedit’ Castelliō ex Græcō addit; Hebraicē nōn est.` → `‘dōnec Pharaō … dedit’ Castelliō ex Græcō addit; in Hebræō nōn est.`
27. **1Sam 2:8** (note 41): S1.
    **Apply:** `1Sam.2.8` la: `‘Quī et precantibus … in terrīs’ Castelliō ex Græcō addit; Hebraicē nōn est.` → `‘Quī et precantibus … in terrīs’ Castelliō ex Græcō addit; in Hebræō nōn est.`
28. **1Sam 5:6** (note 42): S1.
    **Apply:** `1Sam.5.6` la: `‘ēnātīs mūribus’ et ‘ex quō … cīvitās est’ Castelliō ex Græcō addit, ut Vulgāta; Hebraicē nōn est.` → `‘ēnātīs mūribus’ et ‘ex quō … cīvitās est’ Castelliō ex Græcō addit, ut Vulgāta; in Hebræō nōn est.`
29. **2Sam 1:19** (note 54): S1.
    **Apply:** `2Sam.1.19` la: `‘Cōnsīderā … occubuerint’ Castelliō ex Græcō addit, ut Vulgāta; Hebraicē nōn est.` → `‘Cōnsīderā … occubuerint’ Castelliō ex Græcō addit, ut Vulgāta; in Hebræō nōn est.`
30. **2Sam 1:26** (note 55): S1.
    **Apply:** `2Sam.1.26` la: `‘Sīcut māter … dīligēbam’ Castelliō ex Vulgātā addit; Hebraicē nōn est.` → `‘Sīcut māter … dīligēbam’ Castelliō ex Vulgātā addit; in Hebræō nōn est.`
31. **2Sam 5:8** (note 58): S1.
    **Apply:** `2Sam.5.8` la: `Hīc sententia Hebraicē curta est: quid victōrī prōmissum sit, nōn dīcitur.` → `Hīc sententia in Hebræō curta est: quid victōrī prōmissum sit, nōn dīcitur.`
32. **2Sam 8:7** (note 60): S1.
    **Apply:** `2Sam.8.7` la: `‘quās posteā … in Hierosolymam’ Castelliō ex Græcō addit; Hebraicē nōn est.` → `‘quās posteā … in Hierosolymam’ Castelliō ex Græcō addit; in Hebræō nōn est.`
33. **2Sam 8:8** (note 61): S1.
    **Apply:** `2Sam.8.8` la: `‘ex quō … vāsa’ Castelliō ex Græcō addit; Hebraicē nōn est.` → `‘ex quō … vāsa’ Castelliō ex Græcō addit; in Hebræō nōn est.`
34. **2Sam 14:27** (note 67): S1.
    **Apply:** `2Sam.14.27` la: `‘Ea fuit … Ābīamum’ Castelliō ex Græcō addit; Hebraicē nōn est.` → `‘Ea fuit … Ābīamum’ Castelliō ex Græcō addit; in Hebræō nōn est.`
35. **2Sam 14:30** (note 68): S1.
    **Apply:** `2Sam.14.30` la: `‘idque … nūntiātum īvērunt’ Castelliō ex Græcō addit, ut Vulgāta; Hebraicē nōn est.` → `‘idque … nūntiātum īvērunt’ Castelliō ex Græcō addit, ut Vulgāta; in Hebræō nōn est.`
36. **1Kgs 2:12** (note 76): S1.
    **Apply:** `1Kgs.2.12` la: `‘nātus annōs duodecim’ Castelliō ex Græcō addit; Hebraicē nōn est.` → `‘nātus annōs duodecim’ Castelliō ex Græcō addit; in Hebræō nōn est.`
37. **1Chr 1:17** (note 92): S1.
    **Apply:** `1Chr.1.17` la: `Hebraicē nōn est ‘Arāmī fīliī’; Usus, Hul, Gether et Masechus Arāmī fīliī sunt (Gen. 10:23).` → `In Hebræō nōn est ‘Arāmī fīliī’; Usus, Hul, Gether et Masechus Arāmī fīliī sunt (Gen. 10:23).`
38. **1Chr 4:13** (note 100): S1.
    **Apply:** `1Chr.4.13` la: `Versiōnēs antīquæ addunt ‘et Meōnōthais’ (4:14); Hebraicē nōn est.` → `Versiōnēs antīquæ addunt ‘et Meōnōthais’ (4:14); in Hebræō nōn est.`
39. **1Chr 6:60** (note 104): S1.
    **Apply:** `1Chr.6.60` la: `Hebraicē ūndecim tantum nōminantur (6:57–60): ‘Jōtam’ et ‘Gabaōnem’ (Jōs. 21:16–17) hīc dēsunt. Item octō prō decem (6:61, 66–70), et decem prō duodecim (6:63, 77–81).` → `In Hebræō ūndecim tantum nōminantur (6:57–60): ‘Jōtam’ et ‘Gabaōnem’ (Jōs. 21:16–17) hīc dēsunt. Item octō prō decem (6:61, 66–70), et decem prō duodecim (6:63, 77–81).`
40. **2Chr 33:13** (note 135): S1.
    **Apply:** `2Chr.33.13` la: `‘Domine omnipotēns … Āmēn’ Castelliō ex Vulgātā addit; Hebraicē nōn est.` → `‘Domine omnipotēns … Āmēn’ Castelliō ex Vulgātā addit; in Hebræō nōn est.`
41. **Neh 1:1** (note 145): S1.
    **Apply:** `Neh.1.1` la: `Hebraicē liber incipit דִּבְרֵי נְחֶמְיָה בֶּן־חֲכַלְיָה, ‘Verba Nehemīæ Hachaliæ fīliī’; Castelliō ea prō titulō posuit.` → `In Hebræō liber incipit דִּבְרֵי נְחֶמְיָה בֶּן־חֲכַלְיָה, ‘Verba Nehemīæ Hachaliæ fīliī’; Castelliō ea prō titulō posuit.`
42. **Esth 3:13** (note 152): S1.
    **Apply:** `Esth.3.13` la: `Artaxerxēs, ut 8:12 et 10:3: Græcē īdem est quī Hebraicē Assuērus.` → `Artaxerxēs, ut 8:12 et 10:3: in Græcō īdem est quī in Hebræō Assuērus.`
43. **Esth 3:13** (note 153): S1.
    **Apply:** `Esth.3.13` la: `‘Est autem … præstent’ Castelliō ex Græcō addit (Vulgāta 13:1–7); Hebraicē nōn est.` → `‘Est autem … præstent’ Castelliō ex Græcō addit (Vulgāta 13:1–7); in Hebræō nōn est.`
44. **Esth 4:1** (note 154): S1.
    **Apply:** `Esth.4.1` la: `‘īnsontem … vōciferāns’ Castelliō ex Græcō addit; Hebraicē nōn est.` → `‘īnsontem … vōciferāns’ Castelliō ex Græcō addit; in Hebræō nōn est.`
45. **Esth 4:17** (note 156): S1.
    **Apply:** `Esth.4.17` la: `‘Deumque … līberā’ Castelliō ex Græcō addit (Vulgāta 13:8–14:19); Hebraicē nōn est.` → `‘Deumque … līberā’ Castelliō ex Græcō addit (Vulgāta 13:8–14:19); in Hebræō nōn est.`
46. **Esth 5:1** (note 157): S1.
    **Apply:** `Esth.5.1` la: `Quæ 5:1–4 narrantur Castelliō ex Græcō auget, ‘servīlem habitum exuit’ et ‘eōque inlūstrāta … jānuās’ ex Vulgātā (Vulgāta 15:4–19); Hebraicē breviōra sunt.` → `Quæ 5:1–4 narrantur Castelliō ex Græcō auget, ‘servīlem habitum exuit’ et ‘eōque inlūstrāta … jānuās’ ex Vulgātā (Vulgāta 15:4–19); in Hebræō breviōra sunt.`
47. **Esth 8:12** (note 160): S1.
    **Apply:** `Esth.8.12` la: `‘Est autem … invīsa’ Castelliō ex Græcō addit, ‘Neque vērō … intellegātis’ ex Vulgātā (Vulgāta 16:1–24); Hebraicē nōn est.` → `‘Est autem … invīsa’ Castelliō ex Græcō addit, ‘Neque vērō … intellegātis’ ex Vulgātā (Vulgāta 16:1–24); in Hebræō nōn est.`
48. **Ps 1:0** (note 173): S1.
    **Apply:** `Ps.1.0` la: `Titulum Castelliō ex Græcō addit; Hebraicē nūllus est.` → `Titulum Castelliō ex Græcō addit; in Hebræō nūllus est.`
49. **Ps 27:0** (note 178): S1.
    **Apply:** `Ps.27.0` la: `‘cantiō priusquam ungerētur’ Castelliō ex Græcō addit; Hebraicē nōn est.` → `‘cantiō priusquam ungerētur’ Castelliō ex Græcō addit; in Hebræō nōn est.`
50. **Ps 29:0** (note 179): S1.
    **Apply:** `Ps.29.0` la: `‘incentiōnis tabernāculī’ Castelliō ex Græcō addit; Hebraicē nōn est.` → `‘incentiōnis tabernāculī’ Castelliō ex Græcō addit; in Hebræō nōn est.`
51. **Ps 31:0** (note 180): S1.
    **Apply:** `Ps.31.0` la: `‘ecstasis’ Castelliō ex Græcō addit; Hebraicē nōn est.` → `‘ecstasis’ Castelliō ex Græcō addit; in Hebræō nōn est.`
52. **Ps 33:0** (note 181): S1.
    **Apply:** `Ps.33.0` la: `Titulum Castelliō ex Græcō addit; Hebraicē nūllus est.` → `Titulum Castelliō ex Græcō addit; in Hebræō nūllus est.`
53. **Ps 37:28** (note 182): S1.
    **Apply:** `Ps.37.28` la: `‘Improbī vērō dabunt pœnās’ Castelliō ex Græcō addit; Hebraicē nōn est.` → `‘Improbī vērō dabunt pœnās’ Castelliō ex Græcō addit; in Hebræō nōn est.`
54. **Ps 38:0** (note 183): S1.
    **Apply:** `Ps.38.0` la: `‘dē sabbatō’ Castelliō ex Græcō addit; Hebraicē nōn est.` → `‘dē sabbatō’ Castelliō ex Græcō addit; in Hebræō nōn est.`
55. **Ps 48:0** (note 185): S1.
    **Apply:** `Ps.48.0` la: `‘secunda sabbatī’ Castelliō ex Græcō addit; Hebraicē nōn est.` → `‘secunda sabbatī’ Castelliō ex Græcō addit; in Hebræō nōn est.`
56. **Ps 67:0** (note 188): S1.
    **Apply:** `Ps.67.0` la: `‘carmen Jēremīæ … profectūrī’ Castelliō ex Græcō addit; Hebraicē nōn est.` → `‘carmen Jēremīæ … profectūrī’ Castelliō ex Græcō addit; in Hebræō nōn est.`
57. **Ps 70:0** (note 191): S1.
    **Apply:** `Ps.70.0` la: `‘ad Servet mē Dominus’ Castelliō ex Græcō addit; Hebraicē nōn est.` → `‘ad Servet mē Dominus’ Castelliō ex Græcō addit; in Hebræō nōn est.`
58. **Ps 71:0** (note 192): S1.
    **Apply:** `Ps.71.0` la: `Titulum Castelliō ex Græcō addit; Hebraicē nūllus est.` → `Titulum Castelliō ex Græcō addit; in Hebræō nūllus est.`
59. **Ps 72:0** (note 194): S1.
    **Apply:** `Ps.72.0` la: `‘Cantiō Dāvīdis’ Castelliō ex Græcō addit; Hebraicē nōn est.` → `‘Cantiō Dāvīdis’ Castelliō ex Græcō addit; in Hebræō nōn est.`
60. **Ps 76:0** (note 196): S1.
    **Apply:** `Ps.76.0` la: `‘in Assyriōs’ Castelliō ex Græcō addit; Hebraicē nōn est.` → `‘in Assyriōs’ Castelliō ex Græcō addit; in Hebræō nōn est.`
61. **Ps 80:0** (note 198): S1.
    **Apply:** `Ps.80.0` la: `‘dē Assyriīs’ Castelliō ex Græcō addit; Hebraicē nōn est.` → `‘dē Assyriīs’ Castelliō ex Græcō addit; in Hebræō nōn est.`
62. **Ps 91:0** (note 199): S1.
    **Apply:** `Ps.91.0` la: `Titulum Castelliō ex Græcō addit; Hebraicē nūllus est.` → `Titulum Castelliō ex Græcō addit; in Hebræō nūllus est.`
63. **Ps 93:0** (note 200): S1.
    **Apply:** `Ps.93.0` la: `Titulum Castelliō ex Græcō addit; Hebraicē nūllus est.` → `Titulum Castelliō ex Græcō addit; in Hebræō nūllus est.`
64. **Ps 94:0** (note 201): S1.
    **Apply:** `Ps.94.0` la: `Titulum Castelliō ex Græcō addit; Hebraicē nūllus est.` → `Titulum Castelliō ex Græcō addit; in Hebræō nūllus est.`
65. **Ps 95:0** (note 202): S1.
    **Apply:** `Ps.95.0` la: `Titulum Castelliō ex Græcō addit; Hebraicē nūllus est.` → `Titulum Castelliō ex Græcō addit; in Hebræō nūllus est.`
66. **Ps 96:0** (note 203): S1.
    **Apply:** `Ps.96.0` la: `Titulum Castelliō ex Græcō addit; Hebraicē nūllus est.` → `Titulum Castelliō ex Græcō addit; in Hebræō nūllus est.`
67. **Ps 97:0** (note 204): S1.
    **Apply:** `Ps.97.0` la: `Titulum Castelliō ex Græcō addit; Hebraicē nūllus est.` → `Titulum Castelliō ex Græcō addit; in Hebræō nūllus est.`
68. **Ps 98:0** (note 206): S1.
    **Apply:** `Ps.98.0` la: `‘Dāvīdis’ Castelliō ex Græcō addit; Hebraicē nōn est.` → `‘Dāvīdis’ Castelliō ex Græcō addit; in Hebræō nōn est.`
69. **Ps 99:0** (note 207): S1.
    **Apply:** `Ps.99.0` la: `Titulum Castelliō ex Græcō addit; Hebraicē nūllus est.` → `Titulum Castelliō ex Græcō addit; in Hebræō nūllus est.`
70. **Ps 100:0** (note 208): S1.
    **Apply:** `Ps.100.0` la: `‘Dāvīdis’ Castelliō ex Græcō addit; Hebraicē nōn est.` → `‘Dāvīdis’ Castelliō ex Græcō addit; in Hebræō nōn est.`
71. **Ps 103:0** (note 210): S1.
    **Apply:** `Ps.103.0` la: `‘cantiō’ Castelliō ex Græcō addit; Hebraicē nōn est.` → `‘cantiō’ Castelliō ex Græcō addit; in Hebræō nōn est.`
72. **Ps 104:0** (note 211): S1.
    **Apply:** `Ps.104.0` la: `Titulum Castelliō ex Græcō addit; Hebraicē nūllus est.` → `Titulum Castelliō ex Græcō addit; in Hebræō nūllus est.`
73. **Ps 107:0** (note 215): S1.
    **Apply:** `Ps.107.0` la: `Titulum Castelliō ex Græcō addit; Hebraicē nūllus est.` → `Titulum Castelliō ex Græcō addit; in Hebræō nūllus est.`
74. **Ps 114:0** (note 217): S1.
    **Apply:** `Ps.114.0` la: `Titulum Castelliō ex Græcō addit; Hebraicē nūllus est.` → `Titulum Castelliō ex Græcō addit; in Hebræō nūllus est.`
75. **Ps 116:0** (note 218): S1.
    **Apply:** `Ps.116.0` la: `Titulum Castelliō ex Græcō addit; Hebraicē nūllus est.` → `Titulum Castelliō ex Græcō addit; in Hebræō nūllus est.`
76. **Ps 117:0** (note 219): S1.
    **Apply:** `Ps.117.0` la: `Titulum Castelliō ex Græcō addit; Hebraicē nūllus est.` → `Titulum Castelliō ex Græcō addit; in Hebræō nūllus est.`
77. **Ps 118:0** (note 220): S1.
    **Apply:** `Ps.118.0` la: `Titulum Castelliō ex Græcō addit; Hebraicē nūllus est.` → `Titulum Castelliō ex Græcō addit; in Hebræō nūllus est.`
78. **Ps 119:0** (note 221): S1.
    **Apply:** `Ps.119.0` la: `Titulum Castelliō ex Græcō addit; Hebraicē nūllus est.` → `Titulum Castelliō ex Græcō addit; in Hebræō nūllus est.`
79. **Ps 136:0** (note 223): S1.
    **Apply:** `Ps.136.0` la: `Titulum Castelliō ex Græcō addit; Hebraicē nūllus est.` → `Titulum Castelliō ex Græcō addit; in Hebræō nūllus est.`
80. **Ps 137:0** (note 224): S1.
    **Apply:** `Ps.137.0` la: `Titulum Castelliō ex Græcō addit; Hebraicē nūllus est.` → `Titulum Castelliō ex Græcō addit; in Hebræō nūllus est.`
81. **Ps 138:0** (note 225): S1.
    **Apply:** `Ps.138.0` la: `‘cantiō Haggæī et Zacharīæ’ Castelliō ex Græcō addit; Hebraicē nōn est.` → `‘cantiō Haggæī et Zacharīæ’ Castelliō ex Græcō addit; in Hebræō nōn est.`
82. **Ps 139:0** (note 226): S1.
    **Apply:** `Ps.139.0` la: `‘Zacharīæ, cum essent dispersī’ Castelliō ex Græcō addit; Hebraicē nōn est.` → `‘Zacharīæ, cum essent dispersī’ Castelliō ex Græcō addit; in Hebræō nōn est.`
83. **Ps 143:0** (note 227): S1.
    **Apply:** `Ps.143.0` la: `‘cum eum … fīlius’ Castelliō ex Græcō addit; Hebraicē nōn est.` → `‘cum eum … fīlius’ Castelliō ex Græcō addit; in Hebræō nōn est.`
84. **Ps 145:13** (note 229): S1.
    **Apply:** `Ps.145.13` la: `Versiōnēs antīquæ addunt ‘Fidēlis Dominus in omnibus verbīs suīs, et sānctus in omnibus operibus suīs’, versum litteræ נ, quī Hebraicē dēest.` → `Versiōnēs antīquæ addunt ‘Fidēlis Dominus in omnibus verbīs suīs, et sānctus in omnibus operibus suīs’, versum litteræ נ, quī in Hebræō dēest.`
85. **Ps 146:0** (note 230): S1.
    **Apply:** `Ps.146.0` la: `‘Haggæī et Zacharīæ’ Castelliō ex Græcō addit; Hebraicē nōn est.` → `‘Haggæī et Zacharīæ’ Castelliō ex Græcō addit; in Hebræō nōn est.`
86. **Ps 147:0** (note 231): S1.
    **Apply:** `Ps.147.0` la: `Titulum Castelliō ex Græcō addit; Hebraicē nūllus est.` → `Titulum Castelliō ex Græcō addit; in Hebræō nūllus est.`
87. **Ps 148:0** (note 232): S1.
    **Apply:** `Ps.148.0` la: `‘Haggæī et Zacharīæ’ Castelliō ex Græcō addit; Hebraicē nōn est.` → `‘Haggæī et Zacharīæ’ Castelliō ex Græcō addit; in Hebræō nōn est.`
88. **Prov 3:28** (note 233): S1.
    **Apply:** `Prov.3.28` la: `‘nescīs … pariet’ Castelliō ex Græcō addit; Hebraicē nōn est.` → `‘nescīs … pariet’ Castelliō ex Græcō addit; in Hebræō nōn est.`
89. **Prov 4:10** (note 234): S1.
    **Apply:** `Prov.4.10` la: `‘ut multās … viās’ Castelliō ex Græcō addit; Hebraicē nōn est.` → `‘ut multās … viās’ Castelliō ex Græcō addit; in Hebræō nōn est.`
90. **Prov 4:27** (note 235): S1.
    **Apply:** `Prov.4.27` la: `‘Dextrās … prōmovēbit’ Castelliō ex Græcō addit, ut Vulgāta; Hebraicē nōn est.` → `‘Dextrās … prōmovēbit’ Castelliō ex Græcō addit, ut Vulgāta; in Hebræō nōn est.`
91. **Prov 6:8** (note 236): S1.
    **Apply:** `Prov.6.8` la: `‘Aut apem … prōmōvit’ Castelliō ex Græcō addit; Hebraicē nōn est.` → `‘Aut apem … prōmōvit’ Castelliō ex Græcō addit; in Hebræō nōn est.`
92. **Prov 6:11** (note 237): S1.
    **Apply:** `Prov.6.11` la: `‘Sīn autem … cursor’ Castelliō ex Græcō addit, ut Vulgāta; Hebraicē nōn est.` → `‘Sīn autem … cursor’ Castelliō ex Græcō addit, ut Vulgāta; in Hebræō nōn est.`
93. **Prov 9:6** (note 238): S1.
    **Apply:** `Prov.9.6` la: `‘æternumque … vīvātis’ Castelliō ex Græcō addit; Hebraicē nōn est.` → `‘æternumque … vīvātis’ Castelliō ex Græcō addit; in Hebræō nōn est.`
94. **Prov 9:12** (note 239): S1.
    **Apply:** `Prov.9.12` la: `‘Fīlius … sterilitātem’ Castelliō ex Græcō addit (Septuāgintā 10:4 et 9:12); Hebraicē nōn est.` → `‘Fīlius … sterilitātem’ Castelliō ex Græcō addit (Septuāgintā 10:4 et 9:12); in Hebræō nōn est.`
95. **Prov 9:18** (note 240): S1.
    **Apply:** `Prov.9.18` la: `‘Vērum … cōnsequāre’ Castelliō ex Græcō addit; Hebraicē nōn est.` → `‘Vērum … cōnsequāre’ Castelliō ex Græcō addit; in Hebræō nōn est.`
96. **Prov 17:16** (note 243): S1.
    **Apply:** `Prov.17.16` la: `‘Quī altam … in mala’ Castelliō ex Græcō addit, ut Vulgāta; Hebraicē nōn est.` → `‘Quī altam … in mala’ Castelliō ex Græcō addit, ut Vulgāta; in Hebræō nōn est.`
97. **Prov 22:9** (note 244): S1.
    **Apply:** `Prov.22.9` la: `‘Victōriam … accipientium’ Castelliō ex Græcō addit, ut Vulgāta; Hebraicē nōn est.` → `‘Victōriam … accipientium’ Castelliō ex Græcō addit, ut Vulgāta; in Hebræō nōn est.`
98. **Prov 23:30** (note 245): S1.
    **Apply:** `Prov.23.30` la: `‘Nōlīte … versāminī’ Castelliō ex Græcō addit, ‘et sē probē gerentibus’ ex Hebræō 23:31 hūc trānsferēns; Hebraicē hīc nōn est.` → `‘Nōlīte … versāminī’ Castelliō ex Græcō addit, ‘et sē probē gerentibus’ ex Hebræō 23:31 hūc trānsferēns; in Hebræō hīc nōn est.`
99. **Prov 24:22** (note 246): S1.
    **Apply:** `Prov.24.22` la: `‘Præcepta … corrige’ Castelliō ex Græcō addit (Septuāgintā 24:22a–f); Hebraicē nōn est.` → `‘Præcepta … corrige’ Castelliō ex Græcō addit (Septuāgintā 24:22a–f); in Hebræō nōn est.`
100. **Prov 25:10** (note 247): S1.
    **Apply:** `Prov.25.10` la: `‘Grātia … īnfāmis’ Castelliō ex Græcō addit, ut Vulgāta; Hebraicē nōn est.` → `‘Grātia … īnfāmis’ Castelliō ex Græcō addit, ut Vulgāta; in Hebræō nōn est.`
101. **Prov 25:22** (note 248): S1.
    **Apply:** `Prov.25.22` la: `‘Ut tinea … lædit’ Castelliō ex Græcō addit, ut Vulgāta (Septuāgintā et Vulgāta 25:20); Hebraicē nōn est.` → `‘Ut tinea … lædit’ Castelliō ex Græcō addit, ut Vulgāta (Septuāgintā et Vulgāta 25:20); in Hebræō nōn est.`
102. **Prov 27:21** (note 249): S1.
    **Apply:** `Prov.27.21` la: `‘Improbī … studet’ Castelliō ex Græcō addit, ut Vulgāta; Hebraicē nōn est.` → `‘Improbī … studet’ Castelliō ex Græcō addit, ut Vulgāta; in Hebræō nōn est.`
103. **Lam 1:0** (note 266): S1; S10: the caller before the punctuation, as the other 310.
    **Apply:** `Lam.1.0` la: `:\f + \fr 1:0 \ft Hoc prooemium Castelliō ex Græcō et Vulgātā addit; Hebraicē nūllum est.\f*` → `\f + \fr 1:0 \ft Hoc prooemium Castelliō ex Græcō et Vulgātā addit; in Hebræō nūllum est.\f*:`
104. **Ezek 20:15** (note 268): S1.
    **Apply:** `Ezek.20.15` la: `‘iīs’ Castelliō ex Græcō et Vulgātā addit; Hebraicē nōn est.` → `‘iīs’ Castelliō ex Græcō et Vulgātā addit; in Hebræō nōn est.`
105. **Ezek 40:43** (note 274): S1.
    **Apply:** `Ezek.40.43` la: `‘Suprā … ātrium’ Castelliō ex Græcō addit; Hebraicē nōn est.` → `‘Suprā … ātrium’ Castelliō ex Græcō addit; in Hebræō nōn est.`
106. **Ezek 43:7** (note 277): S1.
    **Apply:** `Ezek.43.7` la: `‘vidēs’ Castelliō ex Græcō addit; Hebraicē nōn est.` → `‘vidēs’ Castelliō ex Græcō addit; in Hebræō nōn est.`
107. **Dan 3:23** (note 280): S1; S2 (decision 80); S10: the caller before the punctuation, as the other 310.
    **Apply:** `Dan.3.23` la: `,\f + \fr 3:23 \ft ‘ambulābant … in omnia sæcula’ (ūsque ad ‘cujus clēmentia dūret in omnia sæcula’) Castelliō ex Græcō et Vulgātā addit (Vulgāta 3:24–90: Precātiō Āzarīæ et Hymnus trium puerōrum); Chaldaicē nōn est.\f*` → `\f + \fr 3:23 \ft ‘ambulābant … in omnia sæcula’ (usque ad ‘cujus clēmentia dūret in omnia sæcula’) Castelliō ex Græcō et Vulgātā addit (Vulgāta 3:24–90: Precātiō Āzarīæ et Hymnus trium puerōrum); in Chaldæō nōn est.\f*,`
108. **Dan 3:30** (note 282): S1.
    **Apply:** `Dan.3.30` la: `‘et omnibus Jūdæīs … præsidēre jussit’ Castelliō ex Græcō addit; Chaldaicē nōn est.` → `‘et omnibus Jūdæīs … præsidēre jussit’ Castelliō ex Græcō addit; in Chaldæō nōn est.`
109. **1Esd 1:38** (note 298): S1.
    **Apply:** `1Esd.1.38` la: `Græcē Jōācimus prīmātēs vīnxit et frātrem Zaracēn comprehēnsum ex Ægyptō redūxit; Castelliō ut Paral. II 36:4.` → `In Græcō Jōācimus prīmātēs vīnxit et frātrem Zaracēn comprehēnsum ex Ægyptō redūxit; Castelliō ut Paral. II 36:4.`
110. **1Esd 8:5** (note 302): S1.
    **Apply:** `1Esd.8.5` la: `Castelliō in margine sē hoc ex Esdr. 7:9 adjēcisse dīcit; Græcē nōn est.` → `Castelliō in margine sē hoc ex Esdr. 7:9 adjēcisse dīcit; in Græcō nōn est.`
111. **1Esd 9:50** (note 303): S1.
    **Apply:** `1Esd.9.50` la: `Græcē Attharatēs Esdræ et Lēvītīs dīcit; Castelliō in margine sē hoc ex Neh. 8:9 corrēxisse dīcit, ubi Nehemīās, quī īdem est Atersātha, et Esdrās et Lēvītæ populum monent.` → `In Græcō Attharatēs Esdræ et Lēvītīs dīcit; Castelliō in margine sē hoc ex Neh. 8:9 corrēxisse dīcit, ubi Nehemīās, quī īdem est Atersātha, et Esdrās et Lēvītæ populum monent.`
112. **Bar 3:3** (note 324): S1.
    **Apply:** `Bar.3.3` la: `Græcē et Vulgāta ‘mortuōrum’; Castelliō in margine: ‘calamitōsōrum, et pæne exstīnctōrum’.` → `In Græcō et in Vulgātā ‘mortuōrum’; Castelliō in margine: ‘calamitōsōrum, et pæne exstīnctōrum’.`
113. **Bar 3:36** (note 325): S1.
    **Apply:** `Bar.3.36` la: `Vulgāta ‘vīsus est … conversātus est’, virīlī genere, dē Deō; Græcē subjectum nōn exprimitur; Castelliō ‘quæ … versāta est’, dē scientiæ viā.` → `Vulgāta ‘vīsus est … conversātus est’, virīlī genere, dē Deō; in Græcō subjectum nōn exprimitur; Castelliō ‘quæ … versāta est’, dē scientiæ viā.`
114. **EpJer 1:2** (note 327): S1.
    **Apply:** `EpJer.1.2` la: `Græcē et Vulgāta ‘generātiōnēs septem’; Castelliō in margine: ‘sæculum vocat decem annōs’.` → `In Græcō et in Vulgātā ‘generātiōnēs septem’; Castelliō in margine: ‘sæculum vocat decem annōs’.`
115. **Sus 1:45** (note 329): S1.
    **Apply:** `Sus.1.45` la: `Græcē et Vulgāta ‘spīritum sānctum’; Castelliō ‘animum’.` → `In Græcō et in Vulgātā ‘spīritum sānctum’; Castelliō ‘animum’.`
116. **1Macc 8:8** (note 334): S1.
    **Apply:** `1Macc.8.8` la: `Græcē et in Vulgātā ‘Indiam et Mēdiam’; Castelliō in margine: ‘Et in Græcō et in Latīnō legitur Indiam et Mēdiam: sed est locus aliōquī corruptus, et hoc cum omnēs, tum Līviī refellit historia.’ Apud Līvium (38, 39) Eumenī dantur Lycāonia, Milyas, Lȳdia.` → `In Græcō et in Vulgātā ‘Indiam et Mēdiam’; Castelliō in margine: ‘Et in Græcō et in Latīnō legitur Indiam et Mēdiam: sed est locus aliōquī corruptus, et hoc cum omnēs, tum Līviī refellit historia.’ Apud Līvium (38, 39) Eumenī dantur Lycāonia, Milyas, Lȳdia.`
117. **1Macc 10:30** (note 335): S1.
    **Apply:** `1Macc.10.30` la: `Castelliō in margine sē hoc verbum (‘Trānsjordānīnæ’) ex Jōsēphō adjēcisse dīcit. Græcē et in Vulgātā trēs præfectūræ sunt Jūdææ ‘ex Samarīā et Galilæā’ additæ, quās 11:34 nōminat Aphærema, Lyddam, Rāmātham.` → `Castelliō in margine sē hoc verbum (‘Trānsjordānīnæ’) ex Jōsēphō adjēcisse dīcit. In Græcō et in Vulgātā trēs præfectūræ sunt Jūdææ ‘ex Samarīā et Galilæā’ additæ, quās 11:34 nōminat Aphærema, Lyddam, Rāmātham.`
118. **2Macc 4:40** (note 339): S1.
    **Apply:** `2Macc.4.40` la: `Græcē nōmen virī est, ‘Tyrannus’; Castelliō ut Vulgāta.` → `In Græcō nōmen virī est, ‘Tyrannus’; Castelliō ut Vulgāta.`
119. **2Macc 12:24** (note 340): S1.
    **Apply:** `2Macc.12.24` la: `Græcē et Vulgāta ‘Dōsitheus’, īdem quī 12:19 cum Sōsipatrō dux est.` → `In Græcō et in Vulgātā ‘Dōsitheus’, īdem quī 12:19 cum Sōsipatrō dux est.`
120. **2Macc 12:36** (note 341): S1.
    **Apply:** `2Macc.12.36` la: `Græcē et Vulgāta ‘illīs quī cum Esdrim erant’; Castelliō Gorgiæ mīlitēs facit, quōs Jūdās 12:37 adgreditur.` → `In Græcō et in Vulgātā ‘illīs quī cum Esdrim erant’; Castelliō Gorgiæ mīlitēs facit, quōs Jūdās 12:37 adgreditur.`

## 5. One form for one thing (S2, S3, S5–S10, *occīdit*)

**Decision:** accept (Nathan, 2026-12-19, "Accept all"); applied
121. **Lev 11:21** (note 21): S8: the ketiv/qere formula of 2 Kgs 16:6 and Ps 100:3.
    **Apply:** `Lev.11.21` la: `Hebraicē אֲשֶׁר־לוֹ כְרָעַיִם, ‘quæ crūra habent’; Castelliō לא, ‘nōn’, legit, ut scrīptum est.` → `Hebraicē scrīptum est אֲשֶׁר־לא כְרָעַיִם, ‘quæ nōn habent crūra’; legitur לוֹ, ‘quæ habent’. Castelliō scrīptum sequitur.`
122. **1Sam 17:50** (note 51): E: occīdere for וַיַּךְ (killed), as the story says.
    **Apply:** `1Sam.17.50` la: `Sam. II 21:19 Elehānān Goliathum Gethæum vincit; Paral. I 20:5 Goliathī frātrem.` → `Sam. II 21:19 Elehānān Goliathum Gethæum occīdit; Paral. I 20:5 Goliathī frātrem.`
123. **2Sam 21:19** (note 72): E: occīdere.
    **Apply:** `2Sam.21.19` la: `Sīc Hebraicē; Sam. I 17:50 Dāvīd Goliathum vincit, et Paral. I 20:5 Elehānān Goliathī frātrem.` → `Sīc Hebraicē; Sam. I 17:50 Dāvīd Goliathum occīdit, et Paral. I 20:5 Elehānān Goliathī frātrem.`
124. **2Kgs 8:26** (note 86): S10: the caller before the punctuation, as the other 310.
    **Apply:** `2Kgs.8.26` la: `.\f + \fr 8:26 \ft Sīc Hebraicē (בַּת־עָמְרִי), id est neptem; 8:18 Achābī fīlia est.\f*` → `\f + \fr 8:26 \ft Sīc Hebraicē (בַּת־עָמְרִי), id est neptem; 8:18 Achābī fīlia est.\f*.`
125. **1Chr 20:5** (note 116): E: occīdere.
    **Apply:** `1Chr.20.5` la: `Hebraicē אֶת־לַחְמִי אֲחִי גָּלְיָת: frātris nōmen est לַחְמִי, prō quō Castelliō ‘Bēthlehemīta’ habet, ut Vulgāta. Sam. II 21:19 Elehānān Goliathum ipsum vincit.` → `Hebraicē אֶת־לַחְמִי אֲחִי גָּלְיָת: frātris nōmen est לַחְמִי, prō quō Castelliō ‘Bēthlehemīta’ habet, ut Vulgāta. Sam. II 21:19 Elehānān Goliathum ipsum occīdit.`
126. **2Chr 20:2** (note 127): S7: Hebræus, as the other notes.
    **Apply:** `2Chr.20.2` la: `Sīc Hebraicē (מֵאֲרָם); ūnus cōdex Hebraicus מֵאֱדֹם, ‘ex Idūmæā’, ut 20:10 et 22.` → `Sīc Hebraicē (מֵאֲרָם); ūnus cōdex Hebræus מֵאֱדֹם, ‘ex Idūmæā’, ut 20:10 et 22.`
127. **Ezra 2:2** (note 139): S9: as Neh 7:7 and 1 Esd 5:9.
    **Apply:** `Ezra.2.2` la: `Eadem recēnsiō Neh. 7:7–69 repetitur, nōminibus numerīsque nōnnūllīs dīversīs; sīc Hebraicē.` → `Eadem recēnsiō est Neh. 7:7–69, nōminibus numerīsque nōnnūllīs dīversīs; sīc Hebraicē.`
128. **Job 6:10** (note 163): S3.
    **Apply:** `Job.6.10` la: `Augustus hīc Deus est; Hebraicē קָדוֹשׁ, ‘Sānctus’.` → `‘Augustus’ hīc Deus est; Hebraicē קָדוֹשׁ, ‘Sānctus’.`
129. **Ps 71:22** (note 193): S3.
    **Apply:** `Ps.71.22` la: `Augustus hīc Deus est; Hebraicē קְדוֹשׁ, ‘Sānctus’.` → `‘Augustus’ hīc Deus est; Hebraicē קְדוֹשׁ, ‘Sānctus’.`
130. **Ps 78:41** (note 197): S3.
    **Apply:** `Ps.78.41` la: `Augustus hīc Deus est; Hebraicē קְדוֹשׁ, ‘Sānctus’.` → `‘Augustus’ hīc Deus est; Hebraicē קְדוֹשׁ, ‘Sānctus’.`
131. **Isa 10:17** (note 255): S3.
    **Apply:** `Isa.10.17` la: `Augustus hīc Deus est; Hebraicē קְדוֹשׁוֹ, ‘Sānctus ejus’.` → `‘Augustus’ hīc Deus est; Hebraicē קְדוֹשׁוֹ, ‘Sānctus ejus’.`
132. **Hos 14:2** (note 288): S5.
    **Apply:** `Hos.14.2` la: `Græcē est ‘frūctum labrōrum nostrōrum’ prō ‘taurīs’, ut Hebr. 13:15; Castelliō in annotātiōnibus grātiārum āctiōnem intellegit, quam nōs prō taurīs lībēmus.` → `Septuāgintā habent ‘frūctum labrōrum nostrōrum’ prō ‘taurīs’, ut Hebr. 13:15; Castelliō in annotātiōnibus grātiārum āctiōnem intellegit, quam nōs prō taurīs lībēmus.`
133. **Wis 1:1** (note 319): S2 (decision 80); S6.
    **Apply:** `Wis.1.1` la: `Castelliō in admonitiōne ad lēctōrēs hunc librum, quī Hebraicē nōn exstat, ex Græcō sē trānstulisse dīcit; quæ autem amplius in Latīnō invēnit, ea interseruit et litterā L notāvit, ūsque ad G, quā ad Græcum redītur. Notæ ūndecim locīs stant, ā 1:15 ad 17:6; hīc omittuntur, in textū, ut impressus est, servantur.` → `Castelliō in admonitiōne ad lēctōrēs hunc librum, quī Hebraicē nōn exstat, ex Græcō sē trānstulisse dīcit; quæ autem amplius in Latīnō invēnit, ea interseruit et litterā L notāvit, usque ad G, quā ad Græcum redītur. Notæ ūndecim locīs stant, ā 1:15 ad 17:6; hīc omittuntur; in textū, ut impressus est, servantur.`
134. **EpJer 1:1** (note 326): S2 (decision 80); S6.
    **Apply:** `EpJer.1.1` la: `Castelliō tōtī epistulæ notam G. L. præposuit: Græcē et Latīnē exstat, nōn Hebraicē. In admonitiōne ad lēctōrēs eam ex Græcō sē trānstulisse dīcit; quæ autem amplius in Latīnō invēnit, ea interseruit et litterā L notāvit, ūsque ad G, quā ad Græcum redītur: hīc ūnō locō, 1:33. Notæ hīc omittuntur, in textū, ut impressus est, servantur.` → `Castelliō tōtī epistulæ notam G. L. præposuit: Græcē et Latīnē exstat, nōn Hebraicē. In admonitiōne ad lēctōrēs eam ex Græcō sē trānstulisse dīcit; quæ autem amplius in Latīnō invēnit, ea interseruit et litterā L notāvit, usque ad G, quā ad Græcum redītur: hīc ūnō locō, 1:33. Notæ hīc omittuntur; in textū, ut impressus est, servantur.`
135. **Sus 1:1** (note 328): S2 (decision 80); S6.
    **Apply:** `Sus.1.1` la: `Castelliō hanc historiam et sequentem (Bēlum et Dracōnem) Daniēlis capita 13 et 14 facit, ut ēditiō Lipsiēnsis; eīs notam G. L. præposuit, ūsque ad H. ante Ōsēam: Græcē et Latīnē exstant, nōn Hebraicē. In admonitiōne ad lēctōrēs Daniēlis partem, quæ Hebraicē nōn exstat, ex Græcō sē trānstulisse dīcit. Nota hīc omittitur, in textū, ut impressus est, servātur.` → `Castelliō hanc historiam et sequentem (Bēlum et Dracōnem) Daniēlis capita 13 et 14 facit, ut ēditiō Lipsiēnsis; eīs notam G. L. præposuit, usque ad H. ante Ōsēam: Græcē et Latīnē exstant, nōn Hebraicē. In admonitiōne ad lēctōrēs Daniēlis partem, quæ Hebraicē nōn exstat, ex Græcō sē trānstulisse dīcit. Nota hīc omittitur; in textū, ut impressus est, servātur.`
136. **Bel 1:1** (note 330): S2 (decision 80).
    **Apply:** `Bel.1.1` la: `Castelliō hanc historiam Daniēlis caput 14 facit, ut ēditiō Lipsiēnsis; nota G. L. ante Sūsannam posita hūc quoque pertinet, ūsque ad H. ante Ōsēam: Græcē et Latīnē exstat, nōn Hebraicē. In admonitiōne ad lēctōrēs eam ex Græcō sē trānstulisse dīcit.` → `Castelliō hanc historiam Daniēlis caput 14 facit, ut ēditiō Lipsiēnsis; nota G. L. ante Sūsannam posita hūc quoque pertinet, usque ad H. ante Ōsēam: Græcē et Latīnē exstat, nōn Hebraicē. In admonitiōne ad lēctōrēs eam ex Græcō sē trānstulisse dīcit.`

## 6. Two notes to add

**Decision:** accept (Nathan, 2026-12-19, "Accept all"); applied

137. **Matt 1:8** *Jorāmus Ozīam*: Uzziah is Azariah in Kings. The genealogy's neighbours have the note (1:7 *Ābīās
   est Ābīamus*, 1:11 *Jechonīās est Jōāchin*), and so has 2 Chr 26:1 (*Ozīās est Āzarīās*), in the same words.
    **Decision:** accept (Nathan, 2026-12-19, "add the Matt 1:8 Ozias note"); applied
    **Apply:** `Matt.1.8` la: `Jorāmus Ozīam.` → `Jorāmus Ozīam\f + \fr 1:8 \ft Ozīās est Āzarīās (Rēg. II 14:21; 15:1–7).\f*.`
138. **Gen 44:2** *scyphum suum aureum*: the Hebrew's silver cup, and Castellio's own 44:6 *scyphum argenteum*. The
   note was dropped 2026-11-19 as "a material" (`notes-minor.md` item 2). On 2026-12-12 Exod 28:24's note (gold chains,
   *argenteās*) was restored "as Gen 44:2's gold cup is" (`gen-exod-audit-rulings.md` item 18), but Gen 44:2 had none:
   the reader of `claims-001-160.md` found the mismatch. Both are the book contradicting itself (Exod 28:14 *ex aurō
   pūrō*), which decision 88 notes. **Recommendation: restore it**, as `gen-notes.md` item 6 wrote it; the other way is
   to drop Exod 28:24's note again.
    **Apply:** `Gen.44.2` la: `scyphum suum aureum.` → `scyphum suum aureum\f + \fr 44:2 \ft Hebraicē גְּבִיעַ הַכֶּסֶף, ‘scyphum argenteum’.\f*.`

## 7. Checked and left

- *mīllibus* (Ps 60:0): the text's own spelling (*mīllia* 47×, *mīllibus*).
- *Malāchīam* (4 Esd 1:1): the book's own title, *Malāchīās*.
- *ad lēctōrem* (4 Esd 1:1) against *ad lēctōrēs* (the other head notes): right both ways. 4 Esdras has its own
  *ADMONITIO AD LECTOREM de IIII. Libro Esdræ*; the rest cite the general *Ad lectores admonitio* (1573 canvas 16).
- 2 Chr 27:8 and 36:11 *‘vīcēsimō quīntō’*, *‘vīcēsimō prīmō’*, and Esth 8:9: the Hebrew glossed in the verse's own
  construction (*annō ætātis … decimō quīntō*).
- 1 Kgs 2:28 *‘ad Absālōmum’*: the verse's own *ad Adōnīam … inclīnāsset*.
- *Græcē κάμηλος* (Matt 19:24 and its parallels): the dictionary form, where the TR has κάμηλον; the brief's model.
- 2 Sam 23:8, 1 Chr 4:41: the Hebrew quoted as read (the qere), not as written; Lev 11:21 and 2 Kgs 16:6, where the
  difference is the point, say so (§5).
- Gen 32:29, Exod 2:22, 1 Kgs 2:12 (*ex Græcō addit*) and 2 Chr 33:13 (*ex Vulgātā*): the words are not in Brenton's
  LXX, and the Clementine Vulgate prints the Prayer of Manasseh in its appendix; the notes report what Castellio's own
  *G.* / *L.* marks claim, as `claims-001-160.md` records. True as reports of his marks.
- Parallel passages: Samuel and Kings against Chronicles, 2 Sam 22 / Ps 18, Ps 14 / 53, 2 Kgs 18–20 / Isa 36–39,
  1 Chr 16 / Ps 96 and 105, Ezra 2 / Neh 7 / 3 Esd 5, 1 Chr 9 / Neh 11, the Synoptics: where one has a note on a
  difference both share, so has the other, except Matt 1:8 (§6).
- The New Testament's *Cōdicēs antīquiōrēs* notes: their Greek is in the SBLGNT, their Latin read; no change but the
  two in §1 and §2.
