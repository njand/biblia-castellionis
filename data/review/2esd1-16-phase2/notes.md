# 4 Esdras 1–16: light notes

**Progress (2026-12-16):** all parts written (paused 2026-12-15, resumed). **§A** the head note (1:1: the *Admonitio*, the book's
place, the missing passage of chapter 7); **§B** seven more proposed: 5:16 *Salathiēl*, 9:20 (his annotation), 12:13 (his margins on the
eagle: Rome, the twelve Caesars, Augustus), 12:32 *ventus*, 13:3 (his margin, *cum mīlibus cælī*), 14:44 the 204 books, 16:51 (his margin
*Christus*); **§C** 8:3–4; **§D** the edited title; **§E** fixes (not notes); **§F** left out near the bar; **§G** place and apparatus in
1554 and 1573; **§H** the 34 footnotes; **§I** `docs/editions.md`; the check.

Phase 2 of decision 85, under `notes-brief.md` here (which follows `../sir1-51-phase2/notes-brief.md`), models
`../1esd1-9-phase2/notes.md` and `../epjer-bar-phase2/notes.md`, decision 88's bar. Verse ids are 1738's (decisions 90, 119). The Latin
quoted is `text/draft/2ES.preview.usfm` as it stood on 2026-12-16. The Apply lines are checked against it: each old text sits inside one
line, with no marker in it. Check them again if the preview is rebuilt.

**Sources read:**
- `../2esd-notes-candidates.md` (the WEB's 40 notes), `maps.md`, `STATUS.md`, `r1.md`–`r5.md` here (their points for the notes reader:
  r2 5:16, r3 9:20, r4 12:32 and 13:3, r5 14:44), `../2esd1-16-transcription.md`, the `%` rows of `data/witnesses/read-1738/2Esd1-16.tsv`,
  `text/orig/2ES.usfm`, the WEB (`sources/parallel/web/2Esd.tsv`) at the verses named; 1750's OCR (`sources/archive/1750/text.txt`
  ~139400) and 1738's (`sources/archive/1738/text.txt`, searched).
- **1573** (MDZ bsb10141277): hOCR of canvases **642–662** (Zechariah's end, Malachi, the *Admonitio*, 4 Esdras, the start of the Josephus
  history) and 745; the search API (*Addirim*, *Octauius*, *lymphationes*, *stupida*, *Chol*, *animata*, *fornicariam*, *ducenti*,
  *ventus*, *Salathiel*).
- **1554** (MDZ bsb10196330): hOCR of canvases **550–567** (Malachi's end, 4 Esdras) and **863–864** (the annotations); the same searches.
- **No page image seen**: everything from 1554 and 1573 below is from the hOCR, unverified on the page.
- Not available: no Vulgate or Greek 4 Esdras in the repo (`maps.md`). Castellio's Latin source is known here only through his own words
  (*In vetere legitur*, *In Latino est*) and the WEB, which translates the Latin and supplies some places from the Syriac, saying so in its
  notes.

## A. The head note

**Decision:** accepted (Nathan, 2026-12-16: "Yes, as recommended", on `2esd1-16-edition.md` item 1).
1. **1:1: what the book is in Castellio's Bible, and the gap in chapter 7.**
   - **His *Admonitio*.** Both editions print an *Admonitio ad Lectorem* before the book. In **1554** (canvas 553) it is headed *ESDRAE LIBER
     IIII* / *Admonitio ad Lectorem*. In **1573** (canvas 644, at the foot of the page where Malachi ends) it is *ADMONITIO AD LECTOREM de
     IIII. Libro Esdræ*. The text is the same in both (hOCR, read line by line), beginning *Hic liber Latinè tantùm extat, sed ea dictione, vt
     suspicer, primùm ex Hebræo Græcum, deinde ex Græco Latinum esse factum*. He then says:
     - perhaps it was written first in Greek, *sed ab Hebraizante*, as the New Testament was;
     - *Eum nos ex parum Latino latiniorem (ne quem hic sermonis dissimilitudo offenderet, & simul vt alicubi esset clarior) fecimus, & cum
       ceteris vatibus, quippe vatem, coniunximus, vt omnes in vno corpore habeantur*;
     - *Vocat autem author ipse hunc librum, secundum. Sed ne quid sit in eo citando molestiæ, quoniam quartus dici solet, quartus sanè
       vocetur.*

     **1738 does not print it.** Its read lines go from Malachi straight to *\c 1* and *LIBER Esdræ vatis secundus* (leaf 1068), and
     neither 1738's nor 1750's OCR has *suspicer* or *tantum extat*.

     So 1554 and 1573 place the book right after Malachi, among the prophets, by Castellio's own choice. 1738 keeps that place without his
     reason (`docs/editions.md`, Malachi section, already noted the *Admonitio* in passing).
   - **No *G.* or *L.* mark** at the head in either edition, or in 1738. The book has no Greek he could mark against: *Latinè tantùm extat*.
   - **The gap in chapter 7.** 1738's 7:35 (*præmium subsequētur … vitia dominātum āmittent*) runs straight on into 7:36 (*Et ego: prīmus
     Abrāhāmus …*). The WEB has seventy verses between them (its 7:36–105). It numbers his 7:36–70 as 7:106–140 (`maps.md`). 1573 is the
     same as 1738: chapter 7 ends at 70 (canvas 652, *70 fortassis ex innumerabili multitudine vix superessent perpauci*), and 7:28–36 follow
     on 651 with no gap.

     That the passage was missing from the Latin manuscripts and printings, and recovered in 1875, is background (`maps.md`). I saw no
     source for it here, so the note says only what the WEB shows.

   **Why it passes**: decision 92's model, as 3 Esdras 1:1 and the Letter's 1:1 (accepted). A reader meets a book no Hebrew or Greek Bible
   has, and Castellio explained it in a notice the base edition drops. A reader of a modern 2 Esdras would also miss seventy verses with no
   word of why. **Against it**: it is long for a head note. The 1875 discovery is left out. **Recommendation (Claude): accept.**
   **Apply:** `2Esd.1.1` la: `vātis secundus,` → `vātis secundus\f + \fr 1:1 \ft Castelliō in admonitiōne ad lēctōrem hunc librum Latīnē tantum exstāre dīcit, ita tamen dictum ut ex Hebræō Græcum, deinde ex Græcō Latīnum factum esse suspicētur; sē eum Latīniōrem fēcisse, et cum cēterīs vātibus, quippe vātem, post Malachīam conjūnxisse. Auctor ipse eum secundum vocat; Castelliō quārtum, quia ita dīcī solet. Inter 7:35 et 7:36 dēsunt septuāgintā versūs, quōs versiōnēs recentiōrēs habent (7:36–105).\f*,`

## B. Seven more proposed

**Decision:** accepted (Nathan, 2026-12-16: "Yes, as recommended", on `2esd1-16-edition.md` item 1).
2. **5:16 *Salathiēl dux populī*: who is who (decision 88).**
   - In Castellio's text, Salathiel occurs only here, as the people's leader who visits Esdras (`text/orig/2ES.usfm`: no other *Salathiel*).
   - The WEB has *Phaltiel the captain of the people*, with the note *The Syriac has Psaltiel*. At 3:1 the WEB has *I Salathiel, also
     called Esdras, was in Babylon*.
   - Castellio's 3:1 has no such words: *Annō ab excidiō urbis trīcēsimō, cum essem in Babylōniā*. **1573** reads the same (canvas 647,
     *Anno ab excidio vrbis tricesimo, cùm essem in Babylonia*).
   - 5:16 *Salathiel* is in 1554 (search API, canvas 556) and 1573 (canvas 649), so it is his, not 1738's.
   - r2 says that "in Castellio's 3:1 *Salathiel* is Ezra himself". That holds for the WEB, not for Castellio.

   **Why it passes**: a reader who knows 2 Esdras takes Salathiel for Esdras himself. Here he is someone else, under a name the Latin of
   the WEB gives as Phaltiel. **Recommendation (Claude): accept.**
   **Apply:** `2Esd.5.16` la: `Salathiēl, dux populī,` → `Salathiēl\f + \fr 5:16 \ft Versiōnēs recentiōrēs ‘Phaltiēl’, Syriacē ‘Psaltiēl’; eaedem 3:1 Esdram ipsum Salathiēlem vocant, quod apud Castelliōnem nōn est.\f*, dux populī,`

3. **9:20 *tunc enim quisque, at nunc …*: his own annotation.**
   - The sentence is broken: *quisque* has no verb (r3). 1750 reads the same.
   - **1573** prints an annotation under chapter 9 (canvas 654, after 9:47): *20 Tunc enim quisq;.) Videtur hoc velle dicere, Tunc omnia
     parebant: vt sit masculinum pro neutro, ab Hebræo Chol.*
   - **1554** has it among the annotations at the end of the volume (canvas 864, *IN ESDRAE LIB. IIII.*, *EX CAP. IX.*), the same words.
   - 1738 drops it.

   So Castellio saw the gap and explained it: "then everything obeyed", *quisque* standing for *omnia* (Hebrew *kol*). The WEB's 9:20 is
   another text (*for no one existed* is its 9:19 end, `maps.md`).

   **Why it passes**: as Sirach 45:31 and the Letter's 1:2 (accepted). His own apparatus makes sense of a verse that otherwise has none.
   **Recommendation (Claude): accept.**
   **Apply:** `2Esd.9.20` la: `tunc enim quisque,` → `tunc enim quisque\f + \fr 9:20 \ft Castelliō in annotātiōnibus: ‘Vidētur hoc velle dīcere, Tunc omnia pārēbant: ut sit masculīnum prō neutrō, ab Hebræō Chol.’\f*,`

4. **12:13–15, the eagle's kingdom: his margins.** Three of 1738's footnotes on leaf 1087 are Castellio's margins in **1573**
   (canvas 656, beside 12:13–15):
   - *a imperium Romanum.* (at *regnum*);
   - *b duodecim Cæsares.* (at *duodecim reges*);
   - *c Octauius Augustus.* (at *quorum secundus*).

   1554 has *Octauius* by 12:15 (canvas 563, hOCR *ex duo coctauius*). The preview leaves the twelve kings and the second unnamed.

   **Why it passes**: decision 88, who is who: Castellio's own reading of the vision, in his own margin, three words each. A reader would
   want to know how the translator took the eagle. **Against it**: it is interpretation, not text, and decision 67 keeps glosses out. These
   are glosses that name persons. **Recommendation (Claude): accept, as one note.**
   **Apply:** `2Esd.12.13` la: `ut exsistat in orbe rēgnum,` → `ut exsistat in orbe rēgnum\f + \fr 12:13 \ft Castelliō in margine: rēgnum ‘imperium Rōmānum’; duodecim rēgēs (12:14) ‘duodecim Cæsarēs’; secundus (12:15) ‘Octāvius Augustus’.\f*,`

5. **12:32 *hic est ventus*: the lion is "the wind", not "the anointed".**
   - The WEB has *this is the anointed one, whom the Most High has kept to the end*, adding from the Syriac (its note) *of days, who will
     spring up out of the seed of David, and he will come and speak*.
   - Castellio has *ventus* in **1554** (canvas 563, *hic est uentus, quem Su[premus]*) and **1573** (canvas 656, *32 hîc est ventus,
     quem Supremus aduersus eos*), as 1738 and 1750 do (r4).
   - The rest of the verse matches the WEB.

   So his Latin read *ventus* where the WEB's text reads "the anointed". The Messianic interpretation of the lion, the one place where the
   vision is explained as the Messiah, is absent from his Bible.

   **Why it passes**: decision 88's theological weight. The verse changes who the lion is. **Recommendation (Claude): accept.**
   **Apply:** `2Esd.12.32` la: `hic est ventus,` → `hic est ventus\f + \fr 12:32 \ft Versiōnēs recentiōrēs ‘ūnctus’ (Chrīstus); Syriacē additur ‘quī ex sēmine Dāvīdis oriētur’.\f*,`

6. **13:3 *convalēscentem illum hominem cum cōpiīs cælestibus*: his margin.** 1738's footnote *g)* (leaf 1088) is Castellio's margin:
   - **1573** (canvas 657, beside 13:3): *a In vetere est: cum millibus coeli, nescio an velit dicere aduersus coelestes copias.
     Hebraismus …* (the last word cut in the hOCR, *Hebraismus quidem hoc patitur* in 1738);
   - **1554**: not seen (the hOCR of canvases 553–566 has *In uetere* only at 6:31, canvas 558).

   So *cum cōpiīs cælestibus* is his guess at *cum mīlibus cælī*, and he says so. The WEB has *that man flew with the clouds of heaven*.
   Its note says *So the Syriac. The Latin has grew strong*: the Latin's verb is Castellio's *convalēscentem*. It brackets the words before
   (*this wind caused to come up from the midst of the sea something like the appearance of a man*) as added from the Syriac. That is
   why *illum hominem* comes before any man is named (r4).

   **Why it passes**: as item 3, his own apparatus at a verse that is hard as printed. The Danielic "man with the clouds of heaven" is a
   famous figure. **Recommendation (Claude): accept.**
   **Apply:** `2Esd.13.3` la: `cum cōpiīs cælestibus,` → `cum cōpiīs cælestibus\f + \fr 13:3 \ft Castelliō in margine: ‘In vetere est: cum mīlibus cælī; nesciō an velit dīcere: adversus cælestēs cōpiās.’ Versiōnēs recentiōrēs ‘cum nūbibus cælī volābat’, et ante ‘illum hominem’ Syriacē narrātur hominem ē marī ascendisse; Latīnē dēest.\f*,`

7. **14:44 *librī quattuor et ducentī*: 204 books.**
   - The WEB has *ninety-four books*. With 14:46–47 (publish the first, keep *the last seventy*), that gives 24 public books and 70
     hidden.
   - Castellio's 204 is in **1554** (canvas 566, *per quadraginta dies libri quatuor & ducenti*) and **1573** (search API, *ducenti* on
     canvas 659), so it is his Latin, not a misprint (r5).

   **Why it passes**: a famous number. A reader with a modern version finds a different figure, and the arithmetic of 14:46–47 only works
   with 94. **Recommendation (Claude): accept.**
   **Apply:** `2Esd.14.44` la: `librī quattuor et ducentī.` → `librī quattuor et ducentī\f + \fr 14:44 \ft Versiōnēs recentiōrēs ‘nōnāgintā quattuor’, ut, septuāgintā ultimīs (14:47) servātīs, reliquī vīgintī quattuor in prōpatulō prōpōnantur (14:46).\f*.`

8. **16:51 *cum vēnerit, quī omnium in terrīs peccātōrum inventōrem coerceat*: his margin *Christus*.**
   - 1738's footnote *k)* (leaf 1095) is his margin in **1573**: canvas 661, *b Christus* beside *cum venerit qui o[mnium]*.
   - **1554** has it too: canvas 566, *cum uenerit qui b Christus*.
   - The WEB has *when he comes who will defend him who diligently searches out every sin on earth*: another sense, with no name.

   **Why it passes (narrowly)**: as item 4, one word of his naming the figure. **Against it**: the sense is plain enough without it.
   **Recommendation (Claude): accept, short**; the weakest of the eight.
   **Apply:** `2Esd.16.51` la: `cum vēnerit, quī` → `cum vēnerit\f + \fr 16:51 \ft Castelliō in margine: ‘Chrīstus’.\f*, quī`

## C. 8:3–4

- **1738** has no 8:3 or 8:4 in its margin. Its 8:2 runs on through *multīs quidem creātīs, sed paucīs servandīs. At ego: haurī ergō, ō anima
  mea …* and the next numeral is 5 (`../2esd1-16-transcription.md`; `maps.md`).
- **1573 numbers both** (canvas 652, hOCR):
  - *3 multis quidem creatis, sed paucis seruandis.* (margin *Matt.20.16*, *22.14*);
  - *4 At ego: Hauri ergo, o anima mea, sensum, & vora prudentiam,*;
  - its annotation on chapter 8 is lemmatized *4. Hauri ergo, ô anima mea.)* (canvas 652).
- So 1573's 8:3 begins at *multīs quidem*, and its 8:4 at *At ego*. That is exactly the WEB's 8:3 (*Many have been created, but few will be
  saved*) and 8:4 (*Drink your fill of understanding then, O my soul*). The rest of chapter 8 in 1573 is numbered as 1738 where looked at
  (5, 6, 44, 46).
- **1554** prints no verse numbers. Its marginal numbers are line counts (10, 20, …), as in Ecclesiasticus. Its annotation reads *EX CAP.
  VIII. Hauri ergo …* with no number (canvas 864).

**Recommendation (Claude): number them in the edited text**, `\v 3` before *multīs quidem creātīs* and `\v 4` before *At ego*. Reasons:
1738's skip is a slip of its margin, not a different division. Castellio's own last edition numbers them. It fills the only gap in the
book's numbering, and agrees with the WEB. The printed text (`text/orig/`) keeps 1738's margin as printed (decision 58). The ids
`2Esd.8.3` and `2Esd.8.4` then exist in the edited text only. Check `web.map.tsv`'s two single rows (WEB 8:3, 8:4 → 1738 8:2), which
would become 8:3 → 8:3 and 8:4 → 8:4, and `data/orig/2Esd.pages.tsv`. **For Nathan** (a numbering call; decision 90 keeps 1738's numbering,
and this departs from it at one place, on 1573's authority).

## D. The edited title

The preview has `\mt1 Esdrae liber 4` (and `\h`, `\toc1–2` the same). In the settled style of 3 Esdras (`text/1ES.usfm`: `\mt1 Esdræ` /
`\mt2 Liber Tertius`), and from 1738's *ESDRAE LIBER IIII.*, I propose:

```
\mt1 Esdræ
\mt2 Liber Quārtus
```

`python -m pipeline latin macron quartus` gives *quārtus* (W; M unmarked) and *liber* (book) short; *Esdrae* the genitive of *Esdrās*
(Gaffiot). `\h` and `\toc` as 3 Esdras's, whatever they are there (Claude's call). Castellio's own heads: 1554 *ESDRAE LIBER IIII*
(canvas 553), 1573 *ESDRAE LIBER IIII.* (canvas 645), running head *ESDRAE*.

## E. Fixes (not notes), for Claude

1. **1:1 *Līber*** → ***Liber***: the book (short *i*), not *līber* "free" or the god (`latin macron liber`: *liber* M W). The preview's
   first word.
   Fix: `2Esd.1.1` `Līber Esdræ` → `Liber Esdræ`. Not given as an Apply line here, so it is not counted with the notes. It belongs in
   `../2esd1-16-draft-fixes.md`, which does not have it now.
2. 1:2 *He is* → *Helis*, 3:1 *incubili* → *in cubili*, 9:19 *mnndum* → *mundum*: already in the verse readers' fixes (r1, r3; `STATUS.md`).
   1554 and 1573 confirm them: 1573 canvas 645 *filij Helis*, 1554 canvas 553 *filij Helis*; 1573 canvas 647 *in cubili*.
3. None other to the words found while comparing 1554 and 1573 at the verses above. Their words agree with 1738's at 1:1–36, 3:1–3, 5:16,
   7:25–36, 8:1–6, 9:20, 12:13–32, 13:3, 13:45, 14:44, 16:50–79, apart from spelling and 1573's verse count in chapter 16 (to 79; 1738 78),
   not looked into.

## F. Left out near the bar

- **7:28–29 *fīlius meus Jēsūs* … *fīlius meus Chrīstus***: the WEB has the same (*my son Jesus*, *my son Christ*). Nothing to tell the
  reader. 1573 has a margin *… Iesus.* there (canvas 651, the first part not read). **No.**
- **6:31, footnote *o)*** *In vetere legitur: Per diem, quam audiui, quod an recte verterim nescio.*: his margin (1573 canvas 650, *a In
  vetere legitur, Per diem qua audiui, quod an rectè verterim nescio*; 1554 canvas 558 *a In uetere*) on *quæ interim audīverō*. He doubts a
  rendering of four words; the sense is the WEB's. **No.**
- **His other annotations, dropped by 1738** (1573 inside the book after chapters 5, 6, 8, 9, 11, 16; 1554 canvas 864): 5:41 (on the dead
  before the last day), 6:48 (*stupida*: the Latin's *muta*, from Greek *κωφός*), 8:4 and 8:6 (explaining Esdras' prayer), 8:44, 8:46 (1738
  keeps this one as footnote *b)*), 11:4 (*Sed et ipsa* in the Latin, an error from the feminine *κεφαλή*), 16:50 (he emends the Latin
  *Zelatur fornicaria mulierem idoneam*). They show him correcting the Latin from a supposed Greek (6:48, 11:4, 16:50), which is in the head
  note's spirit. But each is a rendering explained, with no person or doctrine turning on it. **No**, except 9:20 (item 3). 11:4 and 16:50
  are the nearest. For `docs/editions.md`.
- **12:21, footnote *f)*** *perient legitur: quod quidam pariendum, legendum putant*: a reading noted, the text clear. **No.**
- **13:45, footnote *b)*** *Sunt qui arbitrantur legendum Samatia* (1573 canvas 658, beside *(quæ vocatur Arsareth)*): a place-name's
  conjecture. **No.**
- **1:40, footnote *e)*** *Malachias ad verbum est Iouæ nuntius*: the text itself says *quī et nūntius Dominī vocātur*. **No.**
- **The WEB's 40 notes** (`../2esd-notes-candidates.md`): each says where the WEB follows the Syriac or the Aethiopic against a corrupt
  Latin. They concern the WEB's text, not Castellio's, except where a person or famous figure changes: 5:16, 12:32, 13:3 (taken above).
  9:26 *Ardat* against the Syriac's *Arphad*, the "little wings" of 11:11–31 and 14:11–12 (the age in twelve parts, omitted in the Syriac)
  do not change who is who in Castellio's text. **No.**
- **The other footnotes**: glosses on a clear text (decision 67). **No** (§H).

## G. Place and apparatus in 1554 and 1573

- **Place.** In both, 4 Esdras follows directly on the end of Malachi:
  - **1554**: Malachi's last words, then *ESDRAE LIBER IIII*, the *Admonitio* and *CAPVT I.* on canvas 553 (pages 1091–1092); the
    book runs to about canvas 566, *lymphationes* (14:42) on 565.
  - **1573**: the *Admonitio* at the foot of canvas 644, under Malachi 4:6; *ESDRAE LIBER IIII.* on 645 (pages 1245–1246) to 661 (16:79);
    then, on the same canvas, *HISTORIAE CONTINVATIO EX IOSEPHO. EX FLAVII IOSEPHI LIBRO IVDAICARVM ANTIQVITATVM Vndecimo: CAPVT vii.*
    (Bagoses), continued on 662.

  So 1573's canvases 645–661 hold 4 Esdras alone (3 Esdras is at 320–329, `docs/editions.md`). The "3–4 Esdras (645–660)" of the 2026-11-13
  list there is wrong for 3 Esdras. In 1738 (leaves 1068–1096, after Malachi on the same leaf; `../2esd1-16-transcription.md`) the order is
  the same; the brief says the Maccabees follow. Whether 1738 prints the Josephus history between them is not looked at here.
- **1573 prints an *IN LIBRVM IIII. ESDRAE Argumentum*** (canvas 645: *Esdræ vatis progenies. Populi Iouani facinora. Ioua erga Iudæos
  beneficia. Esaias & Ieremias mittendi. …*) and an italic summary under each *CAPVT*. 1738 keeps the chapter summaries, and does not print
  the *Argumentum* (its read lines start at *\c 1*). 1554's *Argumentum* not seen in the hOCR of 553.
- **The annotations**:
  - **1573**: inside the book, a short *ANNOTATIO*/*ANNOTATIONES* block after chapters 5, 6, 8, 9, 11 and 16 (canvases 649, 650, 652,
    654, 655, 661);
  - **1554**: all at the end of the volume, *IN ESDRAE LIB. IIII.*, *EX CAP. V.*, *VI.*, *VIII.*, *IX.*, *XI.*, *XVI.*, after *IN
    MALACHIAM* and before *IN SAPIENTIAM* (canvas 864).

  Nine lemmata in all (5:41; 6:48; 8:4, 8:6, 8:44, 8:46; 9:20; 11:4; 16:50), the same in both.
- **Margins 1738 drops**: cross-references (1573 canvas 645 *1. Esdr. 7.1.* at 1:1, *Exod. 16.13.*, *Psal.105.39*, *Num. 14. 30*, *Exod.
  15. 25.*; 1554 canvas 553 *Esd.7*, *Exo.14*, *Num. 24*) and side-heads (1573 canvas 645 *Exprobrat Dominus Iudæis sua in eos beneficia*;
  canvas 655 *Visionis interpretatio*; 657 *Decem tribus à Salmanasare in Assyriam translatæ*).
- **Verse numbers**: 1573 numbers the verses, as 1738 where looked at (1:1–36, 5:16, 6:31–32, 7:25–36 and 7:67–70, 8:1–6 apart from §C,
  9:15–20, 12:13–32, 13:3–4, 13:45, 16:50–79 with 79 at the end against 1738's 78: not looked into). 1554 has none.

## H. The 34 footnotes: whose are they?

**All 34 are Castellio's margins.** Each is in 1573's margin at the same place (hOCR, relettered by page: *a*, *b*, *c*). Several are in
1554's too: *Addirim*, *Mara*, *In uetere* (6:31), *Octauius*, *Christus*, by the search API or hOCR. The first person (*an recte verterim
nescio*, *non intelligo*) is his. One, 8:46 *b) miserebor equidem, sed nondum tempus est*, is also the substance of his annotation on
8:46 (*Miserebor quidem, vt tu postulas, sed nondum tempus est*). 1573 has a short margin there too (*… equidem, sed nondum tem[pus]*,
canvas 652).

| 1738 leaf, letter | Text (1738) | Verse | 1573 (canvas, hOCR) |
|---|---|---|---|
| 1068 c) | *Addirim, hoc est, nobilium, hoc est, nobilem.* | 1:19 *angelōrumque pānem* | 645 *a Addirim, hoc est, no-bilium, hoc est, nobilem.* (1554 553) |
| 1069 d) | *Amorræo legitur, sed corruptum videtur a Mara.* | 1:22 *Mara* | 645 *b Amorrea legitur, sed corrupta videtur a Mara* (1554 553 *Mara.*) |
| 1069 e) | *Malacbias ad verbum est Iouæ nuntius.* | 1:40 | 646 *c Malachias ad verbü est Iouæ núcius.* |
| 1070 f) | *a me nomen habent Israelitæ, mei sunt, mihi curæ sunt.* | 2:16 *nōvī meum nōmen in Isrāēlītīs* | 646 *a … nomen habent Israelitæ, mei sunt, mihi curæ sunt.* |
| 1070 g) | *accipiendum regnum præmio.* | 2:35 *regnī præmia* | 646 *b accipiendum [regnum præ]mio.* |
| 1073 b) | *scilicet Deus.* | 4:37 *ipse statērā ponderāvit* | 648 *a scilicet* (rest cut) |
| 1074 i) | *Babyloniam innuit.* | 5:3 *quam nunc … vidēs rēgnāre rēgiōnem* | 648 *a Babyloniam innuit.* |
| 1074 k) | *vide cap.6.* | 5:4 *post tertiam tubam* | 648 *b vide cap.6* |
| 1075 l) | *Renes mei.* | 5:34 *Torquet enim mē* | 649 *a renes mei.* |
| 1075 m) | *Echo.* | 5:37 *vōcis imāginem* | 649 *b Echo.* |
| 1075 n) | *terra.* | 5:4x (the earth speaking) | 649 *c terra.* (right margin; its verse not pinned) |
| 1077 o) | *In vetere legitur: Per diem, quam audiui, quod an recte verterim nescio.* | 6:31 | 650 *a In vetere legitur, Per diem qua audiui, quod an rectè verterim nescio.* |
| 1077 p) | *elephantem. Iob. 40.* | 6:49 *Behemoth* | 650 *… tem, Iob.40* (beside *Leviathan.*) |
| 1078 q) | *ab eo, qui non habet, auferetur, et habenti dabitur.* | 7:25 *inānia inānibus et plēna plēnīs* | 651 *a ab eo qui non habet, auferetur, & habenti dabitur.* |
| 1079 r) | *interitum.* | 7:30 *antīquum silentium* | 651 *b interitum.* |
| 1079 s) | *diluuio.* | 7:30 *prioribus pœnīs* | 651 *c diluuio.* |
| 1079 t) | *res aduersæ.* | 7:33 *patientia* | 651 *d res ad[uersæ]* |
| 1080 u) | *calore et humore.* | 8:8 *ignī et aquā* | 652 *a calore & humore.* |
| 1080 x) y) z) a) | *mulier.*, *vterus.*, *fetus.*, *a Deo.* | 8:8–10 | 652 *b mulier.*, *c vterus.*, *d fœtus.*, *e a Deo.* |
| 1081 b) | *miserebor equidem, sed nondum tempus est.* | 8:46 | 652 margin *… equidem, sed nondum tem[pus]*; and the annotation |
| 1082 c) | *non intelligo.* | 9:15–16 | 653 *a non intelligo.* (by 9:15–16) |
| 1083 a) | *cubitum discessissemus.* | 9:38 (approx.) | 654 *a cubitum discessissemus.* |
| 1086 b) | *putat quidam vertendum esse, duobus capitibus scilicet aliis.* | 11:34–35 (approx.) | 655 *… bus capitibus scilicet alijs.* |
| 1087 c) d) e) | *imperium Romanum.*, *duodecim Cæsares.*, *Octauius Augustus.* | 12:13–15 | 656 *a imperium Romanum.*, *b duodecim Cæsares.*, *c Octauius Augustus.* (1554 563 *Octauius*) |
| 1087 f) | *perient legitur: quod quidam pariendum, legendum putant.* | 12:21 *peribunt* | 656 *d perient legitur: quod quidam pariendum putat.* |
| 1088 g) | *In vetere est: cum millibus cæli, nescio an velit dicere: aduersus cælestes copias. Hebraismus quidem hoc patitur.* | 13:3 | 657 *a In vetere est: cum millibus cæli, nescio an velit dicere aduersus cælestes copias. Hebraismus …* |
| 1090 b) | *Sunt qui arbitrantur legendum Samatia,* | 13:45 *Arsareth* | 658 *a Sunt qui arbitrantur legendum Samatia,* |
| 1094 i) | *incredibilis sit hominum paucitas.* | 16:2x | 660 *… lis sit hominum paucitas.* |
| 1095 k) | *Christus.* | 16:51 | 661 *b Christus* (1554 566 *b Christus*) |

The verses in the third column are placed by 1573's margin position and the sense. 1738's read lines do not mark the call letters, so
1738's own placement is not seen. Four are approximate (5:4x, 9:38, 11:34–35, 16:2x). That is 34 footnotes; none is the Leipzig editors'. The five
asterisks with no footnote (`../2esd1-16-transcription.md`) were not traced. They may be the calls of the annotations 1738 drops (as in 3
Esdras), but that is not checked.

## I. `docs/editions.md`

Added a section "4 Esdras in 1554, 1573 and 1738 (phase 2 notes search, 2026-12-16)" after "3 Esdras in 1554 and 1573". It covers:
- the place after Malachi in all three;
- the *Admonitio* and 1738's omission of it;
- 1573's *Argumentum*;
- the annotations (nine, where printed);
- the 34 footnotes as his margins;
- 8:3–4 in 1573;
- the readings *Salathiel* (5:16), *ventus* (12:32) and 204 (14:44) as his, and chapter 7 as 1738's;
- the Josephus history after it in 1573.

It also corrects the 2026-11-13 list's "3–4 Esdras (645–660)". Marked unverified: no page image seen.

## Questions for the edition summary

1. **8:3–4** (§C): number them in the edited text on 1573's authority (recommended), or keep 1738's skip?
2. **The title** (§D): `\mt1 Esdræ` / `\mt2 Liber Quārtus` (recommended).
3. **The *Admonitio*** (§A): the head note gives its substance. Whether to print it whole (as 1573's other prefaces are not printed) is
   Nathan's.

## Check

`python -m pipeline review check data/review/2esd1-16-phase2/notes.md --to text/draft/2ES.preview.usfm` (2026-12-16): 8 items, 8 Apply lines, **8 ok**. The proposed Latin went through `python -m pipeline latin macron-check`: *orīētur* corrected to *oriētur*; *Syriacē* as the settled notes spell it. The unknowns are names and forms spelt as the settled notes (*Castelliō*, *Græcō*, *Hebræō*, *Malachīam*, *Cæsarēs*, *cælī*), *Latīniōrem*, *Phaltiēl*/*Psaltiēl*/*Salathiēlem* (from the WEB and the preview), and *Chol* (Castellio's Hebrew, quoted).
