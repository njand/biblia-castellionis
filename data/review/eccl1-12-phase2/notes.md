# Ecclesiastes 1–12: light notes (Old Testament search)

Built 2026-12-03 in phase 2 of decision 85 (PLAN.md §4), beside `propose`, by the process in `../ot-notes-process.md`
(decisions 1A–4A) with decision 88's bar, on the model of `../prov1-31-phase2/notes-a.md`, under `notes-brief.md`. Kind A
when the NRSVue and the BSB both leave the Hebrew for an ancient version and Castellio keeps it; kinds B and C where his
reading or his text departs from the Hebrew against the NRSVue, the BSB and the Hebrew agreeing, and nobody calls the
passage uncertain. Ecclesiastes has no *G.*/*L.*/*H.* marks, so no additions to note. One reader for chapters 1–12 in
the KJV's numbering. Latin quoted from `text/draft/ECC.preview.usfm` as it stood before r2's merge (r1's 1–6 merged);
the Apply lines are to be rechecked by Claude after the merge (`python -m pipeline review check
data/review/eccl1-12-phase2/notes.md --to text/draft/ECC.preview.usfm`). 

**Sources read:**
- `../eccl-notes-candidates.md` (`python -m pipeline notes Eccl`): the BSB *against MT* 2:25, 8:10, 9:2; numbers 4:3,
  4:8, 4:12, 4:15, 6:6; no short verse; no marks.
- 1738's 65 footnotes (`%` rows of `data/witnesses/read-1738/Eccl1-12.tsv`, leaves 743–751), `../eccl1-12-transcription.md`
  (§ For phase 2: the asterisks at 3:1, 3:11, 8:10), `../eccl1-12-draft-fixes.md`, r1's list for the notes reader
  (`r1.md`).
- **1554** (Basel, Oporinus; MDZ bsb10196330): the text on canvases 381–385 (hOCR cached in `sources/mdz-1554/`), the
  annotations on canvas 842 (hOCR cached), the search API; crops read: `z842-eccl-arg.jpg`, `z842-eccl3-8.jpg`,
  `z842-eccl8_10.jpg` (the annotations), `z382-eccl3_1.jpg`, `z382-eccl3_11.jpg`, `z382-eccl3_18.jpg`,
  `z385-eccl12_1-7.jpg` (the text and its margins). **1573** (Basel, Perna; bsb10141277): the hOCR of canvases
  440–445 (`sources/mdz-1573/`); crops `z441-eccl3_1.jpg`, `z441-eccl3_11.jpg`, `z441-eccl-annot.jpg`,
  `z443-eccl8_10.jpg`.

- **Every BSB footnote** of 1–12 (`sources/parallel/bsb/files/22-ECCengbsb.usfm`, sixteen): those naming a version are
  2:25, 8:10, 9:2; the rest are "Or …" and "Hebrew …" glosses (1:1, 1:2, 3:19, 5:6, 6:7, 7:9, 7:18, 9:9, 10:16, 11:5,
  11:10, 12:10, 12:11).
- **The NRSVue** (Bible Gateway, read 2026-12-03, not stored), all footnotes of chapters 1–12 in three pages (1–4, 5–8,
  9–12) and 3:11 and 6–7 again: 1:8 (Or *words*), 2:8 (uncertain), **2:25 ("Gk Syr: Heb *apart from me*")**, 3:15, 3:18
  (uncertain), 4:15 (two), 4:16, 5:1 (KJV numbering; "Cn"), 5:7 (uncertain), 5:9 (uncertain), 8:2, 8:8 (two), **8:10
  ("Cn: Heb *buried*"; "Gk: Heb *they were forgotten*")**, **9:2 ("Syr Compare Gk: Heb *Everything that confronts
  them is everything*"; "Gk Syr Vg: Heb lacks *and the evil*")**, 9:9 (Cn), 10:1 ("Gk Vg Syr: Meaning of Heb
  uncertain"), 12:2, 12:5, 12:6 ("Syr Vg Compare Gk: Heb *is removed*"), 12:7, 12:11 (uncertain), 12:14; chapters 6 and 7
  none, 3:11 none. The NET was not read.
- The WLC, KJV, BSB, Clementine Vulgate and Brenton's LXX (`sources/parallel/`) for every candidate below.

The yield is **one note proposed in twelve chapters**: 2:25 (§A, kind A: both moderns follow the Greek's "apart from
Him", Castellio the Hebrew's "more than I"). Ecclesiastes' Hebrew is plain where it is not obscure, and where it is
obscure the NRSVue says so. Castellio's three annotations (1554, reprinted by 1573) were found and read (§G): the one
that leaves the Hebrew, 8:10 *commendārī*, goes with the versions and both moderns, so no note (§B). Near the bar and
recommended left out (§§C, E, each with an Apply line ready): 10:17 *rēx cānōs habet* (Castellio against every version,
no doctrine), 3:11 *vītam* (a disputed word, his annotation explaining it), 12:6 his margin *Hæc quatuor ego non
intelligo* (his, 1554; printed nowhere, as Proverbs' 9:1), 9:2 and 4:13. 1738's three asterisks (3:1, 3:11, 8:10) are
the places of his three annotations; its 65 footnotes are his 1554 margins (§G). One finding for the draft fixes: 5:12
*parum* is 1554's too (§F). Check result (2026-12-03, the preview before r2's merge): `1 ok` for the proposed note; the
four "only if" lines, checked on a scratch copy as plain Apply lines: `4 ok`. Note wording checked with `pipeline latin
macron-check` (nothing to correct; *antīquæ*, *Castelliō*, *Hæc*, *præter* unknown to the tool, as always).

## A. The modern Bibles follow the Greek; Castellio keeps the Hebrew (kind A)

**Decision:** accept both, 2:25 as recommended and 10:17 against the recommendation (Nathan, 2026-12-03: "Add 10:17's note too", answering "Settle Ecclesiastes with the summary's recommendations?")

1. **2:25** *(quis enim plūs quam ego comedat aut ligūriat?)* "For who would eat or feast more than I?" The Hebrew
   כִּי מִי יֹאכַל וּמִי יָחוּשׁ חוּץ מִמֶּנִּי, "apart from me" (or "more than I"): the KJV "who else can hasten hereunto,
   more than I?", the Vulgate *Quis ita devorabit et deliciis affluet ut ego?*. The BSB "For apart from Him, who can eat
   and who can find enjoyment?" (note "Some Hebrew manuscripts, LXX, Syriac; most Hebrew manuscripts *apart from me* or
   *more than I*"); the NRSVue "for apart from him who can eat or who can have enjoyment?" ("Gk Syr: Heb *apart from
   me*"); Brenton's LXX τίς φάγεται καὶ τίς πίεται πάρεξ αὐτοῦ. So both modern Bibles leave the Hebrew for the Greek
   and the Syriac, and Castellio keeps the Hebrew, with the Vulgate and the KJV. **Castellio's own**: 1554 *quis enim
   plus quam ego comedat aut liguriat?)* (canvas 381, hOCR), as 1738 and 1750 (`../eccl-notes-candidates.md`).
   **Why it passes**: the two readings say different things about God. In the moderns' verse the enjoyment of 2:24
   comes only from God ("apart from Him"), carrying on 2:24's "from the hand of God" and leading into 2:26; in
   Castellio's it is Solomon's boast that nobody has feasted more than he, a parenthesis that looks back to 2:1–10. A
   reader with the NRSVue or the BSB meets God in the verse and finds him missing in the Latin. Both moderns agree,
   which is decision 2A's test. **Against it**: the Hebrew the KJV and the Vulgate read is Castellio's, and the sense of
   the paragraph (enjoyment is God's gift) is in 2:24 and 2:26 either way. **Recommendation (Claude): accept** (the
   form of Job 7:20 and 30:18, *Septuāgintā habent*, since the Vulgate is with Castellio here).
   **Apply:** `Eccl.2.25` la: `comedat aut ligūriat?)` → `comedat aut ligūriat\f + \fr 2:25 \ft Septuāgintā habent ‘quis enim præter eum comedet aut bibet?’, id est præter Deum.\f*?)`

2. **10:17** *Fēlīcem tē, terra, cujus et rēx cānōs habet*, kind B (§E below: the Hebrew בֶּן־חוֹרִים, "a son of nobles",
   in every version and both moderns; Castellio's own reading in 1554 and 1573). Left out by the recommendation as
   touching no plot or doctrine; accepted by Nathan. Note in the form of Prov 14:34.
   **Apply:** `Eccl.10.17` la: `cujus et rēx cānōs habet,` → `cujus et rēx cānōs habet\f + \fr 10:17 \ft Hebraicē בֶּן־חוֹרִים, ‘nōbilium fīlius’.\f*,`

## B. Readings of Castellio's against the Hebrew or the moderns: none proposed

Castellio's three annotations on single verses (§G) were each checked against the bar:

- **8:10** *commendārī in urbe* (the BSB's version note; the brief's candidate). The Hebrew וְיִשְׁתַּכְּחוּ, "and they were
  forgotten" (the KJV); Castellio reads וישתבחו, "they were praised", and says so: *וישתבחו lego cum Græco & Latino
  interprete, non וישתכחו, hoc est obliuioni tradi* (1554, canvas 842; 1573 prints it after chapter 8, canvas 443:
  §G). The BSB "and they were praised in the city" (note "Some Hebrew manuscripts, LXX, and Vulgate; most Hebrew
  manuscripts *were soon forgotten*"), the NRSVue "and they boast in the city" ("Gk: Heb *they were forgotten*"; it
  also emends *buried* to *approaching*, "Cn: Heb *buried*", where the BSB and Castellio keep the Hebrew's burial),
  Brenton's ἐπῃνέθησαν, the Vulgate *laudabantur*. Castellio goes with the versions **and** the moderns, as at Gen 4:8
  (`../ot-notes-process.md` §1): **no note**. (His annotation shows the reading deliberate, with the evidence a note
  would have cited.)
- **3:11** *quī etiam in eōrum corda ita vītam indiderit* (the brief's candidate): §E.
- **3:1** *Sua cuique rei tempestivitas*: commentary on the sense; nothing to note.

## C. Castellio's own margins in the text (12:6 and the rest)

**Decision:** as recommended (Nathan, 2026-12-03: "Add 10:17's note too", answering "Settle Ecclesiastes with the summary's recommendations?")

The brief asked whether 12:6's *Hæc quatuor ego non intelligo* is Castellio's: **yes**. 1554 prints it in the margin
beside 12:6, *e. Hęc quatuor ego non intelligo.*, its call *e* before *abrumpatur* (canvas 385, seen,
`z385-eccl12_1-7.jpg`); 1573 *n Hæc quatuor ego nó intelligo.* beside *6 Antequam* (canvas 444, hOCR); 1738 *p) Hæc
quatuor ego non intelligo.* (leaf 750). All 65 of 1738's footnotes are, as far as they were found, 1554's margins (§G):
glosses on the sense (the figures of old age, 12:2–6: *manus*, *crura*, *dentes*, *lumina*, *labra* …), morals (11:1
*Sere humido loco, hoc est liberalis esto*), and this one confession that he does not understand the silver cord, the
golden bowl, the pitcher and the wheel. Proverbs' equivalent, 9:1 *quid sint hæ columnæ, ego nescio*, was printed
nowhere (`../prov1-31-phase2/notes-a.md` §G, Nathan 2026-12-02: "none printed"). **Recommendation (Claude): no note**,
as Proverbs; the edition prints none of the glosses (brief.md), and 12:6's Latin says what the Hebrew says (the KJV's
four figures; the NRSVue's one footnote there, "Syr Vg Compare Gk: Heb *is removed*", is *abrumpātur*'s reading,
which Castellio shares with the moderns). If Nathan wants this one confession kept, as Castellio's voice at the
book's darkest image, the note would be:
**Apply (only if accepted against the recommendation):** `Eccl.12.6` la: `et conquassētur ad foveam` → `et conquassētur\f + \fr 12:6 \ft Castelliō in margine: ‘Hæc quattuor ego nōn intellegō.’\f* ad foveam`
(placed before the last figure's place word so the Apply line does not depend on r2's forms for *currus*; Claude to
move it to the verse's end after the merge if preferred).

## D. The three asterisks (3:1, 3:11, 8:10)

**Decision:** as recommended (Nathan, 2026-12-03: "Add 10:17's note too", answering "Settle Ecclesiastes with the summary's recommendations?")

They are the places of Castellio's three annotations on single verses (§G): 1738 marked each lemma and printed no
annotation. Nothing for the edition's text: the asterisks are not printed (the printed text dropped them in phase 1),
and the annotations' content is handled in §§B and E. For `docs/editions.md` (done there).

## E. Places near the bar (recommended left out)

- **3:11** *quī etiam in eōrum corda ita vītam indiderit* ("who has also so put life into their hearts"): the Hebrew
  גַּם אֶת־הָעֹלָם נָתַן בְּלִבָּם. The KJV "he hath set the world in their heart", the Vulgate *et mundum tradidit disputationi
  eorum*, the BSB "He has also set eternity in the hearts of men" (no note), the NRSVue "moreover, he has put a sense of
  past and future into their minds" (no footnote), Brenton's σύμπαντα τὸν αἰῶνα. Castellio explains his word in 1554's
  annotation (§G 3): עוֹלָם is *seculum siue æuum, quod pro uita ponitur*, since *cor uitæ fons est*, and *cap. 7.*
  speaks of the same thing with the word for life (his 7:2 *quæ vītam in eōrum corda īnsinuat*, the Hebrew וְהַחַי יִתֵּן
  אֶל־לִבּוֹ). The moderns and the old versions give four different senses (world, eternity, past and future, age): a
  disputed word, so no note by §3, though his is the only reading of the five that makes it "life".
  **Apply (only if accepted against the recommendation):** `Eccl.3.11` la: `ita vītam indiderit,` → `ita vītam\f + \fr 3:11 \ft Hebraicē הָעֹלָם, ‘sæculum’ vel ‘æternitās’; Castelliō ‘vītam’ intellegit.\f* indiderit,`
- **10:17** *Fēlīcem tē, terra, cujus et rēx cānōs habet* ("whose king has grey hair"): the Hebrew שֶׁמַּלְכֵּךְ בֶּן־חוֹרִים,
  "whose king is a son of nobles" (the KJV, the BSB "a son of nobles"; the Vulgate *rex nobilis*; Brenton's υἱὸς
  ἐλευθέρων). Castellio takes חוֹרִים as "white", hence grey hairs, the antithesis of 10:16's boy king. **Castellio's
  own**: 1554 *cuius & rex canos habet* (canvas 384, hOCR), 1573 the same (canvas 444, hOCR). Against every version
  and both moderns (the NRSVue's 10:17 not read word for word; no footnote there), and nobody calls the Hebrew
  uncertain: by §3 a kind-B candidate. But it touches no plot and no doctrine: a proverb about good government reads
  "an old king" for "a nobly born king" (Nathan, 2026-11-19: no note without plot or theological significance). The
  closest call of the book after 2:25.
  (Accepted by Nathan: §A item 2.)
- **9:2** *Eadem est jūstī fortūna et injūstī, bonī pūrīque et impūrī* (the BSB's version note): the Hebrew "to the
  good and to the clean and to the unclean" (the KJV); the BSB "for the good and the bad, for the clean and the
  unclean" ("LXX, Syriac, and Vulgate; Hebrew does not include *and the bad*"), the NRSVue the same ("Gk Syr Vg: Heb
  lacks *and the evil*"; it also takes the verse's first words from the Syriac, "Everything that confronts them is
  vanity", where the BSB keeps the Hebrew "It is the same for all", as Castellio's *Eadem est*). Kind A by decision 2A,
  but the sense is the same: the verse's pairs say one fate comes to good and bad alike, and Castellio's own *bonī et
  improbī* later in the verse (the Hebrew's כַּטּוֹב כַּחֹטֶא) says it in so many words. 1554 *boni puriq; & impuri … boni &
  improbi* (canvas 384, hOCR). Left out.
- **4:13** *Præstat puer ērudītus et sapiēns rēgī senī atque stultō*: the Hebrew יֶלֶד מִסְכֵּן וְחָכָם, "a poor and wise
  youth" (the KJV, the BSB, the Vulgate *puer pauper et sapiens*); Castellio *ērudītus* (1554 *puer eruditus & sapiens*,
  canvas 382, hOCR). The poverty of the youth is lost, but 4:14 (*ex carcere prōdit, quī rēgnet*) keeps the rise from
  low estate, and his 9:15–16 render the same word *ignōbilis*. No plot or doctrine: left out.

## F. Considered and left out

- **Numbers** (the tool's five): 4:3 *utrīsque* (both), 4:8 *sōlus, nūllum successōrem* (the Hebrew "one, and not a
  second"), 4:15 *successōrem puerum* (the Hebrew "the second child"; the NRSVue's note "Heb *the second*"): the Hebrew's
  two said otherwise. 4:12 *ūnus … duo … triplex* and 6:6 *mīlle iterumque mīlle*: as the Hebrew.
- **The NRSVue's uncertain passages and conjectures** (§3): 2:8 *prægustātōrēs atque scyphōs* (the Hebrew שִׁדָּה וְשִׁדּוֹת;
  the BSB "many concubines"; the NRSVue "Meaning of Heb uncertain"), 3:18, 5:1 (Cn), 5:7, 5:9 *rēx agrī colendī* (r1's
  flag), 9:9 (Cn), 10:1 ("Gk Vg Syr: Meaning of Heb uncertain"), 12:11 (*suntque collēctōrēs*). In each Castellio's
  Latin was read beside the BSB and the KJV: his construals of hard lines.
- **The NRSVue's other notes** (Or …, Heb …: 1:8, 3:15, 4:15, 4:16, 8:2, 8:8, 12:2, 12:5, 12:7, 12:14) and the BSB's
  (Or …, Hebrew …): wording; Castellio as one side or the other.
- **3:21** *Quis scit, hūmānī generis spīritus an sūrsum ascendat?* (the brief's candidate): "whether" it goes up, as
  the BSB ("Who knows if the spirit of man rises upward") and the NRSVue ("Who knows whether the human spirit goes
  upward"), the Vulgate (*si*) and the LXX (εἰ), against the KJV's "the spirit of man that goeth upward" (the Masoretic
  pointing הָעֹלָה). Castellio with the moderns: no note. 1554 *humani generis spiritus an sursum ascedat* (canvas 382,
  hOCR).
- **12:5** *et convenient cicādæ, et perībit appetītus* (the brief's candidate): the Hebrew וְיִסְתַּבֵּל הֶחָגָב וְתָפֵר
  הָאֲבִיּוֹנָה, the grasshopper "drags itself along" (the NRSVue; "Or *is a burden*") or "loses its spring" (the BSB) and
  "the caper berry" (both moderns) or "desire" (the KJV, as Castellio). A plant and an insect in a figure the moderns
  render differently (§2's rule on plants and animals); Castellio's *appetītus* is the KJV's. No note. 12:2–6's other
  figures: as the KJV, glossed in his margins (§C).
- **5:12** *sīve parvum sīve multum* (draft fixes §5): **1554 *siue parũ*** (canvas 382, seen, `z382-eccl5_12.jpg`), so
  *parum* is Castellio's in his lifetime as well as 1573's and 1750's; 1738 alone has *paruum*. This strengthens §5's
  recommendation; not a note matter. The margin there, 1554 *g* [*nam labor*] *cibum confi*[*cit*] (hOCR), is 1738's
  *m)*.
- **r1's list**: 4:8 *et cui labōrō ego …?* (the Hebrew's sudden first person, the KJV's "neither saith he, For whom do
  I labour"): Castellio's Latin keeps it; layout, not a note. 5:1 *vēsānōrum victimās* (the Hebrew "the sacrifice of
  fools"), 6:9 *animī prōgressiō* (the Hebrew "the wandering of desire"): as the Hebrew.
- **His construals that keep the sense**: 1:5 *anhēlat*, 1:15 *dēfectus īnfīnītī*, 2:12, 7:2 *quæ vītam in eōrum corda
  īnsinuat* (§E 3:11), 7:7, 7:14, 7:19 *deciēs magis … quam esse in rēpūblicā prīncipem*, 8:13, 10:10, 10:11, 11:10
  *adulēscentia et imperītia*, 12:12.
- **Names**: none but *Dāvīd* (1:1), *Hierosolyma* (1:1, 1:12, 1:16, 2:7, 2:9) and *Isrāēlītæ* (1:12). Nothing for
  decision 88.

## For Claude (not notes): forms noticed in passing

Read while quoting, for r2 and the merge (not checked against r2's rows): 12:6 *catēnā*, *urnā* and *currūs* are the
subjects (*catēna*, *urna*, *currus*); 10:1 *pauculā stultitia … corrumpēns* (*paucula*, subject); 9:17 *Sapientum
quiētā dicta* (*quiēta*); 7:7 *quod dēmentat injūriā sapientem* (the subject: *injūria*, the bribe of his margin *munera
quæ dantur, ut alicui fiat iniuria*); 2:4 *Magnificā opera* (r1 has *Magnifica*); the ablative *sapientiā* at 1:13,
2:19, 2:20, 7:23 and 9:15 printed *sapientia* in the preview.

## G. 1554 and 1573: Castellio's annotations on Ecclesiastes, his margins, and 1738's three asterisks

*(Written first, as found; the notes it bears on are in §§A–F.)*

**The annotations (1554, canvas 842).** *IN ECCLESIASTEM.* (so headed, *IN ECCLESI-|ASTEM.*) stands in the left column
of canvas 842, about half way down, after the last Psalms note (a gloss quoting Juvenal and Virgil on *iussa mori*),
with the side-head *De Ecclesiaste libro.*; then *EX CAP. III.* and *EX CAP. VIII.* at the top of the right column;
then *IN ECCLESIASTICVM. EX CAP. XV.* Four pieces, all seen (`z842-eccl-arg.jpg`, `z842-eccl3-8.jpg`,
`z842-eccl8_10.jpg`):

1. **On the whole book** (no lemma; 33 lines, pictorial initial *H*): *HIC Liber est de finibus bonorum, siue de uitæ
   uanitate scriptus …* The book teaches that this life is wholly vain; asked what in it is good, Solomon answers
   nothing, and, if one asks what is least bad, pleasure (*uoluptatem*), a seasoning of life granted by God; but one
   must not lose the true good chasing the empty one: all deeds will be judged, and since that does not happen in this
   life, another life is to be awaited. He wrote it, he says, *ne quis hic fallatur*, against readers who seize on one
   place (*Epulare, pota*) to excuse their licence. Commentary: (c).
2. **3:1** *Sua cuique rei tempestiuitas.)* All things have their time; this life is the time of misery, and whoever
   seeks the good in it is like one who would reap at sowing time; the harvest is the life to come, *in qua … sola
   dominabitur iustitia & ueritas*. *Quod si uitam illam non curas, indulge uoluptati.* Commentary: (c).
3. **3:11** *In eorum corda ita uitam indiderit.)* *Nam cor uitæ fons est. Quod autem uerto Vitam, in Hebræo est
   Seculum, siue æuum, quod pro uita ponitur. Nam cap. 7. de eadem re ponitur nomen quod uitam significat.* His own
   account of *vītam* for הָעֹלָם (§C below): (a)/(c), a deliberate reading of a disputed word.
4. **8:10** *Commendari in urbe.)* *וישתבחו lego cũ Græco & Latino interprete, nõ וישתכחו, hoc est obliuioni tradi.*
   (the Hebrew unpointed; ב in the first word, כ in the second, read on the zoom `z842-eccl8_10.jpg`). "I read
   *yištabbəḥû* ('they were praised') with the Greek and the Latin translator, not *yištakkəḥû*, that is, 'to be
   forgotten'." A deliberate departure from the Masoretic text, with the versions (§A below).

**1573 prints them in the text** (canvas 441, after chapter 3, under *ANNOTATIO.*: 3:1 and 3:11 word for word with
1554, each with 1573's verse number; canvas 443, after chapter 8, *ANNOTATIO.* *10 Commendari in vrbe.) וישתבחו lego cum
Græco & Latino interprete: non וישתכחו, hoc est, obliuioni tradi.*; seen, `z441-eccl-annot.jpg`, `z443-eccl8_10.jpg`).
1573 leaves out the annotation on the whole book (its *IN ECCLESIASTEM TOTVM Argumentum.*, canvas 440, is the list of
topics 1738 prints as the book's summary). Neither 1554 nor 1573 marks the lemmas in the text with an asterisk (1554
3:1 and 3:11 seen, `z382-eccl3_1.jpg`, `z382-eccl3_11.jpg`; 1573 3:1, 3:11, 8:10 seen).

**1738's three asterisks are the annotations' places.** 1738 prints an asterisk with no footnote before *SVa* (3:1),
before *in eorum corda* (3:11) and before *commendari in vrbe* (8:10) (`../eccl1-12-transcription.md`): exactly the
three lemmas of Castellio's annotations on single verses, *Sua cuique rei tempestiuitas*, *In eorum corda ita uitam
indiderit*, *Commendari in urbe*. So 1738 (or a printing it follows) marked where an annotation belonged and did not
print it, as at Ruth 3:16 (`../ruth-notes-1554.md`). This settles what the asterisks are; it was unverified for Ruth.
1738's footnote *f) Hierosolyma.* (leaf 748, no call) is the margin gloss on *ex sacro loco* in the same verse: 1554
(canvas 384, the margin *Hierosolyma.*, hOCR) and 1573 (*e Hierosolyma.*, its call *e* before *sacro*; seen). 1738
lost the call, not the asterisk's footnote.

**The margins of the 1554 text are 1738's footnotes.** 1554 prints lettered margins beside Ecclesiastes (canvases
381–385). Those read in the hOCR and the crops match 1738's footnotes word for word but for spelling (verses given by the gloss's sense and its line in the hOCR, not each call placed on the page): 4:5 *a. piger
est.*, *b. famet.* (seen, `z382-eccl3_18.jpg`: 1554 prints *famet* too, so 1738's *famet* is not 1738's own slip; for
*semet*?), 4:8 *c. cupiditate, quoniam ea ex aspectu nasci solet*, *d. prima persona pro tertia, ut Pro. 23.* (1738
adds *36*), 4:14 *e. natus rex*, 5:1 *a. Gere te prudenter*, *b. impiorum sacra Deum irritant*, 5:4–5 *c. qui quod
[vouerunt] …*, *d. scilicet [vouendo]*, 5:8 *… qui est [omnium summus] … potest cauere …*, 5:12 *cibum confi[cit …]*,
*qui non la[boret]*; 6:2 *a. suam miseriam*, 6:3 *a. Abortus.*, 6:9 *b. bonum quod cernitur & adest*, *c. quod
speratur*, *d. mortem effugere*, 7:3 *a. tristitiam sequitur lætitia*, 7:7 *b. munera quæ dantur ut alicui fiat
iniuria*, 7:9 *c. stultorum est propria*, 7:14 *[ut sciat] nihil esse in [hac vita certi … in omnem euen]tum paratus*,
8:10 *Hierosolyma*, 8:16 [*non possint dormire*, 1573], 10:4 *c. ueniam [impetrat]*, 10:9 *[grauia] munia graui [cum
labore …]*, 10:10 *e. uires sine [industria …] acumine*, 10:15 *[qui rei] gerendæ uiam … frustra la[borat]*, 11:1 *a.
Sere humido loco: hoc est liberalis esto*, 11:2 *b. multis.*, *[c.] fieri potest ut tu quoque aliquando egeas*, *d. dum
abundas largire*, 11:3 *e. Mortuus largiri non poteris, ut lapsa arbor iam nequit in quam uelit partem ferri*, 11:4
*f. qui ideo benigne non facit, quia futura ignorat, perinde facit ac si quis uenti aut nubis metu serere aut metere
dubitet* (1738 *meter*, its slip); and the figures of old age, 12:2–6, seen (`z385-eccl12_1-7.jpg`): *a. senio
cæcutias. b. tibi caligantes lachryment oculi. c. manus. d. crura. e. dentes. f. lumina. g. labra. h. dentibus parũ
mandentibus. a. galli, hoc est parum dormiet. b. instrumẽta uocis. c. canities. d. stridula & querula uox. **e. Hęc
quatuor ego non intelligo.*** (the call *e* before *abrumpatur*, 12:6), and 12:13 *Totius libri conclusio. Redde[n]da
omniũ ratio est, sed in altera uita. Nám id in hac uita nó fieri, demonstratum est.* (hOCR). 1573 prints the same
glosses (12:6 *n Hæc quatuor ego nó intelligo.* beside *6 Antequam*, hOCR; 3:11 *a per omnẽ vitam suam.*, seen). Not
every one of the 65 was found in the hOCR's broken margins; none found differs but in spelling and the two slips
above. The cross-references in 1554's margins (canvas 383: *Pro. 22.* at 7:1, *Prou. 20.* beside 7, a reference beside
7:21; hOCR) are not in 1738. **So the footnotes are Castellio's own margins, as in Proverbs; 12:6's *Hæc quatuor ego
non intelligo* is his, printed in his lifetime (1554).**

## H. For `docs/editions.md`

Written there 2026-12-03, the section renamed **"Ecclesiastes in 1738, 1554 and 1573"**: where Ecclesiastes stands in
1554 (canvases 381–385) and 1573 (440–445); 1573's book argument and chapter summaries, absent from 1554; the footnotes
= 1554's margins (12:6 *Hæc quatuor ego non intelligo* Castellio's, 1554), with 4:5 *famet* and 4:8 *Pro. 23* already
in 1554 and 1738's *Hierosolyma* lacking its call; Castellio's four 1554 annotations, the three on verses reprinted by
1573 after chapters 3 and 8; 1738's three asterisks at their lemmas; the readings 2:25, 4:13, 9:2, 10:17 as Castellio's
own, and 5:12 *parum* in 1554.
