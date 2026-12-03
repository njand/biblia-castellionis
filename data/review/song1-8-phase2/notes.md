# Song of Songs 1–8: light notes (Old Testament search)

Built 2026-12-03 in phase 2 of decision 85 (PLAN.md §4), beside `propose`, by the process in `../ot-notes-process.md`
(decisions 1A–4A) with decision 88's bar, on the model of `../eccl1-12-phase2/notes.md`, under `notes-brief.md`. Kind A
when the NRSVue and the BSB both leave the Hebrew for an ancient version and Castellio keeps it; kinds B and C where his
reading or his text departs from the Hebrew against the NRSVue, the BSB and the Hebrew agreeing, and nobody calls the
passage uncertain. The Song has no *G.*/*L.*/*H.* marks. One reader for chapters 1–8 in the KJV's numbering. Latin
quoted from `text/draft/SNG.preview.usfm` as it stood before the verse readers' merge (no `r1.md` or `r2.md` existed
when this was written; their lists for the notes reader are still to be read); the Apply lines are to be rechecked
after the merge (`python -m pipeline review check data/review/song1-8-phase2/notes.md --to text/draft/SNG.preview.usfm`).

**Sources read:**
- `../song-notes-candidates.md` (`python -m pipeline notes Song`): the BSB *against MT* 7:9; the numeral 5:10; no short
  verse; no marks.
- 1738's eight footnotes (`%` rows of `data/witnesses/read-1738/Song1-8.tsv`, leaves 751–755) and
  `../song1-8-transcription.md`.
- **1554** (Basel, Oporinus; MDZ bsb10196330): the text on canvases 385–387 (hOCR cached in `sources/mdz-1554/`,
  `385.hocr`–`387.hocr`); crops read: `z385-song1_1-7.jpg`, `z385-song1_8-2_7.jpg`, `z386-song-L.jpg`,
  `z386-song-R.jpg`, `z387-song-L.jpg`, `z387-song-R.jpg`, `z387-song7_9-12.jpg` (the whole of the Song and its margins
  seen); the annotations, canvas 842 (hOCR, `842.hocr`; 843 too). **1573** (Basel, Perna; bsb10141277): hOCR of canvases
  445–448 (`sources/mdz-1573/0445.hocr`–`0448.hocr`), crops `crops/z445-song-arg.jpg`, `crops/z447-song6-8.jpg`.
- **Every BSB footnote** of 1–8 (`sources/parallel/bsb/files/23-SNGengbsb.usfm`, sixteen): the one naming a version is
  7:9; the rest are glosses (1:1 the speaker headings, 2:1, 2:4, 2:12, 2:17, 3:7, 4:8, 4:15, 5:16, 6:12 "Or among the
  chariots of Amminadab", 6:13, 7:9 "Hebrew palate", 7:11, 8:6 "Or passion", 8:11).
- **The NRSVue** (Bible Gateway, read 2026-12-03, not stored), all footnotes of chapters 1–8 in two pages: 1:17
  (uncertain), 2:4, 2:17 (uncertain), **3:1 ("Gk: Heb lacks this line")**, 3:10 (Cn), **3:11 ("Gk: Heb adds *daughters
  of Zion*")**, 4:8, **4:12 ("Heb mss Gk Vg Syr: MT *heap of stones*")**, 4:13 (uncertain), 5:12 (uncertain), 5:14
  (uncertain), **6:12 ("Cn: Meaning of Heb uncertain")**, 6:13 (two), **7:6 ("Syr: Heb *in delights*")**, 7:7, 7:9
  (three, **"Gk Syr Vg: Heb *lips of sleepers*"**), **8:2 ("Gk Syr: Heb *my mother; she (or you) will teach me*")**,
  8:7, 8:10. The NRSVue's text was not quoted by the fetch tool (it describes it); its headings name no speakers. The
  NET was not read.
- The WLC, KJV, BSB, Clementine Vulgate and Brenton's LXX (`sources/parallel/`) for every candidate below.

The yield is **two notes proposed in eight chapters**: 7:9 (§A, kind A: both moderns follow the versions' "lips and
teeth", Castellio the Hebrew's sleepers) and 7:5 (§B, kind B: the Hebrew's captive king, whom Castellio's construal, the Vulgate's,
removes, the form of Eccl 10:17, which Nathan added). Near the bar and recommended left out (§D, Apply line ready):
8:6 *jōvānō īnflammāta ignī* (the Hebrew's -yah, disputed). The finding of the pass is not a note: **1554 prints
Castellio's own speaker labels** in the margin, the dialogue set in paragraphs by speaker (§F); 1573 keeps them in
chapter 1 only, 1738 has none. Whether the edition shows them (in place of the BSB's headings, which the verse readers
were told to leave out) is for Nathan (§E). 1738's eight footnotes are 1554's margins; 1554 has no annotations on the
Song; 1738's chapter summaries and argument are 1573's, not 1554's (§F). Check result: see the end.

## A. The modern Bibles follow the versions; Castellio keeps the Hebrew (kind A)

**Decision:** accept (Nathan, 2026-12-03: "Yes, as recommended", answering `../song1-8-edition.md`)

1. **7:9** *et tuum guttur tamquam vīnum bonum, quod amīcō meō rēctē fluit, dormītantibus labellīs balbūtientī* ("and
   your throat like good wine, which flows straight for my friend, stammering with drowsy little lips"). The Hebrew
   דּוֹבֵב שִׂפְתֵי יְשֵׁנִים, "making the lips of sleepers speak" (the KJV "causing the lips of those that are asleep to
   speak"). The BSB "gliding gently over lips and teeth" (note "LXX, Syriac, and Vulgate; Hebrew *gliding gently over
   lips as we sleep*"); the NRSVue the same ("Gk Syr Vg: Heb *lips of sleepers*"); Brenton's LXX (its 7:10)
   ἱκανούμενος χείλεσί μου καὶ ὀδοῦσιν, the Vulgate *labiisque et dentibus illius ad ruminandum*. Both modern Bibles
   leave the Hebrew for the versions; Castellio keeps it, with the KJV. **Castellio's own**: 1554 *dormitantibus
   labellis balbutienti* (canvas 387, seen, `z387-song-R.jpg`), 1573 the same (canvas 447, seen), with his margin on
   *amico* (1554 *a.*, 1573 *a*, 1738 *u)*): *mihi, qui tuus sum amicus; sed balbutit hic dormitans amator, et amicæ
   voces imitatur*, so the sleeper's stammer is the centre of his reading (the whole verse is the man's, imitating her
   *amīcō meō*; the BSB gives its second half to the bride).
   **Why it passes**: decision 2A's test (both moderns, one version reading), and the image differs: a reader with the
   BSB or the NRSVue finds wine gliding over "lips and teeth" where the Latin has a drowsy lover stammering. Job's
   7:20 and 30:18 were accepted on the same test with no more at stake. **Against it**: no plot or doctrine; a love
   poem's figure, and Castellio's is the Hebrew's. **Recommendation (Claude): accept**, in the form of 1 Sam 14:41 and
   2 Sam 21:8 (*Versiōnēs antīquæ habent*: the Greek, the Syriac and the Vulgate together).
   **Apply:** `Song.7.9` la: `dormītantibus labellīs balbūtientī` → `dormītantibus labellīs\f + \fr 7:9 \ft Versiōnēs antīquæ habent ‘labiīs et dentibus’.\f* balbūtientī`

## B. His reading of the Hebrew against the moderns (kind B)

**Decision:** accept (Nathan, 2026-12-03: "Yes, as recommended", answering `../song1-8-edition.md`)

1. **7:5** *Capitulum habēs Carmēlī simile: capitulī capillōs rēgiæ purpuræ fistulīs vīnctæ* ("your head like Carmel,
   the hair of your head [like that] of royal purple bound in ringlets"). The Hebrew וְדַלַּת רֹאשֵׁךְ כָּאַרְגָּמָן מֶלֶךְ אָסוּר
   בָּרְהָטִים, "the hair of your head like purple: a king is held captive in the tresses". The BSB "the hair of your
   head like purple threads; the king is captured in your tresses" (no note), the KJV "the king is held in the
   galleries", Brenton's βασιλεὺς δεδεμένος ἐν παραδρομαῖς; the NRSVue has a king held captive too, with no footnote on
   the verse (its 7:5 not read word for word: the fetch tool describes the text). **The Vulgate is Castellio's**: *comæ
   capitis tui sicut purpura regis vincta canalibus*: both make מֶלֶךְ the purple's owner (*rēgis*, *rēgiæ*) and אָסוּר
   its participle (*vincta*, *vīnctæ*), so the king, held by her hair in the Hebrew, the LXX, the KJV and both moderns,
   is gone from the verse. Kind B with the Vulgate (as Job 19:26 and 33:14). **Castellio's own**: 1554 *capituli
   capillos regiæ purpuræ fistulis uinctæ* (canvas 387, seen, `z387-song-L.jpg`), 1573 *purpuræ fistulis vinctæ*
   (canvas 447, seen). Nobody calls the Hebrew uncertain here (the NRSVue's notes are at 7:6, 7:7).
   **Why it passes**: the case of Eccl 10:17, which Nathan added against the recommendation (2026-12-03: a reader
   comparing a modern version would be puzzled), and of Job 19:26 and 33:14 (Castellio with the Vulgate against the
   Hebrew and the moderns). Here it is also who is in the verse: the king (Solomon of 1:4, 1:12, 3:9–11, the lover by
   the Song's own address) captive to her beauty is the line's point in the moderns. **Against it**: no doctrine; his
   words are all from the Hebrew's, construed as the Vulgate construes them. **Recommendation (Claude): accept**, in
   the form of Job 19:26.
   **Apply:** `Song.7.5` la: `purpuræ fistulīs vīnctæ` → `purpuræ fistulīs vīnctæ\f + \fr 7:5 \ft Hebraicē מֶלֶךְ אָסוּר בָּרְהָטִים, ‘rēx crīnibus vīnctus tenētur’; Castelliō ‘rēgiæ purpuræ’ intellegit, ut Vulgāta ‘purpura rēgis vīncta canālibus’.\f*`

## C. The brief's candidates: no note

- **5:10** *vēxillārius legiōnārius* (the tool's numeral): the Hebrew דָּגוּל מֵרְבָבָה, "distinguished (or bannered)
  among ten thousand"; Castellio reads דגל, "banner", as the standard-bearer of a legion, and the myriad as the legion:
  his classical vocabulary for a Hebrew institution (§2's rule), the sense (he stands out among thousands) kept. 1554
  *uexillarius legionarius* (canvas 386, seen). No note.
- **6:12** *Īnscientem mē reddidit animus meus Aminadabi quadrīgārum similem*: the NRSVue "Cn: Meaning of Heb
  uncertain"; the BSB "my desire had set me among the royal chariots of my people" ("Or *among the chariots of
  Amminadab*"), the KJV "like the chariots of Amminadib". A disputed verse (§3), and Castellio keeps the name with the
  KJV and the BSB's margin. His own gloss on it, 1554 *a. uelocissimam.* (the call before *Aminadabi*; 1573 before
  *meus*; 1738 *t)*): "my soul made me as swift as Aminadab's chariots". No note.
- **6:13** *Sulamitha* … *agminum chorīs similem*: the name as the Hebrew's (the BSB "Shulammite", the KJV
  "Shulamite"); *agminum chorīs* as the KJV's "company of two armies" and the BSB's margin "the dance of the two
  camps" (the NRSVue's margin "Or *dance of Mahanaim*"). No note.
- **1:7** *nē prō vēlāta habear* (1738's *q) meretrice, nam meretrices velantur*, which is 1554's margin *a.*, seen):
  the Hebrew כְּעֹטְיָה, "like one veiled"; the BSB "like a veiled woman", the NRSVue no footnote. Castellio with the
  moderns; the gloss is commentary. No note.
- **2:7, 3:5, 8:4** *nē excitātum expergēfaciātis amōrem, dōnec eī libēbit* (8:4 *quamdiū libēbit eī*): the Latin
  says what the Hebrew does (אִם־תָּעִירוּ וְאִם־תְּעוֹרְרוּ אֶת־הָאַהֲבָה עַד שֶׁתֶּחְפָּץ), with the moderns' "do not arouse
  or awaken love until the time is right" (the BSB; the NRSVue no footnote), and keeps the Hebrew's ambiguity of
  *amōrem* (the KJV "my love, till he please"; the Vulgate *dilectam, quoadusque ipsa velit*). No note. In 1554
  Castellio gives 2:7 and 8:4 to *S.* (Solomon), as the Vulgate's *Sponsus*, where the BSB gives them to the bride;
  3:5 stands under the bride's *A.* of 2:8 (§F). That is a matter of the speaker labels (§E), not of the text.
- **8:6** *jōvānō īnflammāta ignī*: §D.
- **1738's chapter summaries** (*Christus lilium, ecclesia rosa …*): **not Castellio's of 1554**: 1554 has neither the
  book's argument nor any chapter summary (every *CAPVT* runs straight into the text, canvases 385–387, seen); 1573
  (Perna, posthumous) has both, *IN CANTICVM VNIVERSVM Argumentum.* (*Colloquium Seruatoris & Ecclesiæ. Domestici in
  Ecclesiæ hostes. Seruator lilium, columba. Solomo Christi imago …*, canvas 445, seen) and the summaries (chapter 2
  *Christus lilium, ecclesia rosa, vocem eius exaudiens. Ille idem columba.*, canvas 445, hOCR; 6–8 seen, canvas 447).
  1738 prints 1573's. Their author is not known from these pages (unverified whether Castellio wrote them before 1563
  or Perna's editors after). The edition prints none (decision 67): nothing to do.

## D. Places near the bar (recommended left out)

**Decision:** left out, as recommended (Nathan, 2026-12-03: "Yes, as recommended", answering `../song1-8-edition.md`)

- **8:6** *ejus spīcula sunt jōvānō īnflammāta ignī* ("its darts are kindled with Jova's fire"). The Hebrew רְשָׁפֶיהָ
  רִשְׁפֵּי אֵשׁ שַׁלְהֶבֶתְיָה: the last word ends in יָה, which some read as the divine name ("a flame of the LORD") and
  others as a superlative. The BSB "the fiercest blaze of all" (its only note "Or *passion*", on jealousy), the KJV "a
  most vehement flame", the Vulgate *lampades ignis atque flammarum*, Brenton's φλόγες αὐτῆς; the NRSVue has no footnote
  on the verse. Castellio reads the name (1554 *Iouano inflammata igni*, canvas 387, seen; 1573 *Iouano*, canvas 447,
  seen; 1738 *iouano*, lower case): the one place God would be named in the Song. **Why it is near**: what a passage
  says about God (§2), and a reader with the BSB meets no God here. **Why left out**: the Hebrew has the syllable and
  scholars divide over it (§3: a disputed passage gets no note); Castellio follows the Hebrew's letter, not a version
  or a misreading. **Recommendation (Claude): leave out.** If Nathan wants it, as Job 6:10 glosses a name of God:
  **Apply (only if accepted against the recommendation):** `Song.8.6` la: `jōvānō īnflammāta ignī` → `jōvānō īnflammāta ignī\f + \fr 8:6 \ft Hebraicē שַׁלְהֶבֶתְיָה, quod aliī ‘flammam Jōvæ’, aliī ‘flammam vehementissimam’ intellegunt.\f*`

## E. For Nathan, not a note: Castellio's speaker labels

**Decision:** A, the labels printed as `\sp` lines (Nathan, 2026-12-03: "Yes, as recommended", answering `../song1-8-edition.md`); set by `speakers.py`.

1554 prints who speaks, in the margin, and sets each change of speaker as a new paragraph (§F for the list). The
verse readers were told to leave out the BSB's speaker headings (*The Bride*, *The Bridegroom*, *The Friends*) as not
Castellio's; Castellio's own exist. Options for the edition summary: **A**, print Castellio's labels from 1554 as
USFM `\sp` lines (*Sulamītha*/*Amīca*, *Solomō*, *Fēminæ*) at his places, with a line in the front matter or the
book's history that they are his of 1554, dropped by 1573 after chapter 1 and by 1738; **B**, leave them out, as 1738
(the base edition) does, and record them here and in `docs/editions.md` only. Recommendation (Claude): **A** is worth
Nathan's look: without them the Latin's dialogue reads as one voice, and where Castellio's assignment differs from the
BSB's (2:7 and 8:4 to Solomon; 7:9 all the man's; 8:8–9 to Solomon, where the BSB has the brothers; 8:11–12 to the
bride) a reader comparing the BSB would at least see that the difference is Castellio's. But it departs from the base
edition's layout, so it is his call, not a reviewer's. Two places are not certain on the page (7:10, 8:8, below).

## F. 1554 and 1573: the Song's text, its margins, the speakers, and 1738's footnotes

**Where.** 1554: *CANTICVM CANTICORVM.* begins in the right column of canvas 385 (after Ecclesiastes 12:14 in the
left), *CAPVT I.*, a pictorial initial *C*; the text runs through canvas 386 to 8:14 in the right column of canvas 387
(pp. 745–750), then *SOLO[MONIS SAPIENTIA]*. 1573: canvases 445–447 (pp. 849–850 on 447,
seen), *IN SOLOMONIS SAPIENTIAM* on 448.

**No annotations.** 1554's annotations pass from *IN ECCLESIASTEM* (its last, *EX CAP. VIII.*) straight to *IN
ECCLESIASTICVM. EX CAP. XV.* (canvas 842, hOCR): none on the Song. 1573 has no *ANNOTATIO* in the Song (hOCR of
445–447; 447 seen).

**The margins are 1738's footnotes**, all eight found, word for word but for spelling (seen on the crops):

| 1738 | verse, at | 1554 | 1573 |
|---|---|---|---|
| q) | 1:7 *velata* | *a. meretrice, nam meretrices uelantur.* | *a meretrice, nam meretrices velantur.* (hOCR) |
| r) | 1:14 *Cypria* | *b. Est generosum aliquod genus uuæ.* | *b Est generosu aliquod genus vuæ* (hOCR) |
| a) | 5:12 *lacte* | *a. candidissimæ.* (call before *lacte*) | not looked for |
| t) | 6:12 | *a. uelocissimam.* (call before *Aminadabi*) | *a velocissimam.* (call before *meus*) |
| u) | 7:9 *amico* | *a. mihi qui tuus sum amicus. sed balbutit hic dormitans amator, & amicæ uoces imitatur.* | the same (seen) |
| x) | 8:1 *Utinam* | *a. utinam te possem quasi fratrem sine cuiusquam suspicione deosculari, ita ut nemo te propterea læderet.* | the same (seen) |
| y) | 8:7 *despectui* | *b. frustra laboret.* | *b frustra laboret.* |
| z) | 8:12 *mille* | *c. scilicet argenteos pendet.* (call before *mille* of 8:12, *mille tibi Solomo*) | the same, 8:12 (seen) |

So z) belongs to 8:12's *mille* (1554, 1573; the transcription's note places 1738's mark "before *mille*" without the
verse; 1738's page not rechecked here). 1738's *t) u)* letters (the transcription's doubt): the glosses are these two
of 1554, in this order. All eight are Castellio's, printed in his lifetime.

**The speakers (1554, all seen).** Beside the opening, *Sulamitha Solomonis amica atq; sponsa.* (a key: the first
speaker, 1:2–7); then the labels *Solomo.*, *Amica.*, *Am.*, and from 2:2 the abbreviations *S.*, *A.*, *F.*/*Fœm.*,
each at a new paragraph:

| From | Label | From | Label |
|---|---|---|---|
| 1:2 | *Sulamitha* (the key) | 5:9 | *Fœm.* |
| 1:8 | *Solomo.* | 5:10 | *A.* |
| 1:12 | *Amica.* | 6:1 | *F.* |
| 1:15 | *Solomo.* | 6:2 | *A.* |
| 1:16 (through 2:1) | *Am.* | 6:4 | *S.* |
| 2:2 | *S.* | 6:11 | *A.* |
| 2:3 | *A.* | 6:13a *Reuertere* | *F.* |
| 2:7 | *S.* | 6:13b *Quid Sulamitham* (through 7:9) | *S.* |
| 2:8 (through 3:11, no label in chapter 3) | *A.* | 7:10 (probably) | *A.* |
| 4:1 | *S.* | 8:4 (through 8:5) | *S.* |
| 4:16 | *A.* | 8:6 | *A.* |
| 5:1 | *S.* | 8:8 (probably) | *S.* |
| 5:2a *Ego dormio … amici mei* | *A.* | 8:10 (through 8:12) | *A.* |
| 5:2b *Aperi mihi …* | *S.* | 8:13 | *S.* |
| 5:3 (through 5:8) | *A.* | 8:14 | *A.* |

Two are displaced by a gloss beside them: the *A.* after 7:9 stands beside the second line of 7:12 (*rint, an flores
…*), pushed down by 7:9's long margin; 7:10 (*Ego sum amici mei … Ades amice mi*) is the woman's words and begins a
paragraph, so 7:10 (`z387-song7_9-12.jpg`); the *S.* for 8:8 stands under 8:7's gloss *b. frustra laboret.*, beside
8:8's second line. 8:1–3 carries on the bride's *A.* of 7:10 (no label at *CAPVT VIII.*). **1573** keeps labels in
chapter 1 (*Solomo.* beside 1:9, *Amica.* beside 1:13, *Solomo.* 1:15, *Amica.* 1:16 by its hOCR's lines; not seen on
the image) and none in chapters 6–8 (canvas 447, seen); chapters 2–5 not seen (the hOCR of 446 shows none). **1738**
prints none (its read lines; `../song1-8-transcription.md`).

## Check

Wording checked with `python -m pipeline latin macron-check` (2026-12-03): nothing to correct; *antīquæ*,
*Castelliō*, *vīnctæ* unknown to the tool, as always. Apply lines checked against the preview before the merge: see
below.

Check result (2026-12-03, the preview before the verse readers' merge): `2 ok` for the two proposed notes (7:5, 7:9);
8:6's "only if" line, checked on a scratch copy as a plain Apply line: `1 ok`.
