# The editions of Castellio's Latin Bible

Notes for the README and the front matter of a printed edition. They are kept to what has been seen: a title page, a library record, or a reading in a scan or its OCR. Where something is inferred or unknown, it says so. The evidence for each reading is in `data/calibration/scans.md`. The decisions these notes support are HUMAN.md decisions 15 and 24.

Sebastian Castellio (Sébastien Châteillon, 1515–1563) began his Latin translation in Geneva in 1542. He finished it in Basel in 1550, and Johannes Oporinus published it there in 1551 with a dedication to Edward VI of England. (These are general facts from the [Wikipedia article](https://en.wikipedia.org/wiki/Castellio_Bible); the dedication also appears in the Halle record for the 1750 edition.) His French Bible (Basel, 1555) is a separate translation and is not used here.

## Printed in Castellio's lifetime

| Year | Place, printer | What the edition says or shows | Scans |
|---|---|---|---|
| 1551 | Basel, [Jacob Parcus for] Johannes Oporinus | First edition, *Biblia … una cum eiusdem annotationibus*. In the Gospels it reads *homine natus* ("Son of man") and *collegium* (synagogue): Matthew 12 checked on the page | [Google Books BrlIAAAAcAAJ](https://books.google.com/books?id=BrlIAAAAcAAJ) (Austrian National Library); e-rara (UB Bern MUE Hospinian 44; UB Basel FG III 15) |
| 1553 | — | A *Novum Testamentum* listed in the README (no marginal notes, no verse numbers); not examined in M1 | [Google Books rFtSAAAAcAAJ](https://books.google.com/books?id=rFtSAAAAcAAJ) |
| 1554 | Basel, Oporinus | The title says *totum opus recognovit ipse*: Castellio revised the whole work himself. It adds a history supplement from Josephus (Ezra to the Maccabees, the Maccabees to Christ). There are two issues, with and without the annotation on Romans 9 (Castellio Correspondence Project). The Gospels' OCR has *homine natus* 70×, *filius hominis* 0×; *collegium* 52×, *synagoga* 0× | [MDZ bsb10196330](https://www.digitale-sammlungen.de/en/view/bsb10196330?page=1) (searchable OCR); [Google Books kpp_lc3BtOMC](https://books.google.com/books?id=kpp_lc3BtOMC) |
| **1556** | Basel, Oporinus | **The last edition from his lifetime that we found.** The Gospels' OCR has *filius hominis* 47×, *homine natus* 0×; *collegium* 53×, *synagoga* 0×. The New Testament base of this edition by decision 15, then replaced by 1573 (decision 24); **now the reference**, its readings where 1573 differs recorded as variants | [e-rara 10281656](https://www.e-rara.ch/bau_1/content/titleinfo/10281656) (UB Basel FG II 41; OCR and IIIF) |

Not yet checked: whether there were other lifetime printings (Latin NT-only issues after 1556, for example). The 1573 Perna edition (below) claims to print Castellio's last revision; it follows the 1556 text with some 30–60 later word changes.

## Printed after his death

| Year | Place, printer, editor | What the title or record says | Text line (see below) | Scans |
|---|---|---|---|---|
| 1573 | Basel, Petrus Perna | *Biblia sacra ex Sebastiani Castalionis postrema recognitione. Cum annotationibus eiusdem, et historiae supplemento …* (USTC 616558, VD16 B 2638; folio, col. 1446 + 404): "from his last revision". The source the later title pages invoke. **Numbers the verses.** **The New Testament base of this edition** (decision 24, 2026-11-06) | **the 1556 line**, revised further (some 30–60 word changes, `data/calibration/nt1573.tsv`): *filius hominis* (e.g. John 13:31 *Nunc filius hominis illustratur*), Acts 19:4 *baptismate baptizavit*, Mark 12:44 *at hæc sua penuria*, Matt 2:11 *thus, & myrrham*, all as 1556; but Luke 12:6 *duobus assarijs* where 1556 has *dipondio* | [MDZ bsb10141277](https://www.digitale-sammlungen.de/en/view/bsb10141277?page=1) (BSB 2 B.lat. 112; searchable OCR, IIIF); [ÖNB](http://data.onb.ac.at/ABO/+Z165385104) (BE.1.G.6); 41 copies listed by USTC |
| 1681 | (Netherlands; Koninklijke Bibliotheek copy) | New Testament | *filius hominis* (37×) | [archive.org](https://archive.org/details/ned-kbn-all-00001225-001) |
| 1697 | — | Old and New Testament, with commentary and Castellio's reply to Beza (README) | not checked | [Google Books wc1QkYeThIwC](https://books.google.com/books?id=wc1QkYeThIwC) |
| 1715 | — | *Novum Testamentum Latinum … ex eiusdem postrema castigatione* | *homine natus* (61×) | archive.org (in the 1750 scan) |
| 1726–27 | (4 vols.) | The source of the finished chapters (TXT/1) | *filius hominis* | Google Books [vols 1–2](https://books.google.com/books?id=1EBbAAAAQAAJ), [3–4](https://books.google.com/books?id=40BbAAAAQAAJ) |
| 1728 | Leipzig, Walther (4 vols.) | *Biblia sacra ex … interpretatione eiusque postrema recognitione* | not checked | MDZ (SuStB Augsburg Th B V 102) |
| 1738 | Leipzig, Samuel Benjamin Walther; ed. **Johann Ludolf Bünemann** | *Biblia sacra … et postrema recognitione*, vol. 1. The title page (OCR) says Bünemann *versionem et adnotationes ex primis editionibus emendavit et praefatus est indicemque latinitatis … subiunxit*; his preface *Lectori integro* is dated Minden, 14 August 1734 (OCR), so this is the 1734 edition reprinted (Buisson II:358–359 lists both). Also prints Vockerodt's *Dissertatio* (1694/95), Woll's *Dissertatio critica* (1728/29) and Castellio's dedication and prefaces. See "The Leipzig editions and their prefaces" below | (OT; **the Old Testament base**, transcribed by Wikisource: so the OT base is Bünemann's emended text) | [archive.org](https://archive.org/details/bibliasacraexseb01cast) |
| 1745 | Leipzig, Caspar Heinrich Fuchs; ed. **Johann Ludolf Bünemann** | *versionem et adnotationes ex primis editionibus emendavit*: the editor **restored the translation from the first editions**. Adds notes, maps, a plan of Solomon's temple, and an index of Castellio's Latinity (*Latinitatis selectae, vulgo neglectae, merito et falso suspectae*) | early line: *homine natus*, agrees with 1554 at 12 of 15 test places | [Halle ULB](https://opendata.uni-halle.de/handle/1981185920/56262) (IIIF, public domain) |
| 1747 | — | *Novum Testamentum Latinum … ex eiusdem postrema castigatione*, with Gesner's essay *De usu huius interpretationis* | *homine natus* (68×) | [archive.org](https://archive.org/details/novvm-testamentvm-latinvm-sebastiano-castellione-interprete-ex-eivsdem-postrema-castigatione-1747) |
| 1750 | Leipzig, Bernhard Christoph Breitkopf (Sysang named in the record) | *… praecipue in usum studiosae iuventutis denuo evulgata*: **for students** | *homine natus* (81×) | [archive.org](https://archive.org/details/biblia-sacra-ex-sebastiani-castellionis-interpretatione-eivsqve-postrema-1750); [Halle ULB](https://opendata.uni-halle.de/handle/1981185920/65566) |
| 1758 | (2 vols.) | *Novum Testamentum ex Sebastiani Castalionis interpretatione* | *filius hominis* (67×) | archive.org [vol. 1](https://archive.org/details/bim_eighteenth-century_novum-testamentum-ex-seb_1758_1), [vol. 2](https://archive.org/details/bim_eighteenth-century_novum-testamentum-ex-seb_1758_2) |
| 1760 | Leipzig, Breitkopf | *Novum Iesu Christi Testamentum … postrema recognitione praecipue in usum studiosae iuventutis denuo evulgatum*: for students. **Cited by Wikisource as its NT source** | *homine natus*; follows the early line (agrees with 1554 at 9 of 15, with 1556 at 4 of 14) | [Google Books FsdIAAAAcAAJ](https://books.google.com/books?id=FsdIAAAAcAAJ) |
| (Wikisource) | — | Cites 1760 for the NT and 1738 for the OT | Gospels: the revised line (*filius hominis*), agreeing with 1556 at 10 of 14; but in Matthew 14–28 it departs from 1573 and the later printings at some 25 places, mostly words left out (23:39 *non*, 25:22 *talenta*) and a few of its own (28:1 *hebdomadis* for *septidui*), and in Luke 10–11 it alone has *juris peritus* for *legisperitus* (2026-11-07; whether these are 1760's readings was not checked). Acts–Revelation: the early line (*favor*, *humanitas*, *synagoga*, *lavit*), as in 1750/1760 | [la.wikisource](https://la.wikisource.org/wiki/Biblia_Sacra_interprete_Sebastiano_Castellione) |

## Two lines of text

The printed tradition splits on a few readings. "Son of man" is the clearest marker.

- **The early line:** *homine natus* ("born of a human"), *collegium* for synagogue, *respondet*, *haec nostis*, and so on. This is **Castellio's own early wording** (1551, 1554). Later printings that carry it:
  - 1715, 1747 and 1750;
  - Bünemann's edition (1734, reprinted 1738 and, as listed here, 1745), deliberately, since he restored "from the first editions";
  - the 1760 New Testament.
- **The revised line:** *filius hominis*, *hoc nostis*, *Tum Iesus ei dicit*, and so on. This is **Castellio's own 1556 revision**, revised again in the posthumous **1573** edition (*infidentiam*, *mundi*, *carne*, *duobus assariis*, …), which is what the later printings carry:
  - 1681, 1726–27 and 1758;
  - Wikisource's Gospels;
  - the finished chapters of this edition.

### What Castellio changed himself (1554 → 1556)

Seen at the Gospel test places in `scans.md`:
- *homine natus / homine natum* → *filius hominis / filium hominis* (Matt 20:28, Luke 19:10, John 13:31; 47 times in all)
- *Si hæc nostis* → *Si hoc nostis* (John 13:17)

He kept *collegium* for synagogue, *& assumpto* (Matt 2:13), *thus, & myrrham* (Matt 2:11), *laudem tribuit* (Luke 18:43) and *respondet* (John 13:26).

In Acts–Revelation (1554 OCR search; 1556 OCR collation, `data/calibration/scans.md`), he moved from classical words back toward the received terms:
- *favor* (grace, χάρις) → *gratia*, e.g. the closing blessings: *Domini nostri Iesu Christi favor* → *gratia*.
- *quod ad humanitatem attinet* → *carnem* (flesh, σάρξ: Rom 9:5, 1 Cor 1:26, 10:18).
- *faustitatem* → *felicitatem* (Heb 12:17).
- In Acts 19:4, 1556 reads *baptismate baptizavit*, where Wikisource and 1760 have *baptismo lavit*. Whether 1554 had *lavit* there is not yet checked.

Wikisource's Gospels follow the 1556 revision, but its Acts–Revelation follow the early wording (as 1750 and 1760 do).

### Acts in 1573 against the early wording (stage 2, 2026-11-09)

Every place where Wikisource's Acts (the early line, with 1715, 1747, 1750) differs from 1573 was read on the 1573
page image (`data/review/acts1-28-stage2.md`, 225 corrections). 1758, 1681 and your 1726–27 text print the 1573
wording throughout; 1556, where its OCR reaches, mostly does too, but keeps the early reading at about a dozen places
(1:11 *viri Galilæi*, 10:34 *Tum*, 10:38 *sacro spiritu*, 14:15 *ad Deum immortalem*, 16:31 *fidem habe Domino
Iesu*, 19:4 *venienti*, 20:21 *Domino Iesu nostro*, 28:7 *Erant autem*), so those changes date from 1573. What the
revision does in Acts:
- **The received church words**: *synagoga* → *collegium* (all 23 places), *templum* → *fanum*, *lavari* →
  *baptizari*, *baptismo lavit* → *baptismate baptizavit* (19:4; *baptismus* → *baptisma* at 1:22, 10:37, 19:3),
  *homine natum* → *filium hominis* (7:56), *filius* → *puer* for Jesus as God's servant (4:30, as 3:13), *fidem
  habere* → *credere* (16:31, 19:4), *fortunare* → *felicitare* (3:25–26), *sacer* → *sanctus* (10:38).
- **Wording and syntax**: *hic sermo* → *hæc oratio* (6:5), *scriptura* → *literis* (1:16), *ferta obmoverem* → *munera
  libarem* (24:17), *sibi ad aliquam terram accedere videbantur* → *se alicui terræ propinquare suspicabantur*
  (27:27), *Assum prætervecti* → *soluerunt, & propius* (27:13), *verticosus* → *procellosus* (27:14), *cum potestate mihi a pontificibus præmissa* → *cum potestate & procuratione à Pontificibus accepta*
  (26:12), *supra* → *non plus* (25:6), *adsto* → *starem* (24:20), *sis acturus* → *agas* (22:26), *et* ↔ *ac*
  throughout; sentences joined across verses (9:1–2, 14:7–8, 16:12–13, 17:1–2, 18:11–12), and the letter of 15:23–29
  closed with *Valete*.
- **Verse numbers**: 1573 numbers Acts as the KJV does at 14 places where the 1760 line (Wikisource) starts a verse a
  few words earlier or later (2:8, 4:28, 4:35, 9:34, 10:31, 11:7, 11:30, 14:15, 16:7, 16:39, 17:7, 18:22, 27:28,
  28:31); it differs from the KJV at 19:40–41 (one verse) and in chapter 24 (28 verses).
- **1573's own misprints**, not followed: 13:19 *dedi eis* (for *dedit*). Its 12:15 *dicere* (a historic infinitive,
  with 1747) is followed.

### Romans in 1573 against the early wording (stage 2, 2026-11-09)

Wikisource's Romans is the early line too (with 1715, 1747, 1750); 1758 prints the 1573 text, and 1556, where its OCR
reaches, already has nearly all of the revision (`data/review/rom1-16-stage2.md`, 93 corrections, read on the 1573
page images). What differs from the early wording:
- **σάρξ, ἁμαρτία, ἅγιος, καρδία**: *humanitas* / *humana natura* → *caro* where the sense is descent (9:3, 9:5, 9:8:
  *quod ad carnem attinet*, *non carnis filii*), but *humana natura* stays at 4:1 and 6:19 in 1573 too; *vitiositas* →
  *peccatum* (7:17, 7:20, 7:23); *sacer* → *sanctus* (11:16 twice, 12:1); *animus* → *cor* (2:29 *quæ cordis est*);
  *scripturæ* → *literæ* (15:4). *Favor* stays (16:20, 16:24).
- **Other words**: *praevidit* → *prænovit* (8:29), *lenitudo* → *lentitudo* (2:4; 1556 and 1758 *lenitudinem*),
  *praeputium* → *præputiatus* (2:26, the man, not the foreskin: Castellio's note explains the masculine *ejus*),
  *mancipatus* → *emancipatus* (7:14; 1556 and 1758 *mancipatus*, but 1556 itself has *Deoque emancipati* at 6:22),
  *Amen* → *Etiam* (9:5, as he writes it at 1:25 and 11:36), and word order (1:2 *per vates suos*, 6:11 *per Iesum
  Christum*, 9:7, 9:9, 9:11 *ratum esset* moved to the end of its clause, 11:2 *suum populum*, 16:6 *nostra causa*).
  The changes at 1:2, 2:4, 6:11, 7:14 and 16:6 are not in 1556: they date from 1573.
- **Verse numbers**: 1573 numbers chapters 3 and 8 the old way, one verse short of the KJV (no break at KJV 3:23
  *nam omnes peccaverunt* or 8:21 *fore, ut ipsa*); elsewhere it agrees with the KJV where Wikisource (the 1760 line)
  does not (3:4, 3:6, 3:28, 11:18, 12:17, 15:9–11, 15:33), except at 9:12, which it starts before *sed ex vocante*.
- **The subscription** after 16:27 (*Scripta est Corinthi, missa per Phœbam, Cenchreensis ecclesiæ ministram.*) is set
  in italics under the last verse, apart from the text; Wikisource runs it into the verse.
- **1573's margins** carry glosses as well as references (1:11 *Scilicet* beside *hoc est*; 3:6 *si esset iniustus*),
  which its OCR runs into the text.

### 1 Corinthians in 1573 against 1556 and Wikisource (stage 2, 2026-11-10)

Every place where Wikisource's 1 Corinthians differs from 1573 was read on the 1573 page image (canvases 867–880;
`data/review/1cor1-16-stage2.md`, 97 corrections, 3 of them long-s slips found on a second pass). As in Romans and Acts, Wikisource prints the early wording, with
1715, 1747 and 1750; 1758 and 1726–27 print the 1573 text. Wikisource also has many slips of its own (12:25 replaced by
half of 12:26, 10:17 a line dropped, 15:42–44 *refurget* for *resurget*: long s transcribed as f).
- **The revision**: *in re christiana* → *in Christo* (3:1, 4:10), *corporis* → *carnis* (5:5, σαρκός), *humanitas* →
  *caro* (10:18 *quod ad carnem attinet*, as Rom 9:3, 9:5), *sacrum* → *sanctum* (3:17, as Rom 11:16), *cinaedi* →
  *paedicones* (6:10), *nomen* → *locum* (14:16, τὸν τόπον), *in hominibus* → *apud homines* (3:21), *infestati* →
  *insectati* (4:12, with *infestati* kept as a margin gloss), and word order (6:18 *suum corpus*, 7:13, 7:40, 9:27,
  10:15, 11:19, 15:54 *Absorpta mors est victoriose*).
- **1556 is part-way**: where its OCR can be read it already has 4:10 *in Christo*, 10:18 *carnem*, 6:10 *pedicones*, 14:16
  *illiterati locum*, 3:21 *apud homines*, but still the early 3:1 *ut in re Christiana infantes*, 3:17 *Dei sacrum est*,
  5:5 *ad perniciem corporis*, 7:5 *uacetis & deinde*, 8:10 *in deastrorum mensa*: those are 1573 changes (or 1573
  completing a revision 1556 began, since 1556 has 4:10 revised but not 3:1). Both 1556 and 1573 have *lucrificarem*
  at 9:21 beside *lucrifacerem* in 9:20 and 9:22.
- **Verse numbers**: 1573 numbers as Wikisource (the 1760 line) except at 3:21–22, where it prints 22 before *& Paulus*
  (the KJV's 3:22); neither has the KJV's 3:23, which both print inside 3:22. Both number 4:10–12 the old way (the KJV's
  4:11 *Ad hoc tempus* inside 4:10), end chapter 10 with the KJV's 11:1 *Imitatores mei estote*, and so number chapter
  11 one behind the KJV, printing the KJV's 11:34 as two verses. 1573 alone starts 13:5 at *charitas non aemulatur*.
- **The subscription** after 16:24 (*Ad Corinthios prima scripta est Philippis, missa per Stephanam, & Fortunatum, &
  Achaicum, & Timotheum.*) is set in italics apart, as after Romans; Wikisource runs it into the verse.

### 2 Corinthians in 1573 against 1556 and Wikisource (stage 2, 2026-11-10)

Every place where Wikisource's 2 Corinthians differs from 1573 was read on the 1573 page image (canvases 879–887;
`data/review/2cor1-13-stage2.md`, 45 corrections). 1573 heads it *Pauli Apostoli Epistola secunda ad Corinthios* (1
Corinthians: *Epistola prima*), with an argument *in Epistolam posteriorem ad Corinthios*. As in 1 Corinthians,
Wikisource prints the early wording with 1715, 1747 and 1750; 1758, 1681 and 1726–27 print the 1573 text.
- **The revision**: *caecas* → *torpentes* (3:13), *res* → *creatura* (5:17, καινὴ κτίσις), *sontem* → *peccatum* (5:21,
  ἁμαρτίαν), *persona* → *caro* (7:5, ἡ σάρξ), *meus favor* → *mea gratia* (12:9) and *favor* → *gratia* (13:14),
  *hujusmodi* → *ejusmodi* (9:12), *in ecclesiis* → *in ecclesias* (8:1), *quidem* → *equidem* (12:6), and word order
  (1:14 *vestra sumus*, 8:7 *omnibus in rebus*, 8:11 *est voluntatis*). **1556 already has all of these** where its OCR
  can be read (all but 9:12 and 13:14, which it garbles or lacks): unlike 1 Corinthians, 2 Corinthians was revised in full by 1556. The one 1573 change found is 10:12
  *Nec enim ausimus* (1556 *audemus*); 13:4 *per Dei in nos potentiam* (Wikisource and 1750 *in vos*, the Greek's
  εἰς ὑμᾶς) is 1573's, with 1758 and 1681, where 1556's OCR lacks the clause.
- **1573's misprints?** Three readings of 1573 go against 1556 and the sense, and 1758 (and at 11:28 1681) repeats
  them, as it follows 1573: 5:10 *ferat quique* (1556 also *quique*), 11:28 *quae me quotidiana destinent* (1556
  *distinent*), 12:7 *qui me tondat* (1556 *tundat*, κολαφίζῃ). The text keeps *quisque*, *distinent*, *tundat*.
- **Verse numbers**: 1573 numbers chapter 1 with 23 verses (its 21 holds the KJV's 1:21–22), chapter 7 with 16 (as
  the KJV; Wikisource 15) and chapter 13 with 13: like Wikisource it prints the KJV's 13:13 *Salutant vos sancti omnes*
  inside its 12, so the blessing is its 13 (the KJV's 14).
- **The subscription** after the blessing (*Ad Corinthios secunda scripta est Philippis Macedoniae, missa per Titum &
  Lucam.*) is set in italics apart, as after Romans and 1 Corinthians; Wikisource runs it into the verse.

### Galatians–Colossians in 1573 against 1556 and Wikisource (stage 2, 2026-11-11)

Every place where Wikisource differs from 1573 was read on the 1573 page image (canvases 889–904;
`data/review/gal1-6-stage2.md`, `eph1-6-`, `phil1-4-`, `col1-4-stage2.md`, 164 corrections). As in Romans and
Corinthians, Wikisource prints the early wording (*favor*, *fiducia*, *res*, *corpus*), with 1715, 1747 and 1750 often;
1758, 1681 and 1726–27 follow 1573.
- **The revision**, already in 1556 where its OCR can be read: *favor → gratia*, *fiducia → fides* (Gal 2–3, 10×),
  *nova natura → nova creatura* (Gal 6:15), *corpus → caro* (Eph 6:5, Col 3:22), *fortunavit → felicitavit* (Eph 1:3),
  *ambire → aemulari* (Gal 4:17–18), *dedit → dedidit* (Gal 1:4, Eph 5:2, 5:25).
- **1573's own changes against 1556** (recorded as variants; the text follows 1573): Gal 3:19 *sequestrum* (1556
  *sequestrem*), 4:14 *angelum* (*nuncium*), 4:17 *nos* (*uos*), 5:2 *circumcidemini* (*circumcidamini*) and *nihil
  vobis* (*uobis nihil*), 5:6 *operans* (*agens*), 5:12 *excidantur* (*excindantur*); Eph 2:21 *sanctum* (*sacrum*),
  4:18 *duritiem* (*torporem*), 4:21 *Si modo* (*Siquidem*); Phil 4:15 *et acceptorum* added to the text (1556 has it
  in margin note b), 4:19 *quibus* (*quicquid*); Col 2:12 *collocatam* (*collatam*).
- **Kept against 1573 with 1556**: Col 2:5 *at animo quidem* (1573 *ac*, against *quamvis*).
- **Verse numbers**: 1573 prints Gal 5:22–23 as one verse (canvas 892) and ends Colossians 3 with the KJV's 4:1
  (canvas 903), as Wikisource does. Its Col 4:8 margin gives Castellio's alternative *aliàs nostrarum rerum statum
  cognoscatis*.
- **Subscriptions** set in italics apart after each epistle, as after Romans and Corinthians.

### 1 Thessalonians–Philemon in 1573 against 1556 and Wikisource (stage 2, 2026-11-11)

Every place where Wikisource differs from 1573 was read on the 1573 page image (canvases 904–916;
`data/review/1thess1-5-stage2.md`, `2thess1-3-`, `1tim1-6-`, `2tim1-4-`, `titus1-3-`, `phlm1-stage2.md`, 111
corrections). Wikisource again prints the early wording (*favor* in every greeting and blessing, *Haereticum*, *in
corpore*), often with 1715, 1747 and 1750; 1758, 1681 and 1726–27 follow 1573.
- **1573's own changes against 1556** (recorded as variants; the text follows 1573): 1 Thess 3:11 *paterque* (1556
  *pater*), 4:8 *nos* (*uos*), 4:14 *in Christo obdormiverint* (*per Christum obdormiverunt*), 4:16 *cum … cum …
  cumque* (*in praeconio, in … voce, in[que]*), 5:2 *esse venturam* (*venturam esse*); 2 Thess 1:6 *sicut* (*ut*), 2:13
  *fidemque veritatis* (*verique fidem*); 1 Tim 1:5 *Enimvero* (*Atqui*), 2:4 *ad veritatis* (*ad veri*), **3:16
  *apparuit in carne*** (1556 *Deus extitit in corpore*; Wikisource, 1715, 1747, 1750 *apparuit in corpore*), 4:2
  *inustam* (*iniustam*); 2 Tim 3:10 *assequutus* (*affectatus*); Titus 1:16 *ad omne bonum opus* (*ad omnem rem
  bonam*). 1556 is cited from its OCR.
- **1573's misprints kept out**: 1 Thess 2:8 *ſic vos* (1556 and every other printing *sic nos*, as *fuerimus* and
  *vobis* require); 4:1 *igiturs, fratre*.
- **Verse numbers**: 1573 has no 1 Thess 3:11 (its 10 runs on into *Ipse Deus paterque*, so its 11–12 are the KJV's
  12–13); it numbers *Amen* as 1 Tim 6:17. It begins 1 Tim 1:4 at *neve fabulas*, Titus 3:6 at *quo nos*, and prints 1
  Thess 5:16, 17, 18 as the KJV, where Wikisource sets those words a verse off; the text follows the KJV.
- **Castellio's L. … G. marks** at 2 Tim 3:4 (*L. caeci et G. voluptatis*), in 1573 and 1556; 1758, 1715 and 1750 drop
  them. As at Matt 19:4, the marks go and the words stay.
- **Subscriptions** set in italics apart after each letter, as after the earlier epistles.

### Hebrews and James in 1573 against 1556 and Wikisource (stage 2, 2026-11-12)

Every place where Wikisource differs from 1573 was read on the 1573 page image (`data/review/heb1-7-stage2.md`,
`heb8-13-stage2.md`, `jas1-5-stage2.md`; 79 corrections). **In 1573 Hebrews stands after Jude** (canvases 929–937, the
last of the letters); James follows Philemon (canvases 916–919). Wikisource again prints the early wording, often with
1715, 1747 and 1750; 1758, 1681 and 1726–27 follow 1573.
- **1573's own changes against 1556** (recorded as variants; the text follows 1573; 1556 from its OCR): Heb 1:13 *ad
  dexteram meam* (*ad meam dexteram*), 2:18 *dum tentaretur, potest, qui tentantur subvenire* (*periclitando, potest
  periclitantibus*), 3:8, 3:15, 4:7 *indurare corda vestra* (*mentes obfirmare vestras*), 4:10 *in ejus requietem* (*in
  Dei requiete*), 5:6 *in aeternum* (*in perpetuum*), 5:7 *pro sua religione* (*pietate*), 7:2 *rex interpretatur*
  (*regem sonat*), 7:25 *adeunt* (*adeant*); *sanctuarium* for *sacrarium* at 9:1, 9:8, 9:12, 9:24 (twice), 9:25, 10:19,
  13:11, and 9:3 *quod sanctissimum sanctuarium appellatur, aureum habens thuribulum* (*quod sacrarium sanctius
  appellatur, auream habens aram suffitoriam*); 11:3 *ex non extantibus* (*ex ijs quae non extabant*, which 1573's own
  annotation still quotes); 11:23 *quod … veriti non fuerunt* (*qui … veriti non sint*); 12:1 *onere, ambitiosoque*
  (*fastu, tenacique*). Jas 1:4 *perfectum opus* (*perfectam actionem*), 2:13 *pietatem … pietas* (*misericordiam …
  misericordia*), 2:22 *adjuverit* (*adiuuaret*), 3:17 *pietate* (*misericordia*). Several of the Hebrews changes match
  the Clementine Vulgate (*obdurare corda vestra*, *qui tentantur*, *in aeternum*, *interpretatur rex justitiae*), yet
  1573 prints no *L.* … *G.* marks there: whether Castellio or Perna's editor made them cannot be told from the print.
- **1573's misprints kept out**: Heb 7:5 no *ducentes* (*qui à Leui genus ſacerdotium ineunt*, canvas 932; the clause
  needs it; 1556 and the early line have it, 1758 and 1726–27 follow 1573 without it; 1556 read again 2026-12-11,
  e-rara page 10282450, *genus ducentes*); 11:4 *mortuis adhuc loquitur*
  (1556 and every other printing *mortuus*).
- **Verse numbers**: 1573 numbers Heb 7:28 at *Hoc enim semel fecit* (so its 7:29 is the KJV's 7:28) and 8:14 at *Quod
  autem antiquatur*; the KJV's numbering is kept (`data/versification/Heb.draft.edits.tsv`). Jas 4:11: 1573's verse 10
  runs on to *Nolite alius alii detrahere*, and neither 1573 nor 1556 has the early line's *Fratres* there.
- **Castellio's L. … G. marks** at Jas 5:3 (*L. Pœnam G. vobis congessistis*), in 1573, 1556 and 1681; 1758, 1715,
  1747, 1750 and 1726–27 drop them. As at Matt 19:4, the marks go and the word stays.
- **Subscription** after Hebrews: *Missa ex Italia per Timotheum.* in italics under 13:25.

### 1 Peter–Jude in 1573 against 1556 and Wikisource (stage 2, 2026-11-12)

Every place where Wikisource differs from 1573 was read on the 1573 page image (`data/review/1pet1-5-stage2.md`,
`2pet1-3-stage2.md`, `1john1-5-stage2.md`, `2john1-stage2.md`, `3john1-stage2.md`, `jude1-stage2.md`; 93 corrections).
1573 prints them after James and before Hebrews: 1 Peter on canvases 920–923, 2 Peter 923–924, 1 John 925–928, 2 and
3 John and Jude 928–929. Wikisource again prints the early wording, mostly with 1715, 1747 and 1750; 1758, 1681 and
1726–27 follow 1573. **1 John was revised for 1573 more than any letter so far**: *amor* for *caritas* through 4:7–18,
*quia* for *quod*, *corporatum* (4:2–3, 2 John 7), *credere in nomen* for *nomini fidem habere* (3:23, 5:10, 5:13).
- **1573's own changes against 1556** (recorded as variants; the text follows 1573; 1556 from its OCR, whose two
  columns run together on pages 10282446–47): 1 Pet 1:20 *Provisi* (*praecogniti*), 2:2 *alienum a fraude*
  (*infraudulentum*), 2:8 *inobedientes* (*diffidentes*), 3:6 *cujus factae estis filiae, dum bene facitis* (*ex qua vos
  procreatae, recte facite*), 3:20 *Qui olim non paruerant, quum semel* (*quibus olim persuasum non fuerat, cum*), 3:21
  *stipulatio* (*testificatio*), 5:5 *modestia ornamini* (*modestiam complectemini*), 5:9 *fide* (*fiducia*); 2 Pet 1:19
  *in cordibus vestris* (*in vestris animis*), 3:16 *Ut in* (*& in*); 1 John 2:4, 2:12–13 *quia* (*quod*), 3:4 *noxa*
  (*crimen*), 3:23, 4:9 *suum filium*, 4:10, 4:20 *qui possit amare* (*quo pacto potest amare*), 5:10, 5:13 (twice).
  Doubtful from the OCR alone: 1 Pet 1:2, 4:3, 4:11, 5:10; 2 Pet 2:5. 2 John, 3 John and Jude show none.
- **Shared by 1573 and 1556, against the Greek and the early line** (kept, as the base; for Nathan's eye): 1 John 4:4
  *qui in nobis* (ὁ ἐν ὑμῖν; Wikisource *vobis*); Jude 6 *ad magni Dei judicium* (μεγάλης ἡμέρας; Wikisource and the
  other printings *diei*); 1 Pet 5:8 *adversarius noster*; 1 Pet 1:4 *invietam* (for ἀμάραντον, apparently Castellio's
  word from *viētus*).
- **1 John 5:7–8, the Comma Johanneum**: 1573 prints the heavenly witnesses in parentheses, *( in cœlo, pater, sermo,
  & spiritus sanctus: & hi tres unum sunt. 8 Item tres sunt, qui testantur in terra )*, with the margin note *Hæc ( )
  in quibusdam exemplaribus non extant*; 1556 has the same words in square brackets, its note in pieces. 1758 and
  1726–27 keep the parentheses; Wikisource, 1747 and 1750 the words without them. The edition keeps the words and the
  parentheses, the only trace of Castellio's mark once the margin notes are gone.
- **Word order across verses**: at 2 Pet 1:17–18 1573, 1556 and 1758 put the voice's words (*hic est meus carissimus
  filius, in quo me oblecto*) after *in sacro monte* at the end of 18, where the Greek and the KJV have them in 17;
  the edition follows 1573 under the KJV's numbers. 1 Pet 1:24: *Aret herba, caditque flos* in 24, as 1573 and the KJV.
- **1573's misprint kept out**: 1 Pet 4:16 *aut si ut Christianus* (1758 copies it) for *At* (εἰ δέ).
- **Verse numbers**: 1573 numbers 3 John's greetings as verse 15; joined to 14, the KJV's
  (`data/versification/3John.draft.edits.tsv`).
- **Names**: 3 John 1 *Caio* in 1573 and 1556; the edition keeps *Gāius*, as settled. *Gomorra* (1573, Jude 7), as
  the settled Genesis (decision 46).

### Revelation in 1573 against 1556 and Wikisource (stage 2, 2026-11-12)

Every place where Wikisource differs from 1573 was read on the 1573 page image (`data/review/rev1-11-stage2.md`,
`rev12-22-stage2.md`; 74 corrections). In 1573, Revelation follows Hebrews on canvases 937–948. 1556's OCR has it on
pages 10282454–63. Wikisource prints the early wording throughout, mostly with 1715, 1747 and 1750; 1758, 1681 and
1726–27 follow 1573.
- **Wikisource's gaps**: Rev 3:1 is missing whole (its chapter 3 starts at verse 2), as are 7:5's *Ex Gaddi duodecim
  millia*, 5:11's *et decies centena millia* and 21:21's *unionibus singulae*. All of these are in 1573 and in 1556's
  OCR.
- **Castellio's revisions before 1556** (1556 agrees with 1573 against the early line): 1:4 *gratiam* (*favorem*); 1:13
  and 14:14 *hominis filio* (*homine nati*); 3:15 *qui* (*quod*); 8:10–11 *qua … delapsa: … conversa est*; 16:1
  *saevitiae Dei*; 20:6 *quin* (*quia*); 21:8 and 22:15 *deastricolas* (*divicolas*); 21:25 *illic* (*ibi*); 22:7
  *paret* (*pareat*); 22:11 *nocentior fiat … sanctior fiat* (*nocere pergat … sanctus esse pergat*).
- **1573's own changes against 1556** (recorded as variants; the text follows 1573):
  - 2:7 *arbore vitae* (*vitali*)
  - 2:10 *coronam vitae* (*vitae coronam*)
  - 2:13 *etiam iis temporibus, quibus Antipas* (*meisque temporibus Antipas*)
  - 11:19 *arca foederis in ejus templo* (*foederis ejus in ejus templo*)
  - 16:5 *sanctus* (*augustus*)
  - 19:8 *datum est … vestiri* (*mandatum est, ut … induatur*)
  - 20:4 *animas … eae* (*animos … Ii*)
  - 21:9 *cladum* (*cladium*)
  - 21:24 *gloriam suam* (*suam gloriam*)
  - Doubtful from one OCR reading: 5:10 *in terra* (1556 *in terris*).
- **Verse numbers**: 1573 (with Wikisource) puts the KJV's 10:2 inside 10:1, so chapter 10 has 10 verses; the verse is
  split at *Habebat autem*. Within the KJV's numbers, 1573 sets the boundaries of 10:2–3, 10:5–6, 19:6–7 and 21:10–11
  as the KJV does, and the edition follows it. It numbers against the KJV at 17:9–10, 20:9–10, 21:20–21 and 22:3–4,
  where the KJV's numbers are kept.
- **The book's frame in 1573**:
  - The title is *APOCALYPSIS IOHANNIS THEOLOGI, HOC EST, PATEFACTIO*.
  - Castellio's annotation follows the title. He says the author is doubted, and he confesses he barely understands
    "*vix millesimam partem*" of the book.
  - Athanasius's argument comes next.
  - At the end (canvas 948): *NOVI TESTAMENTI FINIS*, then a note to the reader beginning *Habes, Lector, quæ nos in
    præsentia potuimus*, which promises more and better if God wills, then *ERRATA SIC CORRIGITO* for the Old Testament.
  - 1556's OCR ends with its own *Novi Testamenti finis*. The *Habes, Lector* note was not found in it (pages
    10282460–79 searched).

### Genesis 1–27 in 1738, 1750 and Wikisource (collation of the settled text, 2026-11-12)

Nathan's settled Genesis 1–27 (his work before the pipeline) was collated against 1738, the Old Testament base, and
every place was read on 1738's archive.org page images (`data/review/settled-1738-gen1-13.md`, `settled-1738-gen14-27.md`).
- **Wikisource's Genesis appears to come from the archive.org (ABBYY) OCR of 1738.** At 13:15 it reads *tui*, the OCR's
  *tu* run into the margin verse number 15. At 9:3 it reads *concede*, as the OCR does, where the page has *concedo*.
  Its slips passed into the settled text: 4:8 *Cainum* (1738 *Cainus*), 5:22 *gentium* (*genitum*), 9:15 *facta*
  (*facti*), 13:15 *tui* (*tu*), 17:12 *es* (*ex*), 25:13 *Nabaiothua* (*Nabaiothus*), 27:33 a lost *&*.
- **1750 follows 1738 closely**: it shares every real reading in Genesis 1–27, including 1738's slip *Masina* at 25:14
  (1738's own 1 Chr 1:30 has *Masma*), and some of the same line breaks (*Masi-na*, *for-tunatus*, *con-sideto*). It is
  not a line-for-line reprint (only about a quarter of the hyphenated words are shared). So 1750 is weak independent
  support against 1738.
- **Castellio's marks in the Old Testament**: 1738 prints *G. lect. … H.* (1750 *Gr. lect. … Hebr.*) around readings
  from the Greek, e.g. Gen 21:9 *pepererat G. Isaaco filio suo H. illudentem*, the Septuagint's μετὰ Ἰσαὰκ τοῦ υἱοῦ
  αὐτῆς; the 1573 New Testament marks *L. … G.* in the same way.
- **The marks in Genesis, and readings against the Hebrew** (the OT notes search, 2026-11-18, `data/review/gen-notes.md`):
  the 1738 and 1750 OCRs show five marked places, 4:8, 11:12–13 (Cainan, with the Septuagint), 21:9, 32:29 (*G.L.
  quippe quod esset mirabile, H.*, read on 1738 leaf 94; not in Brenton's LXX, so Castellio's Greek source there is
  unidentified) and 44:6. The OCR may miss marks. 1750 also marks *G. L. et Mariam eorum sororem H.* at Exod 6:20.
  Both printings have 8:14 *septimodecimo* (the Hebrew 27th) and 29:27–28 the second seven years before Rachel (the
  Hebrew a week; Josephus, *Ant.* 1.302, as Castellio). At 44:2 1573 prints *ſcyphum ſuum aureum* (canvas 53, read on
  the page), as do 1726 and 1738; **1750 corrects it to *argenteum*** (the Hebrew, and Castellio's own 44:6): a
  posthumous editor's correction, or a reading of an earlier printing (1551–1556 not checked).
- **1738's footnotes**: lettered glosses at the foot of the page (2:11–13 name the rivers *Ganges* and *Nilus*), not
  printed in the edition.

### Judges in 1738, 1750 and Wikisource (stage 2, 2026-11-19)

Every verse of Wikisource's Judges was read against 1738's page images (leaves 292–318), with 1750's OCR at every larger
difference (`data/review/judg1-21-stage2.md`, 170 corrections and 23 more found later; `judg1-21-stage2-readers.md`).
- **Wikisource's Judges is a loose transcript, not of 1738 alone.** Besides its typing slips it leaves out clauses
  (14:13 *Quumque illi conditionem accepissent … sic proposuit*, 14:15 *an enim se illuc … detrimentum?*) and words
  (11:1 *Erat*, 13:22 *nam*, 13:23 *umquam*, 18:6 *iter illud*), doubles words (9:23, 15:9), opens 2:1 with the chapter
  summary's *Contra Israelitas Iouæ nuntius* for the verse's *Adscendit autem Iouæ nuntius*, and changes names and
  forms: *Philistini* for 1738's *Palaestini* through chapter 16 (and 13:1 *Philistaeis*), *-enes* for *-enses*
  (1:27–31), *Jabisenses* for *Iabenses*, 21:12 *Silonem in Chanaan situm* for *Siluntem in Chananæa sita*, 17:10
  *pastor* for *pater*, 16:10 *vincula* for *vitilia*, 6:24 *Pacii ovium* for 1738's one word *Paciiouium* (Castellio's
  *Pacijovium*, as Exod 17:15 *Signijovium*). In a few places it agrees with **1750 against 1738**: 1:12 *Calebus*
  (1738 *Chalebus*), 1:35 *quam* (1738 *quamquam*), 4:11 *Hobani* (1738 *Hobabi*), 6:11 *Iouae* (1738 *Ioæ*, Joash,
  which the sense needs). Whether Wikisource's source for Judges was 1750 or another printing was not checked.
- **1750 against 1738 elsewhere**: 1750 shares 1738's readings at nearly every place checked, including the misprint
  20:23 *conferere*; it corrects 1738's 19:9 *deuectus* to *devexus* (the sense) and its spelling differs in the usual
  ways (OCR).
- **1738's footnotes in Judges** (not printed in the edition): 1:8 *scilicet arce ab hostibus retenta, nam paullo post
  negantur inde exacti Iebusæi*; 2:9 *Hæc in Iosua vocatur Thamnathasara*; 3:15 *læua manu pro dextra vtentem*; 10:12
  *Græcus et Latinus legerunt Chananæis* (on *Maoniis*); 18:30 *in Hebræo est Manassis: sed in Latino Mosis, quod puto
  rectius*; 18:31 *hinc adparet, librum hunc scriptum esse post captiuitatem*; 19:29 *erat enim mortua*; 20:16 *qui
  sinistris manibus pro dextris vterentur*; 20:41 *[a] decem millibus electis, supra memoratis*. **They are
  Castellio's** (read 2026-11-19, `data/review/judg-notes-1554.md`): all nine, and 1738's notes d–f at 14:12, 14:15,
  14:17, are the lettered glosses printed in the margin of the 1554 text itself (MDZ bsb10196330, canvases 137–150,
  columns 249–276), which 1738 copies word for word but for spelling (*paullo*, *dextra*, *dextris*, *adparet*); 1738's
  19:29 and 20:41 notes are at the KJV's 19:28 and 20:42. 1554 has eight more marginal glosses (5:11, 5:16, 5:22, 6:3,
  8:2, 8:21, 9:9, 9:13) the stage-2 readers did not record in 1738 (whether 1738 prints them not checked). The margin at
  14:15 reconciles the Greek's fourth day with the Hebrew's seventh. Castellio's marks *L. cognatis suis H.* (4:11) and
  *G.* … *H.* (16:13–14: the *H.* closes 16:14).
- **Castellio's 1554 annotations on Judges** (*IN LIB. IVDICVM*, the end of the volume, canvas 824, column 344, to canvas
  825, column 345, where *IN RVTHAM* begins): twelve, under the heads of chapters 5, 8, 11, 12, 14, 15, 17 and 18; among
  them 18:2, where he explains *suorum militum abiectissimos* (בני חיל "soldiers", and the meanest sent *ut facilius
  fallerent*), 8:16 (he reads וידש for וידע), 5:14 (the Greek's "in the valley"), 15:8 and 14:20 (Josephus).
- **A revision after 1554**: 2:9 *Thamnatare* (1554, canvas 138; Wikisource the same) became *Themnathare* (1738, and
  1750's *Themnatare*); which printing changed it is not checked.

### Ruth in 1738, 1554 and 1573 (phases 1–2, 2026-11-19)

Read on the page images (`data/review/ruth1-4-transcription.md`, `ruth-notes-1554.md`; crops in `sources/mdz-1554/`,
`sources/mdz-1573/`).

- **1738** (leaves 318–321): Ruth begins mid-page under Judges 21; chapter 1 numbered 1–23 (the KJV 22). Four lettered
  footnotes (1:8 m, 1:10 n, 1:13 a, 1:20 b) and an asterisk at 3:16 after *venit:* with no footnote on either page.
  Printing slips: 1:14 *hærebat,etNoe-*, 3:2 *pu-* / *ll is*, 3:7 *QuumqueBoozus*. Not printed in the edition.
- **1554** (MDZ bsb10196330): the text of Ruth on canvases 150–152 (columns 276–280), with four lettered margins, all in
  chapter 1 (1:8, 1:10, 1:13, 1:20) and no mark at 3:16. **1738's footnotes at 1:10, 1:13 and 1:20 are those margins**,
  changed only in spelling. 1738's 1:8 note (*me, propter vestros maritos*) is not 1554's (*a ueſtros maritos, dũ
  uiuerent.*, canvas 150); it is first seen in 1573 (canvas 186, *a me, ꝓpter veſtros maritos.*). Whether Castellio
  or 1573's editor revised it is not known (1551 and 1556 not checked).
- **Castellio's 1554 annotation on Ruth** (*IN RVTHAM*, *EX CAP. III.*, canvas 825, column 345, about 45% down the left
  column): one note, on *Illa in oppidum ad ſocrum uenit*: the Hebrew's masculine *venit* he takes for a mistake, from
  the sense and the old version, as he takes יגאל for תגאל in the next chapter (4:4). The edition notes it at 3:16
  (`ruth-notes.md`). 1738's asterisk at 3:16 stands where the annotation's lemma ends; a mark of it: 1 Samuel's fourteen asterisks stand at its fourteen 1554 annotations (below, 2026-11-20).
- **1573** (bsb10141277, canvases 186–187): an *Argumentum in totum librum Ruthæ*, chapter summaries, verse numbers
  (chapter 1 has 23, as 1738); it prints the 3:16 annotation inside the book, under *ANNOTATIO.* after chapter 3,
  shortened (without the comparison with 4:4) and with its lemma numbered 16. Whether 1573 does this elsewhere in the
  Old Testament is not checked.
- **Changes after 1554**: 1:18 *contradicere deſijt* (1554) → *diſſuadere deſijt* (1573; 1738 *dissuadere desiit*);
  1:20–21 *Noemin* → *Noemim* (1573, 1738); in the 1:20 margin *Noemi* → *Noemis* (1573, 1738).

### 1 Samuel in 1738 (phase 1, 2026-11-20)

Read on the page images, every line, by eighteen readers (`data/review/1sam1-31-transcription.md`, the readers' notes
in `1sam1-31-transcription-readers.md`); 1554 and 1573 compared in phase 2 by two notes readers (`1sam-notes-1554-a.md`,
`-b.md`; crops in `sources/mdz-1554/`, `sources/mdz-1573/`), the key places seen by Claude. Verses are the KJV's
unless 1738's are named.

- **1738** (leaves 322–357, *REGVM LIBER I.*): the book begins at the head of leaf 322 and ends on leaf 357 above
  *REGVM LIBER II.*; each chapter has its italic summary and a drop capital. 1738's verse counts differ from the KJV's
  in twelve chapters (2: 39 against 36; 6: 20/21; 13: 22/23; 15: 34/35; 19: 25/24; 20: 43/42; 21: 16/15; 23: 28/29;
  24: 23/22; 26: 26/25; 28: 26/25; 31: 14/13), and its chapter 2 opens with Hannah's song, *Et Anna his verbis
  supplicauit:* closing its 1:28. Wikisource's 1 Samuel follows 1738's numbering.
- **36 lettered footnotes**, almost all glosses on the sense (*ministret.*, *scilicet hominum.*, *contemtores.*,
  *Sciebam, te adfuturum …*, *Iurare vocat religiose adfirmare …*). One is textual: at 12:15, on *G. vestrum regem H.*,
  *in Hebræo est, patres vestros: sed in Græco melius, vt mihi videtur.* One in chapter 25 cites *Esa. 38. et Ps. 116.*
  The note on *claritatem* at 28:6 (*per Pontificem, qui hæc verba, Claritas et Integritas, gestabat in monili,*) ends
  in a comma at the foot of leaf 353, and the foot of leaf 354 does not continue it: printed unfinished (seen by Claude).
  **35 of the 36 are Castellio's own 1554 lettered margins**, changed only in spelling (canvases 153–171); the exception,
  4:21 *i) periit gloria*, is first found in 1573 (canvas 190). 1738 leaves out one 1554 margin (16:6 *hic, ô Ioua*). The
  28:6 note ends *in monili.* in 1554: 1738's comma is its own slip.
- **Castellio's marks** in the text: *G. … H.* at 2:8 (*Qui et precantibus vota … facit in terris*, inside Hannah's
  song), 12:14, 12:15, 17:43 (twice, the second *G* without its stop) and 17:49; *G. L. … H.* at 5:6 (twice), 11:1 and
  22:9; *L. … H.* at 9:1 (*filii Sarethi*).
- **Fourteen asterisks with no footnote** on their pages (1738's 1:3, 6:8, 6:17, 8:12, 12:17, 13:1, 14:36, 17:4, 17:12,
  20:18, 28:17, two in chapter 25 and one in chapter 30; rows in the readers' notes); 1750's OCR shows none at the
  places checked. **Each marks one of Castellio's 1554 annotations**: the fourteen annotations on 1 Samuel (*IN LIBROS
  REGVM*, canvas 825 column 345 to canvas 826 column 347: 1:3, 6:8, 6:18, 8:12, 12:17, 13:1, 14:36, 17:4, 17:12, 20:19,
  25:20, 25:27, 28:17, 30:2) stand where the fourteen asterisks do, in the same order, each at the end of its lemma.
  With Ruth 3:16 that is fifteen of fifteen: 1738 marks the places of the annotations without printing them. At 13:1
  the asterisk replaces the two daggers 1554 prints in the text for the lost numbers (*annũ agens † & regnauit in
  Iſraelitas annos † duos*, canvas 159, seen by Claude); the annotation calls the place *mutilatum* and gives Saul
  forty years from Acts 13 and Josephus (canvas 825, seen). 1573 prints some of the annotations inside the book as
  *ANNOTATIO* (12:17 and 13:1 after chapters 12 and 13, canvas 195; 25:27 on canvas 205), as it does Ruth's; whether
  all fourteen are there is not checked. Two lemmas do not match 1554's own text (14:36 *perimerent*, 6:18 *illud*).
- **Castellio's marks are his**: the *G. … H.*, *G. L. … H.* and *L. … H.* marks at 2:8, 5:6, 9:1, 11:1, 12:14, 12:15,
  17:43, 17:49 and 22:9 are already printed in 1554 (1554 also has a stray *H.* at the head of 5:6, which 1738 drops);
  1573 has those at 17:43 and 17:49.
- **20:30 *improbæ***: 1554 (canvas 165, column 305, seen by Claude) and 1573 (canvas 201) print *O' improbæ, inquit,
  contumacisq; matris progenies*, which Castellio's margin explains (*Saulus improbæ filium vocat improbum*); 1738, 1750
  and Wikisource print *improbe*, a later printer's change (which printing made it is not checked). 28:6: 1554 *per
  Claritatem*, 1738 *claritatem*.
- **Printing slips**, kept in the printed text: 1738's 14:6 has the margin "5"; 1738's 2:6 a second "5"; 26:6 *cum co*
  (seen by Claude); 30:5 *D uidis*, the *a* fallen out (seen); 29:9 *dininus*; 31:9 *nuntios* (seen; 1750 and Wikisource
  *nuntius*); 12:20 *Iona* (a turned *u*); many commas with no space after them.
- **1 Sam 13:17 *in fines Saulis*** (2026-11-28, notes pass under decision 88, `data/review/1sam-saulis.md`): 1554
  prints it so (canvas 159, column 293, line 58; crop read by Claude, *in fines Saulis:al-*), 1573 too (search API:
  *Ephraim verſus contenderat, in fines Saulis*, canvas 195; note 1573's *Ephraim* where 1554 and 1738 have *Ephram*;
  not seen on the page), and 1738. The Hebrew is שׁוּעָל, the Vulgate *Sual*; Castellio's King Saul is *Saulus, -i* in
  every Old Testament verse, and his Shual of 1 Chr 7:36 is *Sualem* (1738, and 1573 by the search API). So *Saulis*
  looks like a transposition for *Sualis* in 1554 that every later printing kept; the edited text reads *Sūālis*, with a note (Nathan, 2026-11-28). 1573's name index (canvases 960,
  964: *Cis Saulis pater*, search API) uses *Saulis* as the king's genitive; not Castellio's, unverified.
- **Final audit, 2026-12-13** (`data/review/audit/1Sam/`, `data/review/1sam-audit.md`; 1573 by the MDZ full-text search
  only, not seen on the page): **4:18** 1738 prints *in deorsum delapsus*, 1573 *de ſella in dorſum delapſus* and
  Wikisource *in dorsum* (backward, the Hebrew): a 1738 slip, corrected in the edited text, kept in `text/orig/`.
  **26:7** 1738 prints *offen-|dunt Saulum* (leaf 352, enlarged), as 1573 *offendunt*; phase 1 had read it *ostendunt*
  (`data/review/1sam-orig-fixes.md`). **17:46** 1573 *cōpingit* (present), as 1738 *compingit*, against Wikisource's
  *compinget*. **22:8** 1573 *ſerui mei inſidias*, as 1738, against Wikisource's *servum meum*.

### 2 Samuel in 1738 (phase 1, 2026-11-21)

Read on the page images, every line, by fourteen readers (`data/review/2sam1-24-transcription.md`, the readers' notes
in `2sam1-24-transcription-readers.md`); the doubtful letters and indents named below seen by Claude. Verses are the
KJV's unless 1738's are named. Wikisource has no 2 Samuel; the vote used 1750 and 1726 only.

- **1738** (leaves 357–385, *REGVM LIBER II.*): the book begins on leaf 357 under the end of 1 Samuel and ends on leaf
  385 above *REGVM LIBER III.*; each chapter has its italic summary and a drop capital. Its verse counts differ from
  the KJV's in three chapters (13: 38 against 39; 14: 34/33; 17: 28/29), and it cuts many verses differently even
  where the counts agree (210 versification edits). Its 14:1 (*Interea quum rex Dauid … aueret;*) is the KJV's 13:39,
  and its 20:1 opens with the KJV's 19:43b. At 15:9 Castellio sets the KJV's 15:11 (the two hundred from Jerusalem)
  before 15:10 (Absalom's spies), so his 15:9–10 stand for the KJV's 9–11. 1726 numbers the verses as 1738 (readers'
  checks throughout); at 12:21–25, 14:25, 19:2 and 20:2 1738's margin number stands a line off the verse's start.
- **The text has no gap**: 23:1–7, David's last words (*SEquuntur Dauidis verba nouissima …*), are printed in full on
  leaf 383 (1750 the same); the vote had lost them under chapter 23's summary (an OCR fault, fixed in `ocrdraft.py`).
- **21 lettered footnotes**, the letters running f–q (leaves 357–366), then a–e (367–372), f–i (377–381) and a (384).
  Almost all glosses (*vrbes.*, *hoc est, dimicarent.*, *hoc est, Iouæ carum.* on *Iedidiam* 12:25, *decem partes,
  quod decem tribus erant.* on *decuncem* 19:43). Textual: 2:9 *Latinus Gessuræos, Græcus Thasiri.*; 2:29 *Latinus
  Bethorone.*; 4:6 *Græce, quum quidem ædium ianitrix (quæ triticum euellebat) somno oppressa dormiret,* (the LXX's
  doorkeeper); 15:7 *Iosephus 4 habet, at in Hebræo 40 sunt.* (the text's *quatuor annis*); 18:18 *nam supra cap. 14.
  dicitur filios tres …*; 24:1 *… Vid. 1. Par. 27.* Whether they are Castellio's 1554 margins (as 35 of 1 Samuel's 36
  are) is for phase 2.
- **Castellio's marks** in the text: *G. L. … H.* at 1:19 (*considera, o Israelita*), 8:8, 13:21, 14:30, 15:20;
  *L. … H.* at 1:26 (*Sicut mater vnicum amat filium …*, the Vulgate's addition, kept in the KJV's 26), 8:13, 13:37,
  15:18; *G. … H.* at 14:27, 17:3; and at 8:7–8 (*H.* after *Hierosolymam*, *G. L. ex quo … L. et altare G. et lauacra*).
- **Eleven asterisks with no footnote** (5:8, 7:7, 7:24, 12:26, 14:13, 15:7, 18:3, 18:17, 21:6, 23:3, 23:8), taken out
  of the read lines and listed; at 23:8 it stands where Castellio leaves out the Hebrew's "Adino the Eznite". In
  1 Samuel each asterisk marked one of his 1554 annotations; phase 2 checks these against *IN LIBROS REGVM*.
- **Initials**: 2:9 *Iezraelenses* and 5:15 *Iebahar* are capital I with a worn, slanted top serif, first taken for
  *l* (corrected on Nathan's reading, 2026-11-21; 1 Samuel's 1:20 *Ioua* the same, `data/review/1sam-orig-ioua.md`).
- **Printing slips and odd forms**, kept in the printed text: 3:27 *Asaclis* (1750 *Asaelis*; seen: a *c*); 11:9 *Vrjas*; 12:17 *senatcres*; 12:20 *adoranit* (a turned *u*,
  seen) and *adposito.epulatus*; 16:1 *DAuid autem. paullulum*; 19:15 *eumque* (1750 and 1726 *cumque*; seen, clear
  *e*); 20:8 *peruenernnt* (seen); 22:31 *omnib us* (a gap in the type; read *omnibus*). 12:31 *oppidis Moabitarum*
  where the Hebrew has the Ammonites is in 1726 too: Castellio's text, not a slip.

### 2 Samuel in 1554 and 1573 (phase 2 notes search, 2026-11-21)

Read on the page images by two notes readers (`data/review/2sam1-24-phase2/notes-1554-a.md`, `-b.md`; crops cached in
`sources/mdz-1554/`, git-ignored). 1554 = MDZ bsb10196330; 1573 = MDZ bsb10141277, here through its search API only.

- **1554's text** (*REGVM LIB. II*): canvases 171–186, columns 317–346 (read to 24:9); sixteen lettered marginal glosses
  (twelve in 1–12, four in 13–24), lettered afresh in each chapter.
- **The annotations** *IN II. LIB. REGVM*, with no preface: canvas 826 (columns 347–348) and 827 (column 349), then *IN
  III. REGVM*. Eleven on 2 Samuel: 5:8, 7:7, 7:23, 12:26, 14:13, 15:7, 18:3, 18:17, 21:6, 23:3, 23:8.
- **1738's asterisks mark them**: each of the eleven footnote-less asterisks stands at the lemma of one annotation, in
  order, one for each; with 1 Samuel's fourteen and Ruth's one, twenty-six of twenty-six. 21:6's raised mark at
  *Darentur* is not one of them (that chapter's annotation is at *monte*). At 5:8 1554 prints a dagger in the text where
  the sentence breaks off (*Dauidi inuiſos † ex quo*, canvas 173) and its annotation calls the place mutilated; 1738 an
  asterisk, as at 1 Sam 13:1.
- **1738's 21 footnotes**: sixteen are 1554's margins. 15:7 (*Iosephus 4 habet …*) is a digest of the 1554 annotation;
  6:23 (*scilicet ex Dauide …*) is probably 1573's (search hit *ex Adriele*, canvas 212; the page not seen); 8:18, 9:9 and
  24:1 were found in neither 1554 nor (by the search) 1573: unverified whose.
- **Annotations written against another wording**: the lemmas of 7:23 (*in terris*; the text *tuæ terræ*) and 14:13
  (*iſtam cõtra diuinum populum*; the text *iſtam diuini populi periculo rationem*), as 1 Sam 6:18 and 14:36.
- **12:31 revised after 1554**: 1554 *& calcaria excruciatos* (canvas 177, column 330, read on the zoom); 1573 (search)
  and 1738 *excruciatos, & per laterariam fornacem traiectos* (the Hebrew's brick-kiln). By Castellio or not is unknown
  (1556 not checked). All three print *omnibus oppidis Moabitarum* where the Hebrew has the Ammonites.
- **His stated grounds**: 15:7 *quatuor* rests on Josephus and the ease of reading ארבע for ארבעים, not on the Greek
  (Brenton's LXX has forty); 18:3 (עתה for אתה, "with the Greek and Latin translator") and 21:6 (בהר for בחיר) are
  emendations he states; at 23:8 he translates partly from 1 Chr 11, Samuel's Hebrew being corrupt, keeping 800 with
  Josephus.
- **1573 prints annotations inside the book**: 12:26 (canvas 215) and 23:3 (canvas 224, with the side-note
  *Religiosus*), as it did 1 Samuel's.
- **Castellio's marks** at 1:19, 1:26, 8:7, 8:8, 8:13, 13:21, 13:37, 14:27, 14:30, 15:18, 15:20, 17:3 are all in 1554's
  text; 14:27's carries the margin reference *3.Reg.15* (Abijam's mother, 1 Kgs 15:2).
- **Final audit, 2026-12-14** (`data/review/2sam-audit.md`): 1573 (search) prints *in cubile meridiabatur* (4:5) and *a
  flumine Gaa* (23:30; *Gaa* also at 1 Chr 11:32), both kept. 1738 prints *abfu-|turum* at 12:10 (leaf 368, column 1,
  line 75, an f, not a long s), which phase 1 had read as *absu-*; 1573's search found neither spelling.

### 1 Kings in 1738 (phase 1, 2026-11-22)

Read on the page images, every line, by fifteen readers (`data/review/1kgs1-22-transcription.md`, the readers' notes
in `1kgs1-22-transcription-readers.md`); the places named below as seen were seen by Claude. Verses are the KJV's
unless 1738's are named. Wikisource has no 1 Kings; the vote used 1750 only.

- **1738** (leaves 385–429, pp. 323–357, *REGVM LIBER III.*): begins on leaf 385 under the end of 2 Samuel and ends
  at the top of leaf 429 (*patris exemplo læsit.*) above *REGVM LIBER IIII.* Its verse counts differ from the KJV's
  in four chapters (1: 54 against 53; 7: 52/51; 21: 28/29; 22: 54/53, following the Hebrew from 22:44), and it cuts
  many verses differently where the counts agree (196 versification edits). Its 3:1 opens with the KJV's 2:46b
  (*Confirmato regno,*), its 13:1 is the KJV's 12:33, and its 15:1 opens with the KJV's 14:31b.
- **The archive.org scan** (`bibliasacraexseb01cast`) photographed some leaves twice: the hOCR has leaves 386–389,
  410–413, 424–425 and 830–831 that its page images leave out (second shots of pages on other leaves). Pages 324–325,
  read on both shots, agree in all but one word (1:44 *cumque*, seen on leaf 391).
- **15 lettered footnotes**, the letters restarting: b–c (leaves 395–396; no *a)* found), a–k (405–419), a–c
  (423–428). Glosses mostly (11:5 *idem mox Molochus adpellatur.* on *Melcomum*; 22:34 *in incertum.* on
  *simpliciter*); 4:13 *Gaulonim vocat Iosephus.*; 15:6 *f) H. Roboamum.* beside *L. Abiamum H.* (the KJV
  has Rehoboam).
- **Castellio's marks** in the text: *L. … H.* 1:8 (*et Cerethæi et Phelethæi*), 11:5 (*et Chamosum Moabitarum*),
  15:6 (*Abiamum*); *G. … H.* 2:12 (*natus annos duodecim*); *G. L. … H.* 2:28 (*Solomonem*), 18:22 (*lucanique vates
  quadringenti*).
- **Asterisks with no footnote**, taken out of the read lines and listed (5:9, many in chs. 6–7, 10:11, 15:13, 19:3,
  21:24, 22:30, in 1738's numbering): phase 2 checks them against Castellio's 1554 *IN LIBROS REGVM*.
- **Printing slips**, kept in the printed text: 3:1 *intera*; 6:8 *lanuas*; 6:27 *in templa*;
  11:38 *tib*; 17:1 *adparco*; 18:17 *est tune*; 20:14 *promitit*; 22:52 *Iou mque* (the *a* did not print; 1750
  *Iouamque*). 10:27 *auri* where the Hebrew has silver is in 1750 too: Castellio's text or an old error, for phase 2.

### 1 Kings in 1554 and 1573 (phase 2 notes search, 2026-11-22)

Read on the page images by two notes readers (`data/review/1kgs1-22-phase2/notes-1554-a.md`, `-b.md`; crops cached in
`sources/mdz-1554/`, git-ignored). 1554 = MDZ bsb10196330; 1573 = MDZ bsb10141277, here through its search API only.

- **1554's text** (*REGVM LIB. III.*): begins in the left column of canvas 186 (column 347, after 2 Sam 24); chapter 12
  half-way down the right column of canvas 195 (column 366); chapters 12–22 on canvases 195–204.
- **The annotations** *IN III. REGVM*, with no preface: canvas 827 (column 349) to canvas 833 (column 361), with the
  woodcuts and keys of the temple's furnishings (*COLVMNA*, *LACVS*, *VNA BASIS*, the laver); canvas 832's running head
  misprinted *IN LIB. IIII. REGVM*; *IN IIII. LIB. REGVM* begins on canvas 833, column 362. Fifteen on chapters 1–11,
  four on 12–22 (15:13, 19:3, 21:23, 22:30).
- **1738's asterisks mark them**: nineteen of nineteen footnote-less asterisks stand at an annotation's lemma (the one
  annotation without an asterisk opens the *BASIS DECLARATIO*, 7:27).
- **1738's 15 footnotes**: most are 1554's margins. 11:36 *posteritatem* is 1554's margin beside its text *lumen*
  (canvas 195, column 366), where 1738's text has *lucernam*; 15:4 *posteritatem* is 1554's text word (canvas 198,
  column 371), 1738's text *lucernam* with the old word kept as the footnote: a revision after 1554 (not found in 1573
  by the search). 15:10 *auia* is not in 1554 but is in 1573 (search); 15:6 *H. Roboamum* see below.
- **15:6 revised after 1554**: 1554 reads *inter Roboamum & Ieroboamum* with no marks or margin (canvas 198, column 371,
  read on the zoom); 1573 (search) and 1738 *inter L. Abiamum H.*, 1738 with the footnote *H. Roboamum*. By Castellio or
  not is unknown (1556 not checked).
- **Other changes after 1554** seen in passing: 2:12 *annos 12* → *annos duodecim*; 3:7 *necdum* (1554, canvas 188) →
  *nec tum* (1738 and 1750), perhaps a misdivision rather than a revision (1573 not found by the search).
- **10:27 *auri*** (gold, where the Hebrew has silver) is in 1554 (canvas 194, column 364), 1573 (canvas 238, search) and
  1738: Castellio's own reading; his 2 Chr 9:27 has *argenti* (1573, search).
- **Castellio's marks** at 1:8, 2:12, 2:28, 11:5 and 18:22 are in 1554's text; 15:6's is not (above). 1573 has 1:8's,
  2:28's and 18:22's (search).
- **His stated grounds at 22:30**: the annotation (canvas 833, column 361) defends *Achabi vestitum indueret* (from the
  Greek) against the Hebrew's "your robes": telling Jehoshaphat to wear his own clothes is pointless, he argues, and the
  charioteers' mistaking him for Ahab needs Ahab's.
- **Final audit, 2026-12-15** (`data/review/1kgs-audit.md`): 1738 prints *deſe-|ctis* at 7:9 (leaf 398, column 0, line
  39; the long ſ has no crossbar), read *defe-* in phase 1; corrected in the read lines and `text/orig/`
  (`1kgs-orig-fixes.md`). 1573's OCR (search) gives *defectis*; its page was not seen. At 7:38 1738 and 1573 (search) both
  print *singulæ singulis*: Castellio's own, kept.

### 2 Kings in 1554 and 1573 (phase 2 notes search, 2026-11-23)

Read on the page images by notes reader A for chapters 1–12 (`data/review/2kgs1-25-phase2/notes-1554-a.md`; crops cached
in `sources/mdz-1554/`, git-ignored); chapters 13–25 are reader B's. 1554 = MDZ bsb10196330; 1573 = MDZ bsb10141277,
through its search API only.

- **1554's text** (*REGVM LIB. IIII.*): begins on canvas 204, column 383, after 1 Kings 22:51–53 at the top of that
  column, with a pictorial initial; chapters 1–12 on canvases 204–212, chapter 12 beginning at the KJV's 11:21
  (*Agebat Ioas annum septimum*, canvas 211, column 398).
- **The annotations** *IN IIII. LIB. REGVM*, with no preface: five, all in the right column of canvas 833 (column 362),
  on 3:7, 4:37, 6:25, 6:33 and 20:13; *IN LIBROS PARALIPOMENON* follows in the same column. The four on chapters 1–12
  are on Hebrew idioms (3:7, 4:37, glossed with French: *Il alla mander*, *Elle se uint ietter à ses pedz*, as printed), dove's
  dung as food (6:25, after Josephus), and 6:33.
- **1738's asterisks mark them**: the four footnote-less asterisks of chapters 1–12 stand at the four lemmas.
- **6:33 *quem subsecutus rex* is an addition from Josephus**, by Castellio's own statement (*Hunc locum ex Iosepho
  compleui, additis his uerbis*); in 1554's text (canvas 208, column 391), 1573 (canvas 252, search) and 1738.
- **5:26 *G. L. ut emas H.*** is in 1554's text (canvas 207, column 389) and 1573 (canvas 252, search).
- **9:16 *decubabat*** is in 1554 (canvas 209, column 394) and 1573 (canvas 254, search): Castellio's word, not 1738's
  misprint.
- **Revised after 1554**: 8:16 *regnante in Iudæa Iosaphato* (1554, canvas 209, column 393) → *cum regnasset in Iudæa
  Iosaphatus* (1573, canvas 254, search; 1738). By Castellio or a later editor unknown (1556 not checked).
- **1738's footnotes in 1–12**: 2:12 *columen atque præsidium*, 3:14 *administro*, 9:11 *insanus* are 1554's margins
  (canvases 204, 205, 209); the two at 4:13 (*Elisæus eius linguæ ignarus …*, *nihil foris …*) are not in 1554, and the
  1573 OCR of canvas 250 shows fragments of them (unverified: no 1573 page image read).
- **3:27 *Hac tanta atrocitate permoti Israelitæ*** (the Hebrew's "great wrath upon Israel" read as Israel's own horror)
  is in 1554 (canvas 205, column 386) and 1573 (canvas 250, search).
- **The MDZ copy of 1554** has a manuscript gloss beside the 3:7 annotation (canvas 833), on 3:11 (*qui Eliæ manibus
  fundebat aquam, hoc est, qui minister fuit Eliæ*, as read): an owner's hand, not Castellio's.
- **Chapters 13–25** (reader B, `data/review/2kgs1-25-phase2/notes-1554-b.md`): 1554's text on canvases 212–220
  (columns 399–416), the book ending in column 416 with the catchword *Paralipo-*; its chapter breaks stand where
  1738's do (15:38, 20:21, 21:26, 22:20b, 24:20b). No *G.*/*L.*/*H.* marks in 13–25.
- **20:13**, the one annotation on 13–25 (*EX CAP. XX.*, canvas 833, column 362): *Quibus delectatus Ezechias.)*
  וישמע *malè legitur pro* וישמח, *ut historia & translatio uetus, & liber Paral. ostendit*: an emendation he states, with
  the Greek and the Vulgate (and the NRSVue and the BSB). The reading he names is Isa 39:2's (WLC); 2 Chr 32:31 has no
  such clause, so *Paral.* may be a slip for Isaiah (not settled). 1573 prints it in the book, *liber Paralipom.*
  (canvas 262, search). 1738's asterisk at 20:13 marks it: five asterisks, five annotations in 2 Kings.
- **1738's five footnotes in 13–25** (18:17, 19:3, 19:24, 19:25, 21:13) are all 1554's margins (canvases 215, 216,
  218); 1573's OCR shows two of them (19:25 canvas 262, 21:13 canvas 263, search).
- **Readings the same in 1554, 1573 and 1738**: 19:13 *rex urbis Sepharuaimi* (1554 canvas 216, column 408; 1573
  canvas 261), against 1750's *ciuitatis* (1573's parallel on canvas 503, presumably Isa 37:13, unverified, has
  *ciuitatis*); 24:15–16 *fabrisque & opificibus mille, omnibus denique* (1554 canvas 220, column 415; 1573 canvas
  265), against 1750's *fabris … omnibusque*; 20:12 *Berodacus Baladam, Baladanis filius* (1554 canvas 217, column
  410; 1573 canvas 262); 25:6, 25:20 *Reblatham* (1554 canvas 220; 1573 canvas 265) beside 23:33 *Reblam*; 25:23
  *Netophatita* (1554 canvas 220, column 416; 1573 canvas 266); 25:19 *Sophrem exercitus ducem*, the Hebrew's "scribe"
  taken as a name, as the Vulgate's *Sopher* (1554 canvas 220; 1573 canvas 265); 23:29 *aduersus Assyriæ regem*
  (1554 canvas 219, column 414).
- **Final audit, 2026-12-15** (`data/review/2kgs-audit.md`): 21:18 *Manassi vita defuncto* in 1738 (leaf 455, column 1,
  line 68) and 1573 (search: *Manaſsi vita defuncto, & in hortis domus suæ, id est hortis Ozæ sepulto*), against
  *Manasse* in the edition's other ablatives and 2 Chr 33:20; kept as Castellio's. 23:12 *earumque puluerem illinc
  proiectum cucurrit in torrentem Cedronem* in 1738 (leaf 457, column 1, line 55) and 1573 (search) alike; *cucurrit*
  cannot take the object, and *curauit* may have been meant, but no printing seen has it; kept. 1554 not searched.

### The books' titles, read on the page (2026-11-28, `data/review/orig-titles.md`)

- **1573, New Testament** (MDZ page images, canvases 749–937): *EVANGELIVM / AVTHORE MATTHÆO.* and so for all four;
  *ACTA APOSTOLORVM.*; *PAVLI EPISTOLA / AD ROMANOS.* (no *Apostoli*); *PAVLI APOSTOLI / EPISTOLA PRIMA AD / CORINTHIOS.*
  and the rest, the second of two *SECVNDA*; *EPISTOLA AD / HEBRÆOS.*; *IACOBI, PETRI, IOHAN., IVDÆ APOSTOLI / EPISTOLA …*;
  *APOCALYPSIS / IOHANNIS THEOLOGI, / HOC EST, PATEFACTIO.* Most are followed by an *Argumentum Athanasii* (Mark's and
  John's by Cosmas Indicopleustes, as printed there), each chapter by its summary.
- **1738, Genesis–Nehemiah** (leaves 61–539): *GENESIS., EXODVS., LEVITICVS., NVMERI., DEVTERONOMIVM., IOSVA., IVDICES.,
  RVTHA., REGVM LIBER I.–IIII., PARALIPOMENON, QVI HEBRAEIS ANNALES DICVNTVR, LIBER PRIMVS., PARALIPOMENON LIBER
  SECVNDVS., ESDRAE LIBER I.–II.* The longer title of 1 Chronicles is in 1554 (canvas 221) and 1573 (canvas 266) too
  (their OCR), so Castellio's.

### 1 Chronicles in 1554 (phase 2, 2026-11-25)

Seen on the MDZ page images (bsb10196330) by the 1554 locator; crops and pages in `sources/mdz-1554/`, findings with
their canvas and crop in `data/review/1chr1-29-phase2/notes-1554-locate.md`. The notes readers add 1573 and the
annotations' wording.

- **The text** (*PARALIPOMENON, qui Hebræis Annales dicuntur, Liber primus.*, with a pictorial initial) runs from
  canvas 221, column 417 (2 Kings ends on canvas 220, column 416, catchword *Paralipo-*) to canvas 239, column 449,
  where 2 Chronicles begins. **The scan doubles a leaf**: canvases 224 and 226 are the same opening (columns 423–424),
  with 421–422 on canvas 225, so after it the canvas numbers run two ahead of the column count.
- **The annotations**, headed *IN LIBROS PARALIPOMENON.*, run from canvas 833, column 362, into canvas 834, column 363,
  followed there by *IN II. PARALIPOMENON*. There are ten: 2:18, 2:24, 2:54, 3:5, 3:22, 4:21, 11:12, 24:6, 25:1 and
  26:21–22. 1738's asterisks with no footnote mark at least the six at 2:18, 3:5, 11:12, 24:6, 25:1 and 26:22. The
  other three asterisks have not yet been matched to the remaining four annotations.
- **1738's seven lettered footnotes are 1554's lettered margin notes**, so they are Castellio's: 15:21 *Hoc non
  intelligo.*, 20:6, 24:23 *hic ueterem uersionem secutus sum.*, 25:1, 25:3 *deest unus.*, 26:23 *imperfecta est
  oratio.*, 26:29 *profano.* 1554 has one more, at **22:9** (*à pace nomen habet*, on Solomon's name; canvas 235, column
  441), which 1738 does not print.
- **Readings 1738 keeps** (so they are Castellio's, not 1738's slips): 8:33 and 9:39 *Ner genuit Cim. Cis Saulum.*;
  9:43 *Mosa Banaam* (8:37 *Moza Banã*); 11:40 *Ira Iethræus, Vrias Hettæus*, with no *Gareb*; 18:4 *septem equitum*,
  with no *millia*. 18:8 has no *G. L. … H.* mark.
- **Chapters 1–5 read in 1554** by names reader N1 (canvases 221, 222, 225; `data/review/1chr1-29-phase2/names1.md`).
  1738 differs from 1554 at 1:9 *Sabahacham* (1554 *Sabathacham*, as Gen 10:7), 1:53 *Mapsar*, 4:2 *Iahadum* (1554
  *Lahadum*, the Hebrew לָהַד), 4:19 *Asthamoa*, 4:20 *Benzohetus* and 5:6 *Teglatphalnasare*: 1738's slips.
  Castellio's own (1554 the same): *Esron* (2:9; 1554 also at 4:1, where 1738 has *Hesron*), *Iercemias* 3:18,
  *Talmais* 3:2, *Maredus* 4:18, *Salcam* 5:11.
- **Chapters 6–12 read in 1554** by names reader N2 (canvases 224–230, zoomed crops; `data/review/1chr1-29-phase2/names2.md`
  lists every place). 1738's slips against 1554 include 6:21 *Ieahtrais* (1554 *Ieathrais*), 6:72 *Debratam* (*Dabratham*),
  6:73 *Aneman*, 6:79 *Mephaatam*, 7:35 *Iemnan*, 12:3 *Anathotenses*, 12:7 *Sabadias* (1554 *Zabadias*). Many other
  names were changed by 1738 toward the Hebrew (unverified who: Castellio's 1556 or a later editor), e.g. *Obadias* for
  1554's *Abadias*/*Abdias*, *Ahisahar* (*Abisahar*), *Gunis* (*Gonis*), *Ioannem* (*Iohannem*). Castellio's own (1554 the
  same): *Rahias* 6:51, *Ioramus*, *Toæ*, *Bethsames*, *Hilen*, *Cim*, *Banaam*, the heroes of ch. 11 as spelled there.
  One wording difference: 12:29 1738 *saulinæ domus*, 1554 *Saulini generis*.
- **Chapters 13–29 read in 1554** by names reader N3 (canvases 230–239; some on the page overview only;
  `data/review/1chr1-29-phase2/names3.md` § "1738 against 1554"). 1738's slips: 14:5, 14:7 *Eliphalethus* (1554
  *Eliphaletus*), 14:11 *Baalpharazimum* the second time (1554 *-s-* both), 24:15 *Happisefo* (1554 *Happiſeſo*), 18:8
  *Thebatha* (*Tebatha*). 1738 departs from 1554 toward the Hebrew or the usual form at 15:7 *Gersomiis* (*Gersonijs*),
  15:8, 15:11 *Semaia-* (*Semeia-*), 24:1–6 *Ithamarus* (*Ithamar*), 24:3, 24:6 *Achimelechus* (*Abimelechus*, as 1750),
  27:29 *Saphatus* (*Sophatus*), among others. 26:2 *Sabadias* is in 1554 too.
- **The annotations on chapters 1–12 read in full** by notes reader A (canvases 833–834, zooms `z833-1chr2.jpg`,
  `z834-1chr2-11.jpg`; `data/review/1chr1-29-phase2/notes-1554-a.md`): seven, at 2:18 (the Hebrew's *genuit* emended,
  *Accedit & Græca & uetus Latina translatio*), 2:24 (*Et hic eosdem secutus sum interpretes*), 2:54 (*nihil in eo
  intelligere*), 3:5 (*Bethsaba* for the Hebrew's *Bathsua*), 3:22 (*mutilus*: six said, five named), 4:21 (*ita
  deprauatus … ut neq; ex Græco, neq; ex Latino possit corrigi*) and 11:12 (*mutilatus*, against 2 Sam 23's Shammah).
  The 3:5 note is printed above the heading *EX CAP. III.* (a misplaced heading). **1738's unplaced asterisks are
  matched**: rows 150, 212, 271 of the read lines are 2:24, 2:54, 3:22 (reader 01's words). **4:21's annotation has no
  asterisk in 1738** (leaf 464, checked on the page image), so 1738 marks nine of the ten.
- **1554's text prints no mark at its annotations' lemmas** (2:18, 2:54, 3:5, 11:12 seen on canvases 221, 222, 229):
  the asterisks are a later printing's.
- **1573 prints the annotations beside the text**: its OCR (search API, no image read) has each of the seven above,
  numbered by its verse, on the canvases of the chapters' text (267: 2:18, 2:24, 2:54; 268: 3:5, 3:22; 269: 4:21; 274:
  11:12), the 4:21 one included. Where on the page (after each chapter or in the margin) is unverified.
- **Seen in 1554's text, as 1738** (so Castellio's): 1:17 (no "sons of Aram"), 2:24 (*Calebus cū Ephratha congressus
  est*, after the Greek and the Vulgate, by his annotation), 2:50 *Calebus Huris filius*, 6:28 *primus Vasnis & Abias*
  (1573 the same, canvas 270), 6:33 *Ioelis filius, Samuelis nepos*, 6:57 *oppida asyla Hebron, & Lebna*, 11:11–12,
  11:20 *alterorum trium præcipuus*. One spelling: 2:24 *Ephratha* in 1554's text (its annotation's lemma *Ephrata*),
  *Ephrata* in 1573 (canvas 267) and 1738.
- **The annotations on chapters 13–29 read in full** by notes reader B (canvas 834, column 363, zoom
  `z834-1chr24-26.jpg`; `data/review/1chr1-29-phase2/notes-1554-b.md`): three, at 24:6 (*Et hunc locum in Hebræo puto
  deprauatum*: since 24:4 gives Eleazar twice Ithamar's houses, he swaps the two names in the Hebrew and reads the
  doubled אחז as "two", an emendation he states), 25:1 (what *uaticinari* means, after Paul's προφητεύειν and Cicero's
  *mantes*) and 26:21 (a Hebrew plural for one man, as at 23:17). Two side-heads stand beside them in the annotations'
  margin (*Vaticinari.*, *Primus, sine secũdo.*). 1738's three asterisks in 13–29 (24:6, 25:1, 26:22) stand at their
  lemmas, so nine asterisks mark the book's ten annotations. 1573 prints all three on its text canvases (280, 281, 282;
  search API).
- **1738's seven lettered footnotes, read in 1554's margins by reader B** (canvases 231, 234, 236, 237; crops in
  `sources/mdz-1554/`): 15:21 *Hoc non intelligo.*, 20:6 *scilicet in singulis manibus & pedibus.*, 24:23 *hic ueterem
  uersionem secutus sum.*, 25:1 *uidelicet 288. ut postea dicitur.*, 25:3 *deest unus.*, 26:23 *imperfecta est
  oratio.*, 26:29 *profano.*; and 22:9 *à pace nomen habet*, which 1738 drops. 1573's OCR (search API) shows 15:21
  (canvas 276), 20:6's letter (278), 22:9 (279), 24:23 (280), 26:23's letter (281), 26:29 (282); so 22:9's gloss was
  still printed in 1573 and lost later. At 24:23 the letter stands before *cuius*: Castellio gives Jeriah and his
  brothers to Jahath after the Vulgate's *filiusque ejus*, though his 23:19 gives the same four to Hebron.
- **21:30 *eò in Dei conspectum*** in 1554 (canvas 234, column 440, zoom `z234-1chr21_30.jpg`) and 1573 (canvas 279,
  search API), as 1750; **1738 drops *Dei***, a printer's slip.
- **18:4** *& septem equitum , & uiginti peditum millia* in 1554 (comma; canvas 233, column 437); 1573 (canvas 277,
  search API) and 1738 have a colon after *equitum*. **25:3** *qui ᵇ sex patri suo* in 1554 (canvas 236, column 443):
  1738's comma after *qui* stands where 1554's footnote letter is.
- **Revised after 1554** (by Castellio or a later editor, unknown; 1556 not checked): 21:12–30 *genius* for the
  destroying angel throughout in 1554 (*genio*, *genium*, *Iouæ genius*, *genij Iouæ gladio*; canvas 234), *angelus*
  in 1573 (canvas 279, search API) and 1738 (21:18 *Iouæ nuncius* in both). Castellio's *Defensio* p. 12 says he
  restored *angelus* in the New Testament only, the Old being already printed (below, "Castellio's life, works and the reception of the Bible"), so the Old
  Testament's change came in a later printing. 17:27 *bene fortuna meam stirpem … te, Ioua, fortunante* (1554, canvas
  233, column 437) → *felicita … felicitante* (1573, canvas 277, search API; 1738).
- **Seen in 1554's text, as 1738** (so Castellio's): 19:6 *ex Syria Maacham* (canvas 233, column 438; 1573 canvas 278);
  20:3 *serris tribulisq; ferreis & securibus excruciauit* (canvas 234, column 439); 29:25 *quanta nullius ante eum
  fuerat regis* (canvas 239, column 449; 1750 *ante fuerat*); 24:22–23 *Solomothi Iahathus, cuius filij fuere Ierias
  primus*. 1554's chapter XIII begins at the KJV's 12:39 (canvas 230, column 432), as 1738's.
- Canvas 234's margins now read (side-heads, cross-references and 20:6's gloss only); canvases 232, 235 (beyond 22:9),
  237 (beyond 26:23–29) and 238 not read whole for margins.
- **Final audit, 2026-12-15** (`data/review/1chr-audit.md`): 1738 prints *Seliumum* at 2:40 (leaf 463, column 0, line
  12, read on the enlarged page) beside *Sellumus* in 2:41, a misprint kept in `text/orig/`; it prints *Semeis* at
  23:7, 23:9 and 23:10 (leaf 483, column 1, lines 73–78), *Iiseis* at 5:24 (leaf 466, column 0, line 16) and
  *Iaphlethum* at 7:32 beside *Iaphletus* at 7:33 (leaf 468, column 1, lines 101–103).

### 2 Chronicles in 1554 and 1573 (phase 2 notes search, 2026-11-26)

Read on the page images by notes reader A for chapters 1–18 (`data/review/2chr1-36-phase2/notes-1554-a.md`; crops cached
in `sources/mdz-1554/`, git-ignored); chapters 19–36 are reader B's. 1554 = MDZ bsb10196330; 1573 = MDZ bsb10141277,
through its search API and hOCR only (no 1573 page image read).

- **1554's text** (*PARALIPOMENON Liber secundus*): begins in the left column of canvas 239 (column 449), after the end
  of 1 Chronicles in the same column; chapters 1–18 on canvases 239–248 (canvas *n* = columns 2*n*−29 and 2*n*−28
  here). Ezra (*ESDRAE LIB. I*) begins on canvas 259 (search API), so the book runs to canvas 258. Its chapter breaks
  stand where 1738's do at 10:1 (*Defuncto uita Solomoni*, KJV 9:31), 13:1 (*Postquam Roboamus ad manes*, KJV 12:16)
  and 18/19 (KJV 19:1 ends 1554's chapter 18).
- **The Prayer of Manasses** is printed inside chapter 33 in 1554, on canvas 257 (left column), ending *… gloria
  præditum sempiterna. Amen. H. Itaque pacatus est ei Ioua* (search API: the *H.* closing Castellio's mark, as in
  1738). Whether its opening *L.* is there, and 1573, not checked (reader B's chapter).
- **The annotations** on Chronicles follow 2 Kings': *IN LIBROS PARALIPOMENON* (on 1 Chronicles) from two-thirds down
  canvas 833, column 362, into canvas 834, column 363; then ***IN II. PARALIPOMENON***, with no preface, at the foot of
  column 363 and through column 364: ten annotations, on 4:10, 9:15, 9:18, 13:3 (reader A's) and 20:1, 21:2, 22:6,
  28:16, 29:19, 36:8 (headings and lemmas located from the hOCR; reader B's to read); *IN ESDRAM* follows in column 364.
  1573 prints them inside the book after each chapter (*ANNOTATIO*: canvas 289 for 9:15, 291 for 13:3, hOCR).
- **1738's asterisks mark them**: the four footnote-less asterisks of chapters 1–18 stand at the four lemmas (4:10,
  where phase 1 placed it at 4:11; 9:15; 9:18; 13:3); the transcription's six in 19–36 match the six other annotations'
  chapters (reader B to confirm).
- **13:3 and 13:17 reduced to a tenth, by Castellio's own statement**: 40,000 against 80,000 and 50,000 slain, where the
  Hebrew has 400,000, 800,000 and 500,000; the annotation: *Sed cum sit hic numerus incredibilis, sequi malui Græcum &
  Latinum interpretem, & Iosephum, qui omnes in hoc conueniunt* (canvas 834, column 364). In 1554's text (canvas 245,
  column 462), 1573 (canvases 290–291, hOCR) and 1738. The Clementine Vulgate and Brenton's LXX have the Hebrew's
  numbers; which Greek, Latin and Josephus printings he read are not found (unverified).
- **9:12 and 9:18 corrected from 1 Kings 10**, by his own notes: 9:12's margin in 1554 (canvas 243, column 458) *quædam
  postulanti dedit, quædam ultro. Correxi autem hunc locum ex 3.Reg.10.* (1573 has it, canvas 289, hOCR; 1738 prints
  it as a footnote with *ex 3. Reg. 10, 19*, the *19* not in 1554); 9:18's annotation reads Kings' מאחריו for
  Chronicles' מאחזים, so a rounded back for the Hebrew's golden footstool (*aureaque solii fornix a tergo*).
- **18:29 *ipsius regis Achabi vestitum indueret*** (Jehoshaphat to wear Ahab's clothes, the Greek's reading, as 1 Kgs
  22:30) is in 1554 (canvas 248, column 467) and 1573 (canvas 293, search); no annotation in Chronicles (the one on
  1 Kgs 22:30 defends it).
- **Castellio's own, not 1738's**: 15:11 *boues sexcentos* (600 for the Hebrew's 700; 1554 canvas 246, column 464; 1573
  canvas 292); 17:1 *qui uictis à se Israelitis* (the Hebrew "strengthened himself against Israel"; 1554 canvas 247,
  column 465; 1573 canvas 292); 16:10 *nonnullos de populo trucidauit*; 9:21 *in Ciliciam*.
- **1738's footnotes in 1–18**: 9:12, 9:18 (*ea pars, quæ a tergo est, & fornicatur*), 13:5 (*inuiolabili*) and 15:8
  (*nefarios deos*) are 1554's margins (canvases 243, 245, 246); 6:13's (*fecerat enim suggestum instar lauacri
  æneum*) is not in 1554 (canvas 241: the margin empty), and 1573's OCR shows fragments of it beside 6:13 (canvas 287;
  unverified).
- **Revised after 1573**: 3:8 1554 and 1573 *Faciebat item ædis sanctius sanctuarium … quod* (1554 canvas 240, column
  451; 1573 canvas 285, search; 1750 the same), 1738 *ædem sanctioris sanctuarii … quam* (as 3:10, 4:22): a later
  editor's smoothing, by 1726 or 1738 (not checked). 6:13 1554 and 1573 *flexis genibus* (1554 canvas 241, column 454;
  1573 canvas 287, search), 1738 *genubus*.
- **Readings the same in 1554 and 1738**: 4:4 *posterioribus omnium partibus* (1750 *omnibus*), 18:33 *Sed simpliciter
  iaculatus quidam*; and the draft's corrections of 1738's slips at 2:7 *elaborandi*, 6:23 *suis*, 7:20 *eis*, 13:7
  *iuuenis* are 1554's words (hOCR).

Chapters 19–36, read by notes reader B (`data/review/2chr1-36-phase2/notes-1554-b.md`; crops in `sources/mdz-1554/`):

- **1554's text of 19–36** is on canvases 248–259 (columns 467–489, the printed column numbers confirming reader A's
  formula); the book ends in the left column of canvas 259 and *ESDRAE LIB. I* begins in its right column (column 490).
  1554's chapter breaks stand where 1738's do at 23 (KJV 22:12), 25 (KJV 24:27b), 27 (KJV 26:23), 28 (KJV 27:9) and 29
  (KJV 28:27) (hOCR).
- **The Prayer of Manasses, read on the page**: 1554 prints it inside chapter 33, run into the paragraph after *eum
  supplicauit in hunc modum:*, opened by a small-capital *L.* (*L. Domine omnipotes Deus maiorum nostrorum*, canvas 256,
  column 484) and closed by *H.* (*… sempiterna. Amen. H. Ita'que pacatus est ei Ioua*, canvas 257, column 485), with
  the side-head *Manaßis precatio.* 1573 prints it in the same place, numbered 13–25 inside the chapter, with the same
  side-head and the closing *H.*, and *26* at *Itaque pacatus* (canvas 303, search API; its opening *L.* not found by
  the OCR, unverified); its chapter summary lists *Manaßis ad Iouam precatio* (canvas 302). So the prayer's place and
  marks are Castellio's own from 1554, and 1738's verse numbers for it are 1573's. The prayer's doubled phrase *meis tot
  peccatis & uitijs, Domine, meis tot peccatis & uitijs superaui* is 1554's (canvas 257).
- **The annotations on 19–36**: six, in column 364 of canvas 834 (20:1, 21:2, 22:6, 28:16, 29:19, 36:8), read on two
  crops. Four argue for the versions' reading against the Hebrew with the modern Bibles (20:1, the Edomites of Seir for
  the Hebrew's second "Ammonites"; 21:2 and 28:19 Judah for "Israel"; 22:6 Ahaziah for Azariah; 28:16 the one king of
  Assyria); 29:19 emends הזניח, "cast away", to הזניה, "defiled", with the Greek and the Vulgate; 36:8 explains an
  idiom. 1573 prints them after their chapters (20:1 on canvas 295, 29:19 on canvas 300, search API). **1738's six
  footnote-less asterisks in 19–36 stand at their lemmas** (20:1; 21:2, which phase 1 listed as 21:3; 22:6; 28:16;
  29:19; 36:8): ten of ten in the book, as reader A expected. 1554 prints no asterisks there.
- **1738's five footnotes in 19–36 are all 1554's margins** (19:11, 25:28 *Heb. Iudææ*, 31:10, 32:31, 36:9). 36:9's,
  *octauum decimum*, is Castellio's own note of Kings' number beside his *octauum* (the Hebrew of Chronicles), with
  *4.Reg.24. & 3.Esd.1.* (canvas 259, column 489); 1573 has it (canvas 305, search API). 32:31's *cum* is 1738's *quum*.
  19:11, 31:10 and 32:31 were read in the hOCR only.
- **Castellio's own, in 1554 and 1573 as in 1738**: 25:28 *in urbe L. G. Dauidis. H.* with the margin *Heb. Iudææ*
  (canvas 252, column 475); 27:8 *decimoquinto* where 27:1 has *uigesimoquinto* and the Hebrew 25 both times (canvas
  252, column 476; 1573 canvas 298); 36:11 *undecimo* for the Hebrew's 21 and his own 2 Kgs 24:18 *vicesimo primo*
  (canvas 259; 1573 canvas 305); 30:24 *primarij totidem* (the Hebrew's princes give 10,000 sheep; canvas 255; 1573 canvas
  301); 29:22 without the lambs (canvas 254; 1573 canvas 300); 32:26 *subactus est … quanquam* (canvas 256; 1573 canvas
  302); 35:22 *dimicandi auidus* (canvas 258; 1573 canvas 305); 28:19 *Iudææ regem* (canvas 253; 1573 canvas 299); 20:2
  *Syrorum copias* (canvas 248).
- **Changed after 1554**: 32:26 1554 *ob eam animi sui superbiam*, 1573 (canvas 302, search API) and 1738 *animi
  superbiam*; the sense the same. 20:2 1554 *Hasasonthamar* (hOCR), 1738 *Hasassonthamar*.
- **Final audit, 2026-12-15** (`data/review/2chr-audit.md`): 1738 prints *ossa sacrificiorum* at 34:5 (leaf 524,
  column 1, line 101), where the Hebrew has the priests' bones; 1573's search found neither *sacrificiorum* nor
  *sacrificorum* beside *ossa*, so its reading there is unverified. 29:22 lacks the Hebrew's lambs clause in 1738 as in
  the edited text.

### Ezra in 1554 and 1573 (phase 2 notes search, 2026-11-27)

Read on the page images by the notes reader (`data/review/ezra1-10-phase2/notes-1554.md`; crops cached in
`sources/mdz-1554/`, git-ignored). 1554 = MDZ bsb10196330; 1573 = MDZ bsb10141277, through its search API and the hOCR
of canvas 311 only (no 1573 page image read).

- **1554's text** (*ESDRAE LIB. I*): begins in the right column of canvas 259 (column 490), straight after 2 Chronicles;
  chapters 1–10 on canvases 259–265 (hOCR); the book ends in the left column of canvas 265, where *ESDRAE LIBER II*
  (Nehemiah) begins. Its chapter 8 begins at KJV 7:27 (*Gratias ago Iouæ Deo nostro patrio*, canvas 263), as 1738's.
  1573: *ESDRAE LIB. I.* on canvas 306, *LIB. II.* on 312 (search API).
- **The annotations *IN ESDRAM***: two, from two-thirds down canvas 834, column 364 (with a woodcut initial), into the
  top of canvas 835's left column, before *IN NEHEMIAM*: on 6:2 (*Inuentusque est Ecbatanis.) In Chaldæo est, Amathæ.
  sed & uetus & Iosephus uerterunt Ecbatana*) and 7:6 (*Acutè eruditus.) In Hebræo est, Literatus celer*: *celeritas*
  for *acumen*; ספר as *doctus*, *legisperitus*, *professor*, *scriba*). Both commentary. 1573 prints both after their
  chapters (canvas 309, search API). **1738's two footnote-less asterisks (6:2, 7:6) stand at their lemmas**, as in
  Ruth through 2 Chronicles.
- **1738's two footnotes are 1554's margins**: 2:63 (*a qui ex dei oraculo (adhibito Aharonis monili, in quo CLARITAS
  ET INTEGRITAS scriptum erat) …*, canvas 260) and 9:8 (*a firmitatem & mansionem.*, canvas 264); 1573 has both
  (canvas 307, the gloss letter; canvas 311, hOCR).
- **Castellio's *G. … H.* marks** at 8:5 (*Ex G. Zathoe H.*) and 8:10 (*Ex G. Baani H.*), the Greek's family names, are
  in 1554 (canvas 263, read on a crop) and 1573 (canvas 310, search API); no other mark in 1554's hOCR of Ezra.
- **Castellio's own, in 1554 and 1573 as in 1738**: 9:9 *cumque in seruitute Deum nostrum non reliquerimus* (the
  Hebrew: God has not forsaken us; he read עזבנו as "we forsook"; 1554 canvas 264, 1573 canvas 311); 10:15 *Igitur
  præfectis huic negocio Ionathane … adiutorib.* (the Hebrew: they opposed it; 1554 canvas 264, 1573 canvas 311); 4:10–11
  *in Syria & Chananæa* and 7:12 *professori eximio Chananæo* (the Aramaic וּכְעֶנֶת, "and now", read as Canaan; 1554
  canvases 261–262, 1573 canvases 308–309); 6:3 without "let its foundations be laid" (1554 canvas 262); 10:28 *A Benai*
  for Bebai (1554 canvas 265, hOCR; 1573 canvas 311).
- **Changed after 1573**: 5:3 1554 *Eo tempore uenerunt ad eos Thathanais … qui ex eis quæsiuerunt* (canvas 261, read
  on a crop) and 1573 *ad eos* (canvas 308, search API), as 1750 and the Aramaic; 1738 *venerunt ad nos*, its
  *qui ex eis quæsiuerunt* unchanged: a later editor's change toward 5:4's "we", by 1726 or 1738 (1726 not checked).
- 7:13 *sacerdotum Leuitarum* with no *&* between them looks to be 1554's too (hOCR only, garbled; unverified).
- **Final audit (2026-12-15)**: 10:22 *Elionais* and 10:36 *Meremotus*, against *Elioenais* and *Meremothus* elsewhere,
  are 1573's too (canvas 311, search API), as 1738 prints them (538/1/102, 539/1/30): Castellio's forms, kept.

### Nehemiah in 1554 and 1573 (phase 2 notes search, 2026-11-27)

Read on the page images by the notes reader (`data/review/neh1-13-phase2/notes-1554.md`; crops cached in
`sources/mdz-1554/`, git-ignored). 1554 = MDZ bsb10196330, its hOCR of canvases 265–273 and 835 and crops where named;
1573 = MDZ bsb10141277, through its search API and the hOCR of canvas 745 only (no 1573 page image read).

- **1554's text** (*ESDRAE LIBER II.*): begins in the left column of canvas 265, below the end of Ezra, with *CAPVT I.*
  and the heading ***Nehemiæ Hachaliæ filij historia.*** (hOCR), 1554's place for the Hebrew's superscription "The words
  of Nehemiah son of Hacaliah"; 1738 keeps the words in its chapter summary instead (*Nehemiæ Hachaliæ filii historia,
  luctus, precatioque ad Iouam*, 1738 OCR) under the title *ESDRAE LIBER II.* Chapters 1–13 on canvases 265–273 (hOCR);
  1554's chapters 2 and 8 begin at the KJV's 1:11b (*Eram autem regis prægustator*) and 7:73b, as 1738's. The book ends
  in the left column of canvas 273, and ***ESDRAE LIBER III.*** (1 Esdras) begins below it in the same column (hOCR).
  1573: *ESDRAE LIB. II.* from canvas 312 to about 320 (search API).
- **The annotations *IN NEHEMIAM***: two, both *EX CAP. IIII.*, in canvas 835's left column after *IN ESDRAM* and before
  *IN ESDRAE LIB. III.* (read on crops `z835-neh-4_12.jpg`, `z835-neh-4_12b.jpg`): on 4:12 (*In quibus nobis
  accolebant.) In Hebræo secunda persona est: sed & sententia & uetus translatio cogit fateri, tertiam personam esse
  debere*; then the book is *multis in locis deprauatus*, and Nehemiah 7 and Ezra 2 often disagree in numbers and names,
  which he saw and chose not to list) and on 4:23 (*Suum quisq; telum dextra tenentes.) … ubi in Hebræo legitur* מים,
  *legendum uidetur* ימין). **Both are corrections of the Hebrew that the NRSVue makes today by conjecture** ("Cn: Heb *you
  return*"; "Cn: Heb *each his weapon the water*", "in his right hand"; Bible Gateway, read 2026-11-27). **1738's one
  footnote-less asterisk (4:12) stands at the first lemma; the second (4:23) has none** (whether every earlier book's
  annotations all had one is not checked here). **1573 prints the two at the back of the Old Testament** (canvas 745, after the end of the
  history continued from Josephus, under *IN II. LIB. ESDRE, EX CAP. IIII.*, the first lemma numbered *12*: hOCR), not
  after their chapters as it does Ezra's.
- **1738's nine footnotes are all 1554's margins** (1:1, 3:7, 4:12, 5:14, 7:63, 7:65, 8:15, 10:31, 10:38; canvases
  265–271, hOCR, with crops for 3:7, 7:63, 7:65, 8:15), at the same words; 1738 re-letters them through the book and gives
  the cross-references at 10:31 and 10:38 their verses (*Deuteron, 15, 1*; *Numer. 18, 8. et infra*), where 1554's
  hOCR shows only *Deut. 15* and *Num. 18* (not read on a crop: unverified).
- **Castellio's *L. … H.* mark at 9:7** (*Tu Ioua Deus es, L. inquit Esdras, H. qui Abramũ elegisti*) is in 1554 (canvas
  269, read on a crop: *L.* and *H.* in small capitals) and 1573 (canvas 316, search API, numbered 8). The words are the
  Greek's (Brenton's 2 Esdras 19:6 Καὶ εἶπεν Ἔσδρας, a verse earlier) and the NRSVue's ("And Ezra said", 9:6), but the mark
  is *L.*; the Clementine Vulgate lacks them, and which Latin text he followed was not found. No other mark in 1554's
  hOCR of Nehemiah.
- **Castellio's own, in 1554 and 1573 as in 1738**: 7:19 *A Beguai duo millia sexcenti septem* (2,607; the Hebrew
  2,067; 1554 canvas 268, read on a crop; 1573 canvas 315), which his 4:12 annotation covers; 10:32 *singuli sicli
  quadrantes* (a quarter-shekel for the Hebrew's third; 1554 canvas 271, hOCR; 1573 canvas 317); 9:17 *ducem sibi ad suum
  repetendum cultum contumaciter* (1554 canvas 270, hOCR; 1573 canvas 316); 6:9 *confirmaui ipse me* (the Hebrew's prayer
  as narrative, with the Greek and the Vulgate; 1554 canvas 268, hOCR; 1573 not found by the search API); 13:24
  *semiazotice* (1554 canvas 273, hOCR; 1573 canvas 320); 10:26 *Achias, Anan* without Hanan, 12:36 without Gilalai,
  13:28 without "the Horonite" (1554 canvases 270, 272, 273, hOCR).
- **Changed after 1573**: 7:43 1554 *Leuitæ Iesua & Cadmiele prognati* (canvas 268, read on a crop) and 1573 the same
  (canvas 315, search API), as 1750 *et*; **1738 *Iesua ex Cadmiele***, presumably a misreading of *&* (1726 not
  checked, so 1726's or 1738's). 4:23 1554 and 1573 *dextera*, 1738 *dextra* (the annotation's lemma *dextra* in both):
  spelling.

### Job in 1738, 1554 and 1573 (phases 1–2, 2026-11-29/30)

From Job's two notes readers (`data/review/job1-42-phase2/notes-a.md`, `notes-b.md`, §H), the verse readers, the draft
fixes (`data/review/job1-42-draft-fixes.md`) and Claude's checks; 1573 from its hOCR (canvases 355–374, cached in
`sources/mdz-1573/`) and page images where said, 1554 from its hOCR and the MDZ search API. Unverified on the page
unless said.

- **Castellio's preface**: 1554 (Basel, Oporinus) prints *IN IOBVM* (beginning *Qui hanc Iobi narrationem et
  disputationem fictam esse putant, id mihi nulla ratione facere uidentur*) at the end of the volume, at the head of
  Job's annotations (canvas 835); 1573 (Basel, Perna) prints it as *IN IOBVM PRAEFATIO* at the head of the book (canvas
  355; not compared word for word). Its argument: Job is true history, not fiction (Ezekiel and James name Job); he
  lived after Moses (ch. 15 seems to recall the conquest, 12:21 is Ps 107 almost word for word, *qua de re ego nolo
  contendere*); the friends hold that only the wicked suffer, Job that the good suffer too; God rebukes Job's error of
  ignorance and the friends more severely; Job saw that God's justice is judged from the life to come (ch. 19, the
  resurrection). 1573 adds an *ARGVMENTVM IN TOTVM IOBVM* (whether 1554 has it was not checked).
- **Annotations**: 23 in Job (8 in 1–21, 15 in 22–42), after the chapters in 1573, at the end of the volume in 1554
  (canvases 835–838): so 1573's placement is the posthumous edition's layout. The one on 42:13 ends *Hanc rem me docuit
  Italus quidam* (an Italian taught him that Job's children were not doubled because the first ten still lived). The
  22:20 margin (*Per tertiam personam transtuli, … quum tamen in Hebræo sit prima*) and the 41:9 annotation say where
  he left the Hebrew's person for the sense.
- **Margins**: lettered glosses on each page, a few cross-references, and in God's speeches (38–41) topic heads naming
  each creature (*Leæna*, *Corui*, …, *Elephas*), in 1554 and 1573 alike.
- **1738 (Leipzig)** prints the chapter summaries and 1573's glosses as footnotes (231 in Job, all 1573's margins where
  compared), but not the preface, the *Argumentum*, the cross-references, the topic heads or the annotations, whose
  places it keeps with bare asterisks (21 of the 23 seen; two lines in the gutter). Job runs from leaf 618 (below the
  end of Esther, under *IOBVS.*) to leaf 646, ending with 42:17 and the catchword *PSAL.*, no *FINIS*.
- **Readings 1738 alone prints** (1554 or 1573 and 1750 otherwise; the draft fixes §5, for Nathan): 6:20 *venirent*
  (1573 *venerint*), 8:2 *vehementis* (*vehementius*), 20:10 without *suas*, 21:14 *vobis* (1554, 1573 *nobis*), 26:11
  *labefiant* (*labefiunt*), 27:16 *Si tantum argenti* (*Si argenti*), 36:12 *annis* (1554, 1573 *armis*), 36:17 *Sed
  si* (*Si*), 42:14 *Iemiam* (*Ieminam*), 25:1 *Suitha* (elsewhere and 1573 *Suhita*). And 1738's misprints (*quanstum*,
  *ilios*, *corum … cis*, *intelligaet*, *tecnm*, *infectamini*: 1573's page *inſectamini*, seen by a verse reader).
- **Changed after Castellio's death**: 15:23 1554 *scit ſibi ad manum*, 1573 and 1738 *tibi* (§5.10).
- **Kept by all**: 6:10 *Augusti* for God, 7:20 *mihi sim oneri*, 33:14 *iterare nescit*, 34:9 *cursu contendat*, 40:15
  *elephas* and 41:1 *balænam* for Behemoth and Leviathan, 42:11 *quessitas*, 28:18 *Ramot et gabis*, 3:3 *dies* (1750
  lacks it), 29:8 *abdebant*, 39:12 *ſata* (1554, 1573 and 1738: misread *fata* in phase 1 and by Wikisource, as 39:6
  *ſalſas*, 39:10 *ſulcis* and 10:7 *ſontem*, all seen on 1738's pages by Claude). 42:3 1573 *Qui* with a note call
  (page image; the hOCR's *Quia* is wrong).
- **Final audit (2026-12-16)**: 1738's page images read by Claude (archive.org): leaf 622 col 0 line 13 prints *deſerunt*
  (6:14, long ſ; phase 1 had read *deferunt*; `text/orig/` corrected, `data/review/job-orig-fixes.md`), and leaf 625 col 0
  line 38 prints *Tunc* (11:7), a misprint for Wikisource's *Tune*, kept in `text/orig/`, *Tūne* in the edited text.

### Exodus: readings in every printing from 1551 (notes search, 2026-11-18)

Five places where Castellio's text departs from the Hebrew stand in 1551 (Google Books BrlIAAAAcAAJ, read by Nathan),
1573 (MDZ OCR, for three of them), 1738 and 1750, so they are his own and not a later printer's (`data/review/exod-notes.md`):
23:6 *Inimici tui ius* (Hebrew "your poor"); 28:24 *argenteas catenulas* (gold; his own 28:14, 28:22 gold); 34:26
*Haedum in sanguine matris suae* (milk; his own 23:19 *in lacte*); 36:18 *vncos aureos* (bronze; his own 26:11 *ex
aere*); 40:3 the ark covered with the mercy seat instead of screened by the veil. At 40:3 1551 reads *Ibi arcam
oraculi propitiatorio tectam collocato*, revised by 1573 to *Ibi arcam oraculi collocato, et propitiatorio tegito*
(the same sense). Castellio's *G.* … *H.* marks in Exodus, in 1738 and 1750: 2:22 (Eliezer), 6:20 (Miriam), 28:33–34
(*et bysso bilice*).

### Deuteronomy 2:7 revised after 1554 (notes search, 2026-11-18)

1554 prints *qui uobis iter tutum præbuisset in uasta illa solitudine* (MDZ bsb10196330, canvas 104), and its
annotation defends the free rendering of יָדַע לֶכְתְּךָ (*In Hebræo est, Qui uestrum iter nouisset. Sed ego sensum, non
uerba reddidi*; canvas 822, column 339). 1573 has the text revised nearer the Hebrew, *Qui vestrum iter curauisset*,
and the annotation's lemma revised with it (MDZ bsb10141277, canvas 135, OCR via the search API; the rest of the
annotation as in 1554); 1738 follows (*quī vestrum iter cūrāvisset*). Revised in 1556 (Castellio's own) or for 1573:
not checked (`data/review/deut-notes-1554.md`). Castellio's 1554 annotations on Deuteronomy run from canvas 821, column
338, to canvas 824, column 343; two chapter heads there are wrong (the 7:10 note under *CAP. VIII.*, 21:19 under *CAP.
XX.*).

### The Psalms in 1573 and 1738 (phase 2, 2026-12-02/03)

From the two notes readers (`data/review/ps1-151-phase2/notes-a.md`, `notes-b.md` §I), the verse readers and the ſ/f
sweeps (`fsweep-*.md`). 1573 from its hOCR (canvases 374–425), not page images, unless said; 1738 from the leaves
named (647–717).

- **1573 (Basel, Perna)** opens the Psalms (canvas 375, after Job's last *Annotatio*) with *PSALMORVM LIBER I.* and
  ***PRÆFATIO IN PSALMOS***, Castellio's preface. In it: the Hebrew calls the book the *Liber laudationum*, and it could
  be called the *Hymnorum liber*, but since the songs are sung to strings and most are headed *Mizmor*, ψαλμός, he keeps
  *Psalmi* or *Psalterium*. Psalms without titles he takes for David's; of the titled, some have the title in the Greek
  only, some in the Hebrew too, and the Greek has sometimes the whole title, sometimes a part (it can say ἀνεπίγραφος
  παρ' Ἑβραίοις). What he says of the Greek holds for the Latin, since in his judgment the common Latin Psalter was made
  from the Greek, not the Hebrew. The titles give the occasion, author, argument, kind of song, instrument or singer.
  The psalms "of the sons of Korah" he takes for David's, written for the *Coranidæ* (his patronymic) to sing; whether
  Asaph, Heman and Jeduthun wrote theirs he does not know. The kinds of song and instruments are so unknown that he
  translated what he could and left the rest in Hebrew (*Gitthith*, *Almuth Labben*, *Sela*, which seems a musical term),
  comparing French verse forms whose names cannot be explained (*Balade*).
- **Castellio's *G. … H.* marks**: 39 in the book, all in titles but the half verse 37:28 (1573's *Annotatio* there:
  wanting in the Hebrew *sed est addendus*, for the acrostic). 1–75: 1:0, 27:0, 29:0, 31:0, 33:0, 38:0, 48:0, 67:0,
  70:0, 71:0, 72:0. 76–151: 76:0, 80:0, 91:0, 93:0–100:0, 103:0, 104:0, 107:0, 114:0, 116:0–119:0, 136:0–139:0, 143:0,
  146:0–148:0. 1573 and 1738 print every one. Eight are *G. Haleluia. H.*, where the Greek opens the psalm with
  Ἀλληλούϊα and the Hebrew does not; at 146 and 148 the Hebrew's own *Halleluia* stands outside the marks and only the
  Greek's *Aggæi et Zachariæ* inside, so he marked word by word what the Hebrew lacks. Some are in neither Brenton's
  Greek nor the Clementine Vulgate (1:0 *Dauidis vatis et regis carmen*, 100:0 *Dauidis*, 103:0 *cantio*, 104:0 *super
  mundi statu*, 139:0 *Zachariæ, quum essent dispersi*): his Greek Psalter, not identified, had more than Brenton's text.
  67:0's Jeremiah and Ezekiel title stands at Psalm 67 in both, where the Clementine Vulgate has it at its 64 (our 65);
  94:0 *ad trinam sabbati* where the Greek has the fourth day, in both.
- **1573's margins**: lettered glosses, cross-references to the New Testament and the histories (*Hebr.1.5* at 2:7,
  *Rom.10.18* at 19:4, *Luc.23.46* at 31:5, *Rom.4.7* at 32:1, *Epheſ 4.8* at 68:18, *2.Reg.8* and *1.Par.18* at 60:0,
  among others) and to other psalms. **Annotationes** follow the psalm they comment: some twenty in 1–75 (the longest
  on Psalm 68, read of Christ throughout) and eleven in 76–151 (78:25, 81:6, 84:6, 87:4, 90:11–17, 107:23, 110:3,
  111:10, 113:5–6, 137:5, 138:2). Each psalm has its italic summary.
- **1738 (Leipzig)** prints the summaries, the titles with the marks (italic, leaf 679 seen), and 1573's margin glosses
  as lettered footnotes, keeping the references to other psalms among them (unlike Job). It drops the *Præfatio in
  Psalmos* (leaf 647 goes from *PSALMORVM LIBER I.* straight to *PSALMVS I.*, seen), the New Testament cross-references
  (none among 1–75's footnotes; two survive inside glosses, 110:4 *vide Hebr. 5,6. et 6,20.*, 126:5 *vide 1 Cor. 15,
  43.*) and the annotations, whose places it marks with asterisks (60:4, 64:4, 84:6, 87:4, 107:23, 113:5, 137:5, 138:2
  seen by the readers). One cross-reference stands in a title: 63:0 *1 Reg. 23, 14.* (1573's margin *1.Reg.22*). 102:1's
  reference is *Psal. 86* in 1738 against 1573's *85*: corrected. 132:6's gloss *huius loci sntentiam non intelligo* is
  1573's margin too (1738's *sntentiam* a misprint). 119:83's footnote prints *arco et conta-/tabesco* (leaf 705, seen),
  misprints of 1573's *areo … contabesco*.
- **Psalm 151**: 1573 (canvas 425, the foot of *LIBER V.*) prints after 150:6 *Haleluia.* the notice *Hactenus ex
  Hebræo. Quod sequitur carmen, apud Græcos extat, extra centum quinquaginta carminum numerum, Dauidi ascribitur, cum
  singulari certamine cum Golia pugnasset.*, then the psalm with a drop capital and numbered verses, no *PSAL.* heading,
  the margin note *a scilicet Samuele*; then *SOLOMONIS PROVERBIA*. 1738 (leaf 717) prints the notice in italic with *et
  Dauidi* (1573's hOCR has no *et*: not checked on 1573's page) and the psalm unnumbered, the note as m). Neither marks
  the psalm *G. … H.*: the notice does it.
- **1738's own readings against 1573** found in phase 2 (`data/review/ps1-151-draft-fixes.md` §1 and §5; 1750 agrees
  with 1573 unless said): slips such as 41:1 *liberauit* (1573 *liberabit*), 52:9 *in tua … nomine*, 80:7 *saluti*,
  92:4 *manum*, 94:3 *quosque*, 60:7 *Gaaladus*, 108:7 *Sochota*, *Iacobæi* three times; and words that read but differ:
  30:7 *tuo* (*tuto*), 59:5 *vindicantes* (*vindicandas*), 65:3 *Me* (*Nos*), 83:16 *et* (*ut*), 96:12 *tuum* (*tum*;
  1 Chr 16:33 settled *tum*), 119:77 *tua* added, 8:2 *est* (*et*), 89:18 *Ioua* (*Iouæ*; 1750 with 1738). 1738 prints
  two stress accents (24:7 *Attóllite*, 55:22 *labéfactari*). Long ſ that phase 1 read as f: 22:21, 26:11 *adſere*, 34:22
  *Adſeret*, 78:45 *inſecta*, 119:88 *conſerua*, 142:5 *ſortem*, 144:10 *adſeras* (every *f*-word checked against
  1573; `data/review/ps-orig-fixes.md`).
- **Final audit (2026-12-16)**: 1738 leaf 650 col 0 line 13 read by Claude (archive.org): *Et ibi Ioua confident* plainly, as 1573 *Etibi* (MDZ OCR); 1750 and Wikisource *tibi*; kept. 1573 (MDZ search, not the image) prints 44:3 *neque suí eis lacerti* (canvas 388), so 1738's *suis eis* is a misprint (edited text *suī*; 1750 *sui*); 57:3 *qui vtetur de cælo … vtetur Deus* and 60:8, 108:9 *ad Idumum* as 1738; and its *Annotatio* on 68:22 reads *Retraham & liberabo Dominum, scilicet Christum, ex morte*, so 1738's *Dominum (inquit)* is Castellio's (`data/review/ps-audit.md`).

### Esther in 1554 and 1573 (checked for the open questions, 2026-11-30)

1554 = MDZ bsb10196330, hOCR of canvases 300–307, and crops read by Claude (301, 305, 306, 307); 1573 = MDZ
bsb10141277, hOCR of canvases 348–354 and crops read of 349 and 354. Canvases 350 and 352 print the same
8:9–10 lines in the OCR (one page photographed twice). The rest of the wording was not collated: the marginal notes
mixed into the OCR made a first try useless.

- **The Greek additions stand where 1738 has them**: in 1554, C (*G. Deumque tot eius opera …* to *… metu libera. H.*),
  D (*G.*, *L.*, *H.* interleaved as in 1738, as far as *G. magnifice ornatus*) and E (*G. Est autem eius epistolæ
  exemplum infra scriptum* … *aduersarios. H. Igitur ueredarii*, with *L. Nec uerò* and *G. Cum Aman* inside) are in
  the hOCR of canvases 303 and 305. 1573 has E's *L.* and *G.* at its verses 17–18 (canvas 353, hOCR) and ends with
  the same chapter 10 of 18 verses.
- **The notice before Mordecai's dream is Castellio's, and stood in the text.** 1554 (canvas 306, read) sets it in
  small type between *saluti consulens.* and *Anno secundo*, with a drop capital for each: *Quod sequitur, id in Græca
  lingua partim principium est totius libri, partim finis. In Hebræa nō extat. quod quia parum principio quadrare
  uidebatur, huc adiecimus.* 1573 (canvas 354, read) sets it there too, in italic, before verse 4. 1738 moved it to the
  foot of the page under an asterisk (leaf 617, read). Neither has any mark (*G.*, *H.*) in what follows.
- **The notice and the colophon at the end are Castellio's too**: 1554 (canvas 307, read) and 1573 (canvas 354, hOCR)
  print *ESTERAE FINIS.*, the small-type *Quod sequitur, ab autore scriptum non est …* and *Anno quarto regni …
  Hierosolymitanum.*, as 1738 does. Their absence from 1750 and Wikisource is those texts' loss.
- **In the end notice** 1554 has *in Ptolemæi Bibliothecam* (read; 1573's OCR *Ptolemai*), 1738 *Ptolomæi*
  (read, leaf 618), though 1738's colophon has *Ptolemæi*, *Ptolemæus*.
- **8:9 *decimotertio die mensis tertij, qui est Siuan*** in 1554 (canvas 305, read) and 1573 (canvas 352, hOCR): the
  13th is Castellio's own, against the Hebrew's 23rd.
- **2:7 *Hadassæ*** in 1554 (canvas 301, read) and 1573 (canvas 349, read); 1738 *Hadasæ* (reader 01).
- **9:8 *Phoratham*** in 1554 (canvas 306, read); 1573's OCR *Phoratam*, as 1738.
- **1:5** 1554's hOCR *rex idem omnes*, as 1738; 1573's hOCR *idem omnes*, without *rex*, as 1750.
- **10:10 (1738's) *idque regi indicauit*** in 1554's hOCR, as 1738; 1750 *regi idque*.
- **The whole book collated in phase 2** (2026-11-30; both hOCRs aligned to the draft word by word, f and ſ not told
  apart; 1554's hOCR has a word for 5,217 of the 5,412, 1573's for only 2,994, its 3:13–6:5 missing or out of order; 122
  words, mostly *quum*, *neque* and numerals, have one in neither): where they can be compared, the wording agrees but for spelling, 1:5 above, **6:13**, where
  1554 has *quoniam tamen eo inferior esse* and 1573 and 1738 *tamen ipse eo*, and two names 1738 alone changes: **1:10
  *Bazathæ*** (1554 canvas 301, read; 1573 canvas 348, hOCR; 1738 *Bezathæ*), **9:7 *Asphatham*** (1554 canvas 306, 1573
  canvas 353 *Asphathã*, both read; 1738 *Asphatam*), both restored in the edited text (Nathan, 2026-11-30). 1573 itself prints 9:8 *Phoratam* (read), where 1554 has
  *Phoratham*. The pages were not read but at these places.
- **4:11 *triduo*** for the Hebrew's thirty days: 1554 (canvas 303, hOCR) as 1738, so Castellio's own.
- **No 1554 annotation on Esther**: on canvas 835 (hOCR) *IN NEHEMIAM* is followed by *IN IOBVM*.

### The Song of Songs in 1738, 1554 and 1573 (phase 2 notes search, 2026-12-03)

From the notes reader (`data/review/song1-8-phase2/notes.md` §F): 1554 = MDZ bsb10196330, hOCR of canvases 385–387 and
842 (cached in `sources/mdz-1554/`) and seven crops covering the whole Song and its margins; 1573 = MDZ bsb10141277,
hOCR of canvases 445–448 (`sources/mdz-1573/`) and two crops. 1738 from phase 1 (`data/review/song1-8-transcription.md`).

- **Where**: 1554 pp. 745–750, canvases 385 (right column, after Ecclesiastes 12:14) to 387; *CANTICVM CANTICORVM.*,
  *CAPVT I.*, a pictorial initial *C*. 1573 canvases 445–447 (*IN SOLOMONIS SAPIENTIAM* on 448).
- **Argument and chapter summaries: 1573's, not 1554's.** 1554 has neither (each *CAPVT* runs into the text, seen).
  1573 prints *IN CANTICVM VNIVERSVM Argumentum.* (*Colloquium Seruatoris & Ecclesiæ. Domestici in Ecclesiæ hostes.
  Seruator lilium, columba. Solomo Christi imago …*, canvas 445, seen) and a summary to each chapter (2: *Christus
  lilium, ecclesia rosa …*, hOCR; 6–8 seen, canvas 447), which 1738 reprints. Who wrote them (Castellio before 1563, or
  Perna's editors) is unverified, as for Ecclesiastes' and Job's.
- **Castellio's speaker labels (1554).** 1554 sets the Song as a dialogue: each change of speaker begins a paragraph,
  and the margin names the speaker: beside the opening *Sulamitha Solomonis amica atq; sponsa.*, then *Solomo.*,
  *Amica.*, *Am.*, and from 2:2 *S.*, *A.*, *F.*/*Fœm.* (all seen; the list by verse in the notes file §F). Among his
  assignments: 2:7 and 8:4 (the adjurations) to Solomon (3:5 under the bride's turn from 2:8); 5:2 split, *Aperi mihi
  …* Solomon's; 6:13 split, *Reuertere* the women's, *Quid Sulamitham spectatis* Solomon's, through 7:9; 8:8–9 Solomon's
  (the *S.* displaced below 8:7's gloss; probable); 8:10–12 the bride's. **1573 keeps labels in chapter 1 only**
  (*Solomo.*, *Amica.*, by the hOCR; none on canvas 447, seen, for 6–8; 2–5 not seen, the hOCR shows none). **1738 has
  none.** Not in the edition so far (a question in the edition summary).
- **No annotations on the Song** in 1554 (canvas 842: *IN ECCLESIASTEM* is followed by *IN ECCLESIASTICVM*, hOCR) or
  in 1573 (no *ANNOTATIO*, hOCR of 445–447).
- **1738's eight footnotes are 1554's margins**, word for word but for spelling (all seen in 1554; 1573 the same, seen
  or hOCR): 1:7 *meretrice, nam meretrices velantur*, 1:14 *Est generosum aliquod genus vuæ*, 5:12 *candidissimæ*,
  6:12 *velocissimam* (1554's call before *Aminadabi*, 1573's before *meus*), 7:9 *mihi, qui tuus sum amicus; sed
  balbutit hic dormitans amator, et amicæ voces imitatur* (at *amico*), 8:1 *vtinam te possem quasi fratrem …*, 8:7
  *frustra laboret*, and *scilicet argenteos pendet*, whose call in 1554 and 1573 is before 8:12's *mille* (*mille tibi
  Solomo*), not 8:11's (1738's mark not rechecked).
- **Readings of Castellio's own**, as 1738 and 1573: 7:5 *capituli capillos regiæ purpuræ fistulis uinctæ* (the
  Vulgate's construal, *purpura regis vincta canalibus*: no captive king), 7:9 *dormitantibus labellis balbutienti*
  (the Hebrew's sleepers), 8:6 *Iouano inflammata igni* (the Hebrew's -yah read as the divine name; 1738 *iouano*),
  5:10 *uexillarius legionarius* (canvases 386–387, seen).

**In this edition** (Nathan, 2026-12-03, `data/review/song1-8-edition.md` point 3): 1554's speaker labels are printed as `\sp` lines at his places, written out (*S.* → *Solomō*, *A.*/*Am.* → *Amīca*, *F.*/*Fœm.* → *Fēminæ*; 1:2 his key *Sulamitha Solomonis amica atq; sponsa.*); 7:10 and 8:8 where the page probably places them. The front matter says they are his of 1554 and that 1738 omits them.

### Isaiah in 1738 and 1573 (phase 2, the draft's fixes, 2026-12-04)

From 1573's hOCR of canvases 484–522 (fetched to `sources/mdz-1573/`), three crops (canvases 486, 501, 505, seen),
1750's OCR (`sources/archive/1750/text.txt`) and MDZ's search API for 1554 (bsb10196330; hits only, no page seen);
the items in `data/review/isa1-66-draft-fixes.md`.

- **Where, in 1573**: canvases 485–518 (pages 925–992 by the hOCR's running numbers, some misread). Canvas 485 has
  the title *VATES . / ESAIAS .*, the book's argument *IN TOTVM ESAIAM* (hOCR *Saia vatis feculum . De Iudæorum
  calamitatibus vaticinium …*, the drop capital lost) and chapter 1; Jeremiah begins on 519 (*IEREMIAS . / IN TOTVM IEREMIAM*); Ecclesiasticus
  ends on 484 (all hOCR). Chapters carry summaries (*CAPVT X.* with *In legislatores Deus …*, canvas 491), scripture
  references in the margins (*Rom.9.29* at 1:9, canvas 485) and Castellio's annotations in the text under *ANNOTATIO.*
  / *ANNOTATIONES.* (canvases 486, 489, 502, 507; e.g. on 43:14 *Mittam Babylonem demolitum claustra.) In Hebreo est,
  Mittam & demoliar*, canvas 507), all hOCR; not compared with 1738's footnotes. Its verse numbers differ from 1738's
  in places (3:12 is its 13, seen; 24:12's *ictaque est vastitate porta* ends its 11, hOCR).
- **Where, in 1554** (from the search hits and hOCR, no page image seen): the text about canvases 416–447 (1:8 on 421,
  3:12 on 422, 8:10 on 424, 19:4 on 428, 30:19 on 433, 47:9 on 440, 49:23 on 441, 56:8 and 58:9 on 444, 65:11 on 447);
  the annotations *IN ESAIAM* on canvases 842–846.
- **1738's printing slips are 1573's right words** (hOCR): 10:23 *quidem*, 10:30 *attende*, 19:4 *Dominus*, 24:12
  *vastitate*, 24:16 *agunt*, 37:3 *pariendum*, 41:6 *adiuuant*, 42:20 *nec*, 44:24 *porrexi*, 45:10 *gignat ,*,
  46:3 *omnes*, 49:4 *consumo*, 51:17 *Expergiscere*, 55:11 *in verbo*, 60:21 *quod*, 61:10 *suo*; 16:5 ends with a
  stop. 11:10 1573 *Iſæam* and 46:3 *Iacobea*, where 1738 sets the adjectives lower case.
- **1738 = 1573 against 1750 or Wikisource**: 1:9 *reliquias nobis reliquas* (1750 *reliquias … reliquias*), 4:4
  *Sioniarum* (Wikisource *Sionarum*), 5:10 *reddent* (Wikisource *reddunt*), 33:15 *ſuam manum* (crop; 1750's OCR
  *tuam*), 41:22 *quæ ſint euẽtura* (crop; 1750 *sunt*), 41:23 *prodeste*, 65:7 *suffiuerunt*.
- **1738 alone against 1573 and 1750**: 3:12 *infantes* (1573 *infames*, crop; 1750 and 1554 *infames*), 19:4
  *duorum* (*durorum*; 1554 too), 47:9 *Atque* (*Atqui*; 1554's word there not seen, its next words *tantam copiam* for *vim*), 49:23 *dimisso* (*demisso*; 1554 too).
  1738's *infantes* matches the Hebrew's "children"; whether it is a slip or a later editor's correction is not known.
- **1573's and 1554's margins and annotations on Isaiah** (notes reader, parts 3 and 4, 2026-12-04;
  `data/review/isa1-66-phase2/notes.md` §D, §E, §H; 1573 hOCR of canvases 485–518 and six crops, seen; 1554 by the
  search API and the hOCR of canvases 421–446 and 842–846, no 1554 page image seen):
  - **The footnotes are Castellio's margins.** Nearly every one of 1738's 183 footnotes that 1573's OCR shows stands in
    1573's margin at the same word with a letter (about two thirds are legible in the OCR; the rest fall in its gaps, not
    found to differ). 1554 has them in its margin too where the search API's snippets show them: 8:10 *Hebraice, …
    Emmanuel, … [no]men pueri superius po[situm]* (canvas 424), 10:21 *d. Alludit … Sariasub* (425), 27:7 *a. hos duos …
    uersus non … intelligo, … deóque de* (431), 58:9 *b. Hoc non … Intelligo.* (444). So Castellio's two admissions in
    Isaiah are of his lifetime: **27:7 *Hos duos versus non intelligo, ideoque de mea translatione dubito*** and **58:9
    *Hoc non intelligo*** (1573 *b Hoc non intelligo.*, canvas 515, seen; 1738 leaf 867 *g)*, its letter lost in the
    gutter).
  - **1573 completes or places four of 1738's** (seen): 10:34 *h Senacheribi exercitus.* (canvas 491), the note whose foot line
    the 1738 scan cuts (828 *l)*); 827 *e) milites.* on *virgulta* (10:17; canvas 491) and 873 *i) in vlnis.* on *ad
    latus* (66:12; 1573 *f in vlnis.*, canvas 518), both without a visible call in 1738; and 1573's call *h* for 872 *a)
    Adludit ad nomen Meni.* stands at 65:12 *numerabo* (canvas 518), where reader 20 placed 1738's faint call at 65:11
    *peragitis*.
  - **858 *d)* (47:9)**, cut by the gutter in the only 1738 scan (*d) copiam* … *edit, n*, seen): 1573 has no note at
    *tantam vim* (canvas 509, seen); **1554's text reads *ob astrologiæ tuæ tantam copiam*** (canvas 440, search API).
    So *d)* gives the earlier word, like the *1. ed.* notes; its ending is unread.
  - **Castellio's 1554 annotations on Isaiah**: *IN ESAIAM … EX CAP. I.* from the foot of canvas 842 to canvas 846
    (after the annotations on Ecclesiastes; the OCR's page numbers 381–388), about 36 annotations from 1:1 (*Oraculum*,
    on חזה) to 58:4 (*Isto pacto ieiunaueritis*), each a lemma closed by *)*, with Hebrew points (4:2's ל as a nominative,
    31:8 and 49:5 readings with *uetus*, 49:24 עריץ for צדיק), Latin authors (Pliny the Younger, Livy, Horace, Terence,
    Cicero) and Christian readings (7:14's *puella* and Matthew's *virgo*, chapter 9, 56:8 Gog and Magog, 32:15 Judaea
    wasted from Sennacherib to Titus). **1738 marks each with an asterisk and does not print it**: the 36 asterisks the
    transcription found "without a note" (1:1 to 58:4) are at the 1554 lemmas, in order (8:2 and 8:11's lemmas not legible
    in the OCR). **1573 prints the same annotations under the chapters** (*ANNOTATIO.* / *ANNOTATIONES.*, canvases
    486–515), the wording matching where compared (7:13, ch. 9, 17:4, 43:14, 48:6; OCR only, no word-by-word collation).
  - **The *1. ed.* notes are not 1554**: at 30:19 1554 already has the later wording (*Nam in Sione habitāte populo,
    Hierosolymis nõ flebitis*, canvas 433, hOCR) against 1738's *Nam sionio populo … 1. ed.*; at 1:8 1554 has the *1. ed.*
    wording in its text (*tugurium in horto cucumerum*, canvas 421) and so at 47:9 (*copiam*). So *1. ed.* is presumably
    1551, and some of its words lasted into 1554 and changed by 1573 (or in a revision between; unverified). 2:18
    *diuosque* not found in 1554 by the search API.
- **Oracle headings 1573 lacks** (verse readers r3 and r4, 1573's hOCR; `data/review/isa1-66-phase2/r3.md`, `r4.md`):
  1738 sets *In Moabitas oraculum.* (15:1), *In Damascum oraculum.* (17:1), *In Aegyptum oraculum.* (19:1) and *In Tyrum
  oraculum.* (23:1) as heading lines; 1573 opens those chapters with the verse straight after the chapter summary
  (canvases 493, 494, 495, 496). It does print 13:1 *In Babylonem oraculum …*, 14:28, 21:1 *In ſyluam marinam oraculum.*
  and 22:1 *In fatidicam vallem oraculum.*; at 21:11 and 21:13 the hOCR shows none, but its columns run together there
  (not certain). 1738's four may be a later editor's, made on the pattern of 13:1; unverified (no page seen; 1554 and
  1556 not looked at).
- **Found by the verse readers** (2026-12-04): 49:7 1738 *ſuis* (leaf 860, seen by Claude) where 1573 prints *sui*
  (canvas 510, seen by r9) and 1750 *ſui* (OCR): a 1738 slip. 44:28 1738 *quippe* (leaf 856, seen by r8) where 1573
  prints *quique* (canvas 508, seen by r8), 1750 *quippe* as 1738. Four of 1738's long ſ were read as *f* in phase 1
  (10:14 *ſtridente*, 27:8 *deſerendo*, 33:14 *ſontes*, 42:22 *adſerente*; all seen by Claude), found through 1573.
- **Final audit (2026-12-16)**: 1573 read through MDZ's OCR search: 18:2 *Ite ſenes nuncij* (as 1738), 37:12 *quas mei maiores euerterunt* (1738's *meos* a misprint; edited *meī*), 51:20 *velut irretiti viri* (canvas 512, as 1738); and 33:23 read by Claude on the page image (canvas 501): *neq; malum firmabunt ſuam*, its margin *alloquitur hostium clas[sem]*, so 1738's *suam* is Castellio's (`data/review/isa-audit.md`).

### Ecclesiastes in 1738, 1554 and 1573 (phase 1, 2026-12-03; phase 2 notes search, 2026-12-03)

From the three readers of 1738's leaves 742–751 (`data/review/eccl1-12-transcription.md`,
`eccl1-12-transcription-readers.md`), the page images seen by Claude where noted; 1554 and 1573 from the notes reader
(`data/review/eccl1-12-phase2/notes.md` §G): 1554 = MDZ bsb10196330, hOCR of canvases 381–385 and 842 (cached in
`sources/mdz-1554/`) and the crops named there; 1573 = MDZ bsb10141277, hOCR of canvases 440–445
(`sources/mdz-1573/`) and four crops.

- **Title** (leaf 742, p. 670, seen): *ECCLESIASTES, / HOC EST, / CONCIONATOR.*, then *IN ECCLESIASTEM TOTVM
  ARGVMENTVM.* and an italic summary of the whole book (*Rerum omnium vanitas … Qui tandem omnium finis.*), as 1573
  has an *ARGVMENTVM IN TOTVM IOBVM*. **1573 has it** (*IN ECCLESIASTEM TOTVM Argumentum.*, canvas 440, hOCR) and the
  chapter summaries (3: *Ioua rebus omnibus tempus proprium constituens. Incertus mortalium finis.*, canvas 441, seen);
  **1554 has neither**: *ECCLESIASTES, / HOC EST / CONCIONATOR,* and *CAPVT PRIMVM.* straight before 1:1 (canvas 381,
  hOCR), and chapters 3 and 12 begin with the text (seen). Each chapter in 1738 has its italic summary under *CAPVT*.
- **Layout**: running prose in two columns; 1:1 (*Dicta concionatoris, Dauidis filii, Hierosolymæ regis.*) is a
  roman heading line with a hanging indent above the drop capital of 1:2; no other indent. No *G.*, *L.* or *H.*
  marks. 65 lettered footnotes (glosses, most on 12:3–6's figures of old age), among them on 12:6 *Hæc quatuor ego non
  intelligo.* (leaf 750, reader 03). Three asterisks with no note (3:1, 3:11, 8:10).
- **Where, in 1554**: the text on canvases 381–385 (*ECCLESIASTES* from the left column of 381; 12:14 ends in the left
  column of 385, where *CANTICVM* follows; hOCR); 1573 on canvases 440–445.
- **The footnotes are Castellio's 1554 margins.** 1554 prints lettered margins beside the text; every one found in the
  hOCR and the crops (about fifty of 1738's 65, from 3:11 to 12:13) is 1738's footnote at the same words, changed only in
  spelling: among them 12:2–6's figures (*a. senio cæcutias … h. dentibus parũ mandentibus. a. galli, hoc est parum
  dormiet …*) and **12:6 *e. Hęc quatuor ego non intelligo.*** (canvas 385, seen, the call before *abrumpatur*), so the
  admission is Castellio's, in his lifetime; 1573 prints it too (*n Hæc quatuor ego nó intelligo.*, canvas 444,
  hOCR). Two of 1738's odd notes are 1554's already: 4:5 *b) famet.* (1554 *b.famet.*, seen; for *semet*?) and 4:8 *d)
  prima persona pro tertia, ut Prou. 23* (1554 *ut Pro. 23.*; 1738 adds *36*). 1738's *f) Hierosolyma.* (8:10, no call)
  is 1554's margin beside *ex sacro loco* (1573 *e Hierosolyma.*, its call before *sacro*, seen). 11:4 1738 *meter* is
  1738's slip (1554 *metere*). 1554's cross-references (*Pro. 22.* at 7:1, *Prou. 20.*, canvas 383) are not in 1738.
  The rest of the 65 were not found in the hOCR's broken margin lines (unverified, none found to differ).
- **Castellio's 1554 annotations** (*IN ECCLESIASTEM.*, canvas 842, seen): one on the whole book (*HIC Liber est de
  finibus bonorum, siue de uitæ uanitate scriptus …*: this life is vain, pleasure its one seasoning, the true good
  awaited in the next life, against readers who take *epulare, pota* as licence) and three on single verses, *EX CAP.
  III.* 3:1 *Sua cuique rei tempestiuitas* (commentary) and 3:11 *In eorum corda ita uitam indiderit* (*Quod autem
  uerto Vitam, in Hebræo est Seculum, siue æuum, quod pro uita ponitur*), *EX CAP. VIII.* 8:10 *Commendari in urbe*
  (*וישתבחו lego cũ Græco & Latino interprete, nõ וישתכחו, hoc est obliuioni tradi*: a reading of the versions against
  the Masoretic text, which the BSB and the NRSVue follow too). **1573 prints the three verse annotations in the text**,
  under *ANNOTATIO.* after chapters 3 and 8 (canvases 441, 443, seen), with verse numbers, and leaves out the one on the
  whole book. Neither marks the lemmas in the text.
- **1738's three asterisks are the annotations' places**: before *SVa* (3:1), *in eorum corda* (3:11) and *commendari
  in vrbe* (8:10), exactly the three lemmas; 1738 marked where an annotation belonged and printed none. This supports
  the reading of Ruth 3:16's lone asterisk as the same thing.
- **Readings of Castellio's own** (1554 = 1573 = 1738): 2:25 *quis enim plus quam ego comedat aut liguriat?* (canvas
  381, hOCR), 4:13 *puer eruditus & sapiens* (382), 9:2 *boni puriq; & impuri … boni & improbi* (384), 10:17 *rex
  canos habet* (384; 1573 canvas 444), all hOCR. **5:12**: 1554 *siue parũ siue multũ* (canvas 382, seen), as 1573 and
  1750; 1738 alone *paruum*.
- **1738 against 1750** (1750's OCR): wording differs at 1:6 *abit* (1750 and Wikisource *abiit*), 1:9 *nec est
  quidquam* (*nec quidquam*), 2:21 *sapientia, scientia officioque* (1750 lacks *scientia*), 7:2 *insinuat*
  (*insinuet*), 8:17 *inueniat* (*inuenit*), 10:8 1738 *angui.* (1750 *anguis.*). 1573 has 1738's words at 1:6, 1:9,
  2:21, 7:2 and 8:17, and *anguis* at 10:8 (`data/review/eccl1-12-draft-fixes.md`, hOCR).

### 3 Esdras in 1738 (phase 1, 2026-12-10)

From the nine readers of 1738's leaves 554–570 (`data/review/1esd1-9-transcription.md`, `1esd1-9-readers/`), the reading
sheets seen by Claude where that file says so. 1554 and 1573 not yet examined for 3 Esdras.

- **Place and title**: Nehemiah ends in the top half of leaf 554 (not 554 entire, as the Tobit entry below said); then an ornament,
  *ESDRAE LIBER III.*, *CAPVT I.* and an italic summary. The running heads read *ESDRAE* / *LIBER III.*. The book ends on 570 at
  9:56 *didicerant.* with no *FINIS*, and the catchword *TOBIAS.* leads to 571.
- **What it is**: the Greek 1 Esdras (the Vulgate's 3 Esdras), translated in nine chapters, 451 verses as 1738 numbers them
  (Brenton's Greek: 448). The numbering is 1738's own, near the Greek's, and **1750's margin repeats it line for line**: a sign
  the two Leipzig printings share it (whether it goes back to Castellio's editions is unverified).
- **The mark *G. L.***: an italic line by itself between chapter 1's summary and 1:1, with no *H.*, as before Daniel 13
  (Susanna) in the same volume.
- **Two footnotes**, both signed by an editor's *a)*:
  - *Hoc ( ) ex 1.Esd.7,9. adieci.*, to the parenthesis *(primo die mensis quinti)* at 8:5, taken from Ezra 7:9.
  - *hoc correximus ex 2, Esdr. 8, 9.*, to the name *Attharates* at 9:50, corrected from Nehemiah 8:9.

  The first person (*adieci*, *correximus*) may be Castellio's or the Leipzig editors'. Unverified until 1554 or 1573 is seen.
  (Answered below: both are Castellio's margins in 1554 and 1573.)
- **No Wikisource text and no 1726 text** (`TXT/1`) for this book.

### 3 Esdras in 1554 and 1573 (phase 2 notes search, 2026-12-10)

From the notes reader (`data/review/1esd1-9-phase2/notes.md`). 1554 = MDZ bsb10196330, hOCR of canvases 273, 274, 282 (the book's
start, chapters 1–2, its end) and 835 (the annotations); 1573 = MDZ bsb10141277, hOCR of canvases 320, 321, 324, 326, 328, 329, and the
search API's hits (canvas 322). **No page image seen**: everything below is from the hOCR, unverified on the page.

- **Place**: in both, *ESDRAE LIB. III.* follows directly on the end of Nehemiah (*… Memento mei, mi Deus, ad meam vtilitatem.*; 1554
  canvas 273, 1573 canvas 320) and ends where Tobit begins (1554 canvas 282, 1573 canvas 329): the order Nehemiah, 3 Esdras, Tobit is
  theirs, as 1738's.
- **1573 prints an *ARGVMENTVM IN TERTIVM librum Esdræ*** (canvas 320: *… Iosia pascha celeberrimum. Aegypti rex in Charcamim …*) before
  chapter 1's summary; 1738 does not print it. 1554 not checked for it.
- **The mark *G. L.*** stands at 1:1 in both (1554 canvas 273 *G. L.* beside *CAPVT I.*; 1573 canvas 320 *G.* and *L.* above *GIT autem
  Iosias*), with no *H.*: Castellio's mark for the whole book, as 1738 prints it.
- **One annotation**, on 3:7 *Darii familiaris diceretur*: 1573 under chapter 3 (canvas 322, search API), 1554 among the annotations as *IN
  ESDRAE LIB. III.*, *EX CAP. III.* (canvas 835, its lemma not legible in the OCR): the Greek *συγγενής* means kinsman, *sed videtur ex*
  [a Hebrew word, garbled in the OCR] *translatum (nam hunc librum ex Hebræo Græcum factum iudico, tametsi Hebræus interciderit) quod verbum
  etiam familiarem notat, & amicum*; a king's *familiaris* is the better sense, since wisdom cannot make a man a kinsman. So Castellio judged
  the Greek 3 Esdras a translation from a lost Hebrew. 1738 keeps the call as an asterisk after *familiaris diceretur.* (leaf 558) without
  the note.
- **1738's two footnotes are Castellio's margins**: 8:5 *Hoc ( ) ex 1. Esd. 7. adieci* (1573 canvas 326, beside *( primo die mensis quinti
  )*); 9:50 *a hoc correximus ex 2. Esdr. 8* (1554 canvas 282, beside *Deinde Attharates & Esdras*; 1573 canvas 329, the call after
  *Attharates*).
- **His harmonizing with Chronicles at 1:38**: *vinctosque primates & eius fratrem Ioachazum abduxit in Ægyptum* in 1554 (canvas 274) and
  1573 (canvas 321) as in 1738, against the Greek (Joakim brings his brother Zarakes *out of* Egypt); 1554's margin at 1:1 cites
  *4.Reg.23*, *2.Par.35* (canvas 273).
- **Names**: 1554 prints *Abaſſaro* at 2:12 and *Sannabaſſaro* at 2:15 (canvas 274), as 1738 and 1750: Sasbasar's first form is not a
  Leipzig misprint. 1573's 2:12 not looked at.
- **Numerals and verse numbers**: 1573 prints the lists in figures as 1738 (canvas 324: *Ab Hierichone 345. Ab Annaa 3330.*, *A Merutho
  1502. A Phassarone 1047. A Carme mille septemdecim.*, *cameli 435. equi 736. muli 245. asini 5525.*), whereas Ezra 2 and Nehemiah 7 are in
  words; and numbers the verses as 1738 does where looked at (4:58–63, 5:23–38, 8:5–9, 9:13–52). So 1738's numbering of 3 Esdras is at
  least 1573's. 1554's hOCR of canvases 273–274 shows no verse numbers (as in Tobit), only marginal line numbers.
- **Margins 1738 drops**: summaries (1554 *Iosias agit Pascha*) and cross-references (1573 *1. Esdr.2.61* at 5:38, canvas 324).
- **Two numbers against the Greek, Castellio's own (final audit, 2026-12-18)**: 5:25 *A Merutho 1502* (the Greek and Ezra 2:37 have 1052) and 5:41 *serui & ancillæ 7347* (the Greek and Ezra 2:65 have 7337) are in 1554 (canvas 277, search API: *A' Meru. tho 1502.*, *horum ferui & ancillæ 7347.*) as in 1573, 1738 and 1750 (OCR). Kept, not corrected.

### 4 Esdras in 1554, 1573 and 1738 (phase 2 notes search, 2026-12-16)

From the notes reader (`data/review/2esd1-16-phase2/notes.md`). 1554 = MDZ bsb10196330, hOCR of canvases 550–567 (Malachi's end, 4
Esdras) and 863–864 (the annotations); 1573 = MDZ bsb10141277, hOCR of canvases 642–662 and the search API. 1738 from the read lines
(`data/witnesses/read-1738/2Esd1-16.tsv`, leaves 1068–1096) and its OCR. **No page image seen**: everything from 1554 and 1573 is from
the hOCR, unverified on the page.

- **Place: after Malachi in all three, by Castellio's choice.**
  - **1554**: Malachi's last words, then *ESDRAE LIBER IIII*, an *Admonitio ad Lectorem* and *CAPVT I.* (canvas 553, pages 1091–1092),
    to about canvas 566.
  - **1573**: *ADMONITIO AD LECTOREM de IIII. Libro Esdræ* at the foot of canvas 644 under Malachi 4:6; the book on 645–661 (pages
    1245 ff.); then on 661 *HISTORIAE CONTINVATIO EX IOSEPHO. EX FLAVII IOSEPHI LIBRO IVDAICARVM ANTIQVITATVM Vndecimo: CAPVT vii.* So
    1573's 645–661 is 4 Esdras alone: the "3–4 Esdras (645–660)" of the 2026-11-13 list below is wrong for 3 Esdras, which is at 320–329.
  - **1738**: on the leaf where Malachi ends (1068), as the Malachi section above records.
- **The *Admonitio*** (the same text in 1554 and 1573; read on the page images 2026-12-18: 1554 canvas 553, 1573 canvas 644)
  says four things:
  - *Hic liber Latinè tantùm extat*, but in a diction that makes him suspect it went from Hebrew into Greek and then into Latin, or was
    written in Greek *ab Hebraizante*, as the New Testament was;
  - he made it more Latin than the Latin he had (*ne quem hic sermonis dissimilitudo offenderet, & simul vt alicubi esset clarior*);
  - he joined it to the prophets, *quippe vatem*, so that all are in one body (1573: *Eum nos … & cum cæteris vatibus,
    quippe vatem, coniunximus, vt omnes in vno corpore habeantur*; 1554 the same but *cęteris Vatibus*, *uatem*, *ut*,
    *uno*; *eum* is the book, *hic liber*, so the prophet he means is its author);
  - its author calls it the second, but it is to be called the fourth, as is usual.

  **1738 does not print the *Admonitio***: its read lines run from Malachi to *\c 1*. Neither 1738's nor 1750's OCR has *suspicer* or
  *tantum extat*.
- **No *G.*/*L.* mark** at its head in any of the three: there was no Greek to mark against.
- **1573's *IN LIBRVM IIII. ESDRAE Argumentum*** (canvas 645: *Esdræ vatis progenies. Populi Iouani facinora. …*): 1738 does not print
  it. 1554's not seen.
- **Nine annotations**, the same lemmata in both editions: 5:41; 6:48 (*stupida*: the Latin's *muta*, from Greek *κωφός*); 8:4, 8:6,
  8:44, 8:46; 9:20 (*Tunc enim quisque.) Videtur hoc velle dicere, Tunc omnia parebant: vt sit masculinum pro neutro, ab Hebræo Chol.*);
  11:4 (the Latin's *Sed et ipsa* an error from the feminine *κεφαλή*); 16:50 (his emendation of *Zelatur fornicaria mulierem idoneam*).
  - **1573** prints them inside the book, after chapters 5, 6, 8, 9, 11 and 16 (canvases 649, 650, 652, 654, 655, 661).
  - **1554** prints them at the end of the volume as *IN ESDRAE LIB. IIII.*, after *IN MALACHIAM* and before *IN SAPIENTIAM* (canvas 864).
  - 1738 drops them all, except the substance of 8:46, as its footnote *b)*.

  They show him correcting the Latin from a Greek he supposed behind it.
- **1738's 34 footnotes are all Castellio's margins**: each stands in 1573's margin at the same place, relettered by page. Several are in
  1554's too (*Addirim* and *Mara* on 553, *In uetere* at 6:31 on 558, *Octauius* on 563, *Christus* on 566). Among them:
  - his doubts about the Latin (6:31 *In vetere legitur … an recte verterim nescio*; 13:3 *In vetere est: cum millibus cæli, nescio an
    velit dicere: aduersus cælestes copias*);
  - his reading of the eagle (12:13–15 *imperium Romanum*, *duodecim Cæsares*, *Octauius Augustus*) and 16:51 *Christus*.

  The table is in the notes file.
- **Readings that are his, not 1738's**:
  - 5:16 *Salathiel dux populi* (1554 canvas 556, 1573 649), with no *Salathiel* at 3:1 (1573 canvas 647 *Anno ab excidio vrbis tricesimo,
    cùm essem in Babylonia*);
  - 12:32 *hic est ventus* (1554 563, 1573 656);
  - 14:44 *libri quatuor & ducenti* (1554 566; 1573 *ducenti* on 659);
  - chapter 7 without the passage modern versions number 7:36–105: 1573 runs 7:35 into 1738's 7:36 and ends the chapter at 70 (canvases
    651–652).
- **Verse numbers**:
  - **1573** numbers the verses as 1738 where looked at. It also **numbers 8:3** (*multis quidem creatis, sed paucis seruandis*) and
    **8:4** (*At ego: Hauri ergo …*; its annotation's lemma *4. Hauri ergo*), which 1738's margin skips (canvas 652). Its chapter 16 ends at
    79 (1738 78; not looked into).
  - **1554** has no verse numbers, only marginal line counts.
- **Margins 1738 drops**: cross-references (1573 *1. Esdr. 7.1.*, *Exod. 16.13.*, *Psal.105.39*; 1554 *Esd.7*, *Exo.14*) and
  side-heads (1573 *Exprobrat Dominus Iudæis sua in eos beneficia*, *Decem tribus à Salmanasare in Assyriam translatæ*).
- **14:31 *sorte* and 9:7 *credideritis* (final audit, 2026-12-19).** 14:31: 1573 (canvas 658, **image seen**) prints *Sionia terra
  ſorte data*, a long s with no crossbar beside the f of *fo-/ret* on the same line; 1738's read lines have *forte* (leaf 1091; the page
  not re-read); the edited text takes *sorte*, "by lot" (the old Latin *in sortem*). 9:7: 1573 (canvas 653, hOCR only) prints *fide, qua
  credideritis*, as 1738; kept (`data/review/2esd-audit.md`).

### 2 Maccabees in 1738 (phase 1, 2026-12-17)

Read on 1738's leaves 1129–1154 by thirteen readers (`data/review/2macc1-15-readers/`), with 1750's OCR as a check; 1554 and 1573 not
yet examined for 2 Maccabees.
- **Title and place**: *MACHABAEORVM / LIBER II.* under an ornament on leaf 1129, after 1 Maccabees (which fills leaf 1128); each
  chapter has an italic summary, not transcribed.
- **The end of the Old Testament**: 2 Maccabees ends on leaf 1154 (*Atque hic finis erit.*) with no colophon of its own; below it,
  across the page, *VETERIS TESTAMENTI* / *FINIS.*, a woodcut tailpiece (a putto reading between two lamps) and the catchword
  *NOVVM*. So 1738's first volume closes its Old Testament with the Apocrypha inside it, 2 Maccabees last (reader 13).
- **Numbering**: 557 numbered verses, mostly the Clementine Vulgate's, the divisions differing in places (one or two clauses early at
  4:35, 6:22, 6:24, 8:8, 9:7, 14:24; 5:2 split; 11:37–38 one ahead). 1738 has no verse for the Vulgate's 11:38 (the date): its 12:1
  begins with it (*IGitur anno centesimo quadragesimo octauo, Xantici vicesimaquinta, …*), as 1750 does. The margin has no **7:7**
  (1750 prints 7 at *Hoc pacto*); it prints **15:38** as *83*.
- **Three footnotes**, two giving the Latin (Vulgate) reading (whether Castellio's own, or Bünemann's, is not checked: 1554 and 1573 not yet seen): 6:1 *a) Latinus habet Antiochenum.* (at *Atheniensem*),
  13:15 *a) Latinus quatuordecim.* (at *quatuor millia*), and 7:24 *b) suspicans ex pronuntiatione matris, (nam ipse hebraice nesciebat,)
  eam sibi maledicere.* No *G.*/*L.*/*H.* marks; 1750 has an asterisk at *et Macedones* in chapter 8 that 1738 lacks (reader 07).
  (Answered 2026-12-17, next section: all three are Castellio's margins in 1554 and 1573.)

### 2 Maccabees in 1554, 1573 and 1738 (phase 2 notes search, 2026-12-17)

From the notes reader (`data/review/2macc1-15-phase2/notes.md`). 1554 = MDZ bsb10196330, hOCR of canvases 5, 7, 567–580, 590–610 and
863–864, page images of 593 and 603; 1573 = MDZ bsb10141277, hOCR of canvases 16, 22, 661, 663–672 and 684–704, page images of 688 and
698. Everything not on a page image named here is from the hOCR, unverified on the page. 1 Maccabees was looked at only for its place and
head.

- **Place: inside the Josephus history, between the Testaments.** In both editions, after 4 Esdras, *HISTORIAE CONTINVATIO EX IOSEPHO*
  (*Antiquities* XI, *CAPVT vii*, Bagoses: 1554 canvas 568, 1573 canvas 661), then *MACHABAEORVM LIBER I* (1554 from canvas 575; 1573
  from 669, with *IN I. LIB. MACHABAEORVM Argumentum*), then 2 Maccabees (1554 canvases 593–606; 1573 canvases 688–701, pages 1331 ff.),
  then on the page where it ends *QVAE POST MACHABAEOS GESTA SVNT, EX FLAVII IOSEPHI ANTIQVITATVM LIBRO DECIMOTERTIO. CAPVT XV.*
  (*Ptolemæus principatum affectat, Hyrcanus occupat*; 1554 canvas 606, 1573 canvas 701), up to the New Testament. 1573's *Ordo librorum*
  (canvas 22): *Historiæ continuatio ex Iosepho* 1277, *Machabæorum libri II.* 1293, *Continuatio historiæ ex Iosepho* 1357. (This also
  refines the 2026-11-13 list below, "the Maccabees (669–698)": 1 Maccabees 669–687, 2 Maccabees 688–701.)
- **Why the history is there**, in the *admonitio* (1573 canvas 16, 1554 canvas 7, the same words): the Bible's history is *mutila*,
  holding nothing *ab Esdræ temporibus vsque ad Machabeos, itemq; à Machabeis vsque ad CHRISTVM*, so *eam suppleui ex Iosepho, scriptore
  Iudæo*; *Neq; verò id feci, quò supplementum hoc pro sacris literis habeatur*; *Quòd si cui tamen displicebit hoc supplementum, licebit
  non legere.* The same list names *Machabeis* among the books *quæ cùm in Hebræo non extent, de Græco transtulimus*. 1554's title page
  (canvas 5): *adiecit ex Flauio Iosepho historiæ supplementum ab Esdræ temporibus usq; ad Machabæos, itemq; à Machabæis usq; ad CHRISTVM*.
- **1738 drops the Josephus history** (its OCR has neither *CONTINVATIO* nor *Bagoses*; not checked on the page) and ends its Old
  Testament with 2 Maccabees (*VETERIS TESTAMENTI FINIS.*, leaf 1154).
- **Titles**: 1554 *MACHABAEORVM / LIBER SECVNDVS.* (canvas 593, image), set under 1 Maccabees' last lines, with *CAPVT I.* and no
  *Argumentum*; 1573 *MACHABAEORVM / LIBER II.* and *IN II. LIB. MACHABAEORVM Argumentum.* (canvas 688, image: *Iudæorum ad populares
  epistola. Antiochi lethum. Ignis putei. … Nicanoris nex.*), an italic summary under each chapter. 1738 keeps the chapter summaries, not
  the *Argumentum*.
- **No *G.*/*L.*/*H.* mark** at the head (images) or inside (hOCR), in either. **No annotations**: none inside the book in 1573; none at
  the end of 1554 (its annotations go *IN MALACHIAM*, *IN ESDRAE LIB. IIII.*, *IN SAPIENTIAM*, canvases 863–864).
- **1738's three footnotes are Castellio's margins**, at the same places in both editions: 6:1 *Latinus habet Antiochenum* (1573 canvas
  692, 1554 598; his text follows the Greek's *senem Atheniensem*); 7:24 *suspicans ex pronunciatione matris (nam ipse Hebraice nesciebat)
  eam sibi maledicere* (1573 693, 1554 599); 13:15 *Latinus quatuordecim* (1573 699, 1554 604). Not Bünemann's.
- **Other margins 1738 drops**: side-heads (1554 *Præfatio* at 1:1, image; 1573 *Propositio* at 2:20, *Secundus* … *Sextus*, *Mater* down
  chapter 7) and cross-references (1573 *Deut.32.43* at 7:6, *4.Reg.18.* at 8:19, *2. Par.16.12* in chapter 9).
- **Readings that are his, not 1738's** (1573, and 1554 where looked at): 1:10 *Anno centesimo duodeuigesimo* (the Greek 188); 4:40 *duce
  quodam tyranno* (the Greek a name, *Τυράννου*; the Vulgate the same as Castellio); 10:35 *illucescente vigesimo quinto die* (the Greek
  the fifth day and twenty young men); 11:33 and 12:1 *Xantici vigesima quinta* (the Greek the fifteenth); 12:1 opening with the date,
  after 11:38's *Valete*; 12:24 ***à Sositheo, & Sosipatro*** (1573 canvas 698 and 1554 canvas 603, page images), though 12:19 has
  *Dositheus & Sosipater* (1573 canvas 698, image) and the Greek *Δωσίθεον* at 12:24: his slip, not 1738's; 12:29 *stadia sexaginta*
  (the Greek 600); 12:36 *Gorgianis* (the Greek *τῶν περὶ τὸν Ἔσδριν*).
- **Verse numbers**: 1573 numbers the verses; 1554 has line counts only. 1573 **numbers 7:7** at *Hoc pacto cùm primus occubuisset*
  (canvas 693), where 1738's margin has none; it begins **14:9** at *His omnibus perspectis* (canvas 699), where 1738 and 1750 set 9 three
  lines early at *Nam eorum*; it begins 13:2 at *& cum eo Lysiam* and 14:14 at *Tum extranei* (canvas 699), as the edited draft's fixes;
  it divides 4:35 and 6:22 as the Vulgate, not as 1738; its chapter 15 ends at 40, as 1738 (whose *83* is 38).
- **1738's margin numbers seen on the page** (Claude, phase 2, 2026-12-18): leaf 1149, column 1, line 31, the *2* beside *am , et cum eo
  Lyſiam*; leaf 1151, column 1, line 6, the *14* beside *templi. Tum extranei*. So 1738 starts 13:2 and 14:14 where 1573 does; the read
  lines had put the starts inside the words *Iudæ-am* and *summi templi*, corrected in `text/orig/` on settling (`2macc-orig-fixes.md`).
  Leaf 1150, column 2: the *9* beside *…bens Nam eorum, quos dixi, im-*, *His omnibus perspectis* opening a line with no number: 1738's
  own 14:9, kept (decision 90; `2macc1-15-edition.md`).
- **The BSB copy of 1573** has a later owner's handwriting in the margins of canvas 698 at 12:43–46 (*An sit orandum pro Mortuis?* and a
  Protestant answer, *De Oratione verò pro defunctis verbum & mandatum Dei non extat …*; image): not Castellio's.
- **8:6 and 10:35 (final audit, 2026-12-19; hOCR only, not seen on the page).** 8:6 *& oppida, viroſq; de improuiſo aggrediens* (1573
  canvas 694; 1554 canvas 599 *oppida uiros*), as 1738, where the Greek has towns and villages. 10:35 *illuceſcente vigeſimo quinto die*
  (1573 canvas 696; 1554 canvas 602), as 1738: the Greek's twenty young men at dawn of the fifth day read as a date, against his own
  four days in 10:33. Both kept (`data/review/2macc-audit.md`).

### Tobit in 1738 (phase 1, 2026-12-09)

From the eight readers of 1738's leaves 571–586 (`data/review/tob1-14-transcription.md`, `tob1-14-readers/`), the reading
sheets seen by Claude where that file says so. 1554 and 1573 not yet examined for Tobit.

- **Place in the volume**: after Nehemiah (ends on leaf 554) 1738 prints *ESDRAE LIBER III.* (leaves 554–570), then *TOBIAS.*
  (571–586), then *IVDITHA.* (586–605), then *ESTERA.* (606). So 3 Esdras stands between Nehemiah and Tobit in 1738, where the
  1573 order recorded in decision 55 (from MDZ search, not checked page by page) has 3–4 Esdras after Malachi. Whose arrangement
  1738's is (Castellio's, or the Leipzig editors') is unverified.
- **Title** (leaf 571, seen by reader 01): *TOBIAS.*, then *CAPVT I.* and an italic summary, as the OT books.
- **An unnumbered opening paragraph** in smaller roman with a hanging indent, before the drop capital of 1:1 *MEMENTO*: *Tobæi
  liber, ex Nanathiele … Is igitur Tobæus in hunc modum loquitur.*, the Greek's 1:1–2 turned into a heading in the third
  person. Wikisource omits it.
- **Castellio's statement of his source, inside 13:6**: *(Hactenus ex hebræo. Quæ sequuntur præterea, habentur in Græca lingua
  et partim in Latina.)* (leaf 585, read by reader 08): up to here he translated "from the Hebrew"; what follows exists in Greek
  and partly in Latin. Which Hebrew Tobit he meant (Münster's 1542 or Fagius's text, presumably) is unverified. Wikisource and,
  by reader 08's account, 1750 omit the remark.
- **Verse numbering his own**: 329 verses, chapters 33, 22, 22, 25, 34, 22, 21, 24, 12, 19, 28, 24, 23, 20, matching neither the
  Vulgate (298) nor the Greek (245); Wikisource follows 1738's numbers exactly. Whether 1573 or 1551 number it the same is
  unverified.
- **Notes and marks**: two lettered footnotes (*b)* on Sara's name, *c)* an alternative reading at 5:5–6), many *G.*/*L.* … *H.*
  passages (Greek and Latin additions, as in Esther and Proverbs), two asterisks with no note.
- **Wikisource's other omission**: 7:3 *ex captiuis, qui sunt Niniuæ*, which 1738 and 1750 print.

### Tobit in 1554 and 1573 (phase 2 notes search, 2026-12-09)

From the notes reader (`data/review/tob1-14-phase2/notes.md`). 1554 = MDZ bsb10196330, hOCR of canvases 282–290 (the book) and 835
(the annotations); 1573 = MDZ bsb10141277, hOCR of canvases 329–338; canvases found by the MDZ search API. **No page image seen**:
everything below is from the hOCR, unverified on the page.

- **Castellio's preface, which 1738 omits.** Both print *IN TOBIAM PRAEFATIO interpretis* before the *ARGVMENTVM* and chapter 1 (1554
  canvas 282, 1573 canvas 329): the book exists in Hebrew, Greek and Latin; the Hebrew *nuper editus est*; Jerome says he translated the
  Latin from Chaldee; the story agrees in the three, *sed multis in locis varietas est*; *Nos ex Hebræo sermone, qui nobis visus est verior,
  sumus interpretati*; sentences found in the Greek or Latin *ad rem pertinentes, quæ in Hebræo non extarent*, are marked *G* and *L*;
  where they cohered less (*propter personarum mutationem, aut aliquam aliam causam*), *eas his notis ( ) clausimus*. So the *G.*/*L.* … *H.*
  marks and the long parentheses of 6:19–20, 7:10–14, 8:4–6, 11:16–19 and 12:7–8 are his apparatus, already in 1554. Which Hebrew text
  (the Constantinople Tobit of 1516 as printed by Münster in 1542, or Fagius's of 1542) remains unverified; neither was seen.
- **The marks** stand in 1554 and 1573 as in 1738 where looked at (1573: 1:6 *L. eumque à pueris … docui.H.*, 5:6 *L. iuuenem elegantem … H.*,
  5:7 *G.aut loca illa tenes?*, 4:19 *G.neue im-*, 11:27 *G.L. Tum Achior*; 1554: 1:6 *L.*, 11:27 *G.L.*).
- **The 13:6 remark** in both, as a line of its own after *Amen, Amen.*: 1573 *Hactenus ex Hebræo. Quæ sequuntur præterea, habentur in Græca
  lingua, & partim in Latina.* (canvas 337), 1554 *Hactenus ex Hebreo. Quæ sequuntur preterea,* (canvas 289). 1738 prints it in parentheses
  inside the verse.
- **Verse numbers.** 1573 numbers Tobit's verses, and where looked at as 1738 does (3:6 *Veruntamen*, 3:7 *Eodem die*, 3:8 *Quin*, 3:9 *Hoc
  audito*, 5:6–11, 13:6 *Laudetur*, 13:7 *Is nos*, 14:14 *Vide nate*; canvases 331–338). So 1738's own numbering (decision 90) is at least
  1573's. 1554 prints no verse numbers in Tobit's text (only line numbers in the margin, as its other books).
- **Two annotations** (1554 canvas 835, *IN TOBIAM*, after *IN ESDRAE LIB. III.*; 1573 under the chapters, canvases 331 and 332): *Ex cap. II*
  (1573 lemma 11) *Ubi discessi cubitum apud parietem.) In Hebræo est, Apud trabem. Sed malui Græcum & Latinum sequi, qui non קוב sed קיב
  legerunt.*; *Ex cap. IIII* (1573 lemma 19, margin *Liberalitas in mortuos*) *Atque ita iustorum sepulchra pane uinoque tuo perfundito.)*:
  the true pouring on graves is liberality to the living, *quæ mortuis gratior est, quam si ipsorum sepulchra uino perfunderes*, with Psalm
  51 and eight lines of the *Sibylline Oracles* book 8. **1738 keeps their calls as two asterisks with no note** (2:11, 4:19; taken out in
  phase 1). On 3 Esdras (canvas 835) Castellio adds that he judges that book translated into Greek from a lost Hebrew.
- **1738's two footnotes are Castellio's margins**: 3:7 *a Sara, princeps: Zara, aduersaria.* (call *a* at *Saram*; 1573 canvas 331, 1554
  canvas 284) and 5:7 *a L. & vnde nobis ades, bone iuuenis? inquit: Cui ille: ex Israelitis.* (call before *Et angelus*; 1573 canvas 333,
  1554 canvas 285), the Vulgate's wording of the greeting. 1573's margins also carry cross-references (1:3 *3.Reg.12.25*, 1:4 *Exod. 22.29*,
  *Deut. 12.6*) and summary words (3:7 *Sara Raguelis filia, cuius septem viri sunt ab Asmodeo necati*), which 1738 drops.
- **Achiacharus's three names** are in both: *Aquicar* in the Hebrew part (1:31–32, 2:13; 1554 canvas 283, 1573 canvas 330), *Achior* at 11:27
  (the Vulgate's; 1554 canvas 289, 1573 canvas 336), *Achiacharus* at 14:14 (the Greek's; 1554 canvas 290, 1573 canvas 338).
- **Place in the volume: after 3 Esdras, in 1554 and 1573 as in 1738.** In both the preface follows directly on the end of a book whose
  running head is *LIBER III.* (1573 canvas 329, verses numbered to 56: *Ita discesserunt omnes ad epulandum & lætandum … quam conuocati
  didicerant*, the last verse of 3 Esdras 9; 1554 canvases 281–282, head *LIBER III.*, the same words). 1554's annotations have *IN ESDRAE
  LIB. III.* then *IN TOBIAM* (canvas 835). So the order Nehemiah, 3 Esdras, Tobit, Judith is 1554's and 1573's, not the Leipzig editors';
  the 1573 order in the "What the 1573 edition says about itself" section below (3–4 Esdras after Malachi, from the search API) is wrong at
  least for 3 Esdras (what stands at canvases 645–660 not looked at). 1573 Tobit fills canvases 329–338, then Judith (*Achioris consilium*
  in its summary, canvas 338); 1554 Tobit canvases 282–290.

### Judith in 1738 (phase 1, 2026-12-11)

Read on the page by ten readers (`data/review/jdt1-16-transcription.md`, `jdt1-16-readers/`).

- **Place and title.** Leaves 586–605, after Tobit (which ends on 586) and before Esther's Greek additions (*ESTERA*, from 606).
  Title *IVDITHA.*; *CAPVT I.*–*XVI.* (*IIII.* and *XIIII.* so printed), each with an italic summary; signatures *Kk 2*–*Ll 3*.
  1573 puts Judith after Tobit too (from canvas 338, per the Tobit section above; not read).
- **Numbering.** 1738's own, 344 verses (15, 16, 13, 16, 24, 24, 30, 35, 16, 23, 20, 20, 21, 23, 21, 27), neither the Vulgate's
  (346) nor the Greek's (339); Wikisource's Judith numbers as 1738 does. No numeral is printed at 8:8 or 9:4. 1750's and 1573's
  numbering not checked.
- **Castellio's marks.** *L.* … *G.* throughout (240 marks, no *H.*): his text follows the Greek, with passages from the Latin
  (the Vulgate) marked *L.* and the return to the Greek *G.*; 16:27 opens with *L.* and is not closed. Whether 1554/1573 print the
  same marks: not checked (phase 2).
- **Footnotes.** Six lettered notes (*a*–*d* on 593–595, *a*–*b* on 603–605): the Vulgate's and the Greek's numbers at 7:2
  (*L. viginti. G. viginti duo.*), a remark on *Ammonitæ* at 7:17, the Vulgate's genealogy at 8:1, the Vulgate's *mures* at 14:15
  (printed *muros*), *scilicet propter cædem* at 16:19. Whether they are Castellio's margins (as 3 Esdras's two were) or the
  Leipzig editors': not checked.
- **The song** of chapter 16 is printed as prose.

### Judith in 1554 and 1573 (phase 2 notes search, 2026-12-11)

From the notes reader (`data/review/jdt1-16-phase2/notes.md` §D). 1554 = MDZ bsb10196330, hOCR of canvases 7, 290–300, 835–836; 1573 =
MDZ bsb10141277, hOCR of canvases 16, 338–348; canvases found by the search API (*Iuditha*, *Olofernes*, *Achior*). **No page image
seen**: everything below is from the OCR.

- **Castellio's word on Judith.** The *Ad lectores admonitio* (1554 canvas 7, 1573 canvas 16) names Judith first among the books not
  extant in Hebrew and so translated from the Greek (*exceptis Iuditha, Sapientia, Ecclesiastico, tertio Esdræ …*), and after the rule
  for the *G.*/*L.*/*H.* marks adds *Atque idem fecimus in libris de Græco translatis, si quid in Latino amplius inuenimus*: the rule for
  Judith's *L.* … *G.* (the Latin's additions inside the Greek). Judith has no preface of its own in either edition.
- **The same marks.** 1573 prints *L.* … *G.* at 1:4, 1:6, 1:8, 1:9, 7:2, 14:13, 16:12 and opens 16:27 with *L.*, as 1738; 1554 at 1:6,
  7:2, 8:4 (where looked at). Not compared mark by mark.
- **1738's six footnotes are Castellio's margins**: 7:2 *a L. viginti.* / *b G. viginti duo.* (1573 canvas 341, the calls at
  *quinquaginta* and *duodecim*; 1554 canvas 294), 7:17 *Ammonitæ legitur, sed ij in valle castra posuisse dicuntur* (1573 canvas 342,
  1554 canvas 294: so *Moabitæ* in his 7:17, against the Greek's sons of Ammon, is his own change), 8:1 *L. Achitobum …* (1573 canvas
  342, 1554 canvas 295), 14:15 *L. mures ex suis cauernis egressos* (1573 canvas 347, 1554 canvas 299: *mures*; 1738's *muros* is a
  Leipzig misprint), 16:19 *scilicet propter cædem* (1573 canvas 348, 1554 canvas 300). This answers the 1738 section's "not checked".
  The 7:2 margin's *G. viginti duo* (22,000 horse) matches the Vulgate, not Brenton's Greek (12,000); his 150,000 foot is in neither
  (the Vulgate 120,000, Brenton 170,000). Which Greek he used: not identified.
- **No annotations on Judith.** 1554's annotations run *IN TOBIAM*, then *IN IOBVM* (canvas 835); 1573 prints no *ANNOTATIO* in Judith.
- **Place and apparatus.** 1554: *IVDITHA.* and *CAPVT I.* follow Tobit's last words in the same column (canvas 290), with no argument and
  no chapter summary at chapter 1. 1573: Judith follows Tobit on canvas 338 (as 1738), with an *ARGVMENTVM IN IVDITHAM* (which 1738 does
  not print), a summary under each *CAPVT* (1738's italic summaries), and margin summaries (*Nabuchodonosor Arphaxadum vincit*) that 1738
  drops; Esther (*ESTERA*) follows on canvas 348.
- **Verse numbers.** 1573's are 1738's where looked at (1:2–15, 2:3–5, 7:2–3, 7:15–17, 8:2–4, 14:14–16, 16:7–19, 16:27).
- **Names.** *Chabris Gothonielis* (6:17) is in 1573 (canvas 341) and 1554 (canvas 293): Castellio's form of the Greek *Γοθονιήλ*.

### Wisdom in 1554 and 1573 (phase 2 notes search, 2026-12-12)

From the notes reader (`data/review/wis1-19-phase2/notes.md` §A, §D). 1554 = MDZ bsb10196330, hOCR of canvases 385–397 and 833–848
(the annotations); 1573 = MDZ bsb10141277, hOCR of canvases 446–457 and 948; canvases found by the search API (*conciliatio*,
*calycibus*, *Cainus*). **No page image seen**: everything below is from the OCR.

- **Castellio's word on Wisdom.** The *Ad lectores admonitio* (1554 canvas 7, 1573 canvas 16; quoted in the Judith section above)
  names *Sapientia* among the books not extant in Hebrew and so translated from the Greek, with the Latin's additions marked *L.* …
  *G.* Wisdom has no preface of its own in either edition.
- **Place.** 1554: *SOLOMONIS SAPIENTIA.* and *CAPVT I.* follow the Song of Songs (canvas 388; Wisdom to 396), Ecclesiasticus after it
  (396). 1573: the same order (Song of Songs to 447, Wisdom 448–457, Ecclesiasticus from 457), as 1738.
- **The same marks.** Both print *L.* … *G.* in all eleven places 1738 has them (1:15, 2:8, 5:14, 5:17, 5:24–6:1, 8:13, 11:4, 11:6,
  17:1 twice, 17:6; 1554 canvases 388–395, 1573 canvases 448–455). Two of the marked readings are not in the Clementine Vulgate: 1:15
  *iniustitia autem, mortis est conciliatio* and 17:6 *quæ L. non G. cernebantur* (the Greek and the Clementine: *what was seen* was
  worse). Which Latin text he read for Wisdom: not identified (no pre-Clementine Vulgate read; two web searches found nothing).
- **1738's 44 footnotes are Castellio's margins**: found in 1573's margins in the same words (*a Deus potens*, *a vide Ecclesiastici 16.*,
  *Impiorum conditio*, *a quoniam metuit Adamus Deum …*, *b Cainus*, *a Leuius peccant qui Dei opera …*, *a artem nauigandi*, *d Manna
  …*, *a magi qui se prudentes iactabant*, *a pascales agnos*, *b Sodomi[tæ]*, *Loti* …; canvases 448–457), and the first five in 1554
  (canvas 388). 1738 letters some of 1573's unlettered margin summaries and reletters at least one (*Vide Ecclésiastici 16,4*, *a* in
  1573, *b* in 1738). Not compared note by note.
- **No annotations on Wisdom.** 1554's annotations pass from *IN ECCLESIASTEM* to *IN ECCLESIASTICVM* and *IN ESAIAM* (canvas 842), with
  nothing on the Song of Songs or Wisdom; 1573 prints no *ANNOTATIO* in Wisdom.
- **Apparatus.** 1554: no argument and no chapter summary at chapter 1 (canvas 388). 1573: *IN SOLOMONIS SAPIENTIAM Argumentum.* (canvas
  448; 1738 does not print it), a summary under each *CAPVT* (*Iouæ iustitia quærenda. Obtrectatio vitanda, & mors.*), and margin
  cross-references (*3. Reg. 3.3*, *Esa. 56.1*, *Eccles. 17.3*, *Heb. 1. 3.* at 7:26) and summary words (*Noa*, *Iosephus*, *Nauigatio*,
  *Simulacrorum origo*) that 1738 drops. 1554 has cross-references too (*Mat. 27* at 2:17, canvas 388).
- **Errata.** 1573's list (canvas 948) has one Wisdom entry: *Sap. XVII. 18. murmur aquæ, pro murmura, que*; 1554 (canvas 395) and 1738
  read *murmur aquæ*.
- **Verse numbers and the chapter seam.** 1573's are 1738's where looked at (1:9–16, 2:5–9, 2:23, 4:3–4, 5:14–15, 6:2, 6:10, 7:24–30,
  8:13–17, 11:4, 17:6–7); 1573 too ends chapter 7 with the Vulgate's and the Greek's 8:1 (*quin ea ab extremo ad extremum valentior
  pertingat*, its 7:30; canvas 451).
- **19:2 *eosdem*** (final audit, 2026-12-18; page image seen): 1554 prints *& ſtudiosè deduxiſſent, eoſdem pœnitentes perſequerent.* (canvas 395); 1738 *eodem pœni-/tentes persequerentur.* (leaf 771, column 1, line 61), a dropped *s*, corrected in the edited text to *eōsdem*. Wikisource also reads *eosdem*. 1554's *persequerent* against 1738's *persequerentur* not looked into.

### Sirach in 1738 (phase 1 transcription, 2026-12-13)

From the sixteen readers of 1738's leaves 772–818 (`data/review/sir1-51-readers/`, `data/review/sir1-51-transcription.md`), read on
the page images (archive.org); 1750's pages (its margin numbers) seen where 1738's gutter hides them. 1554 and 1573 not yet examined.

- **Title and place.** 772, after Wisdom's end and an ornament: *ECCLESIASTICVS, / SIVE / SAPIENTIA IOSVAE / SIRACHI FILII.* in three
  sizes; ends on 818 with 51:32, the last footnotes and a woodcut tailpiece; no FINIS or colophon; Isaiah (*VATES.*) on 819.
- **Castellio's notice** below the title: *Quæ sunt inclusa his duabus notis (.) non in omnibus exstant græcis exemplaribus. Neque
  tamen id vbique notauimus, præsertim vbi eadem latine exstant.* His parentheses mark what is not in all Greek copies (62 in the
  book), alongside his *L.* … *G.* marks (passages from the Latin; one *H.*, at 3:5).
- **The translator's preface** (*INTERPRETIS GRAECI PRAEFATIO.*) printed as text, numbered 1–9 in the margin; the Vulgate and the
  Greek fold it into 1:1.
- **Headings inside the text**: *Sapientiæ laudatio.* above 24:1 (the Greek's *Σοφίας αἶνος*) and *Iosuæ Sirachi filii precatio.*
  above 51:1. Each chapter has an italic summary under *CAPVT* (not text, decision 67).
- **Numbering**: neither the Vulgate's nor the Greek's (1,559 verses; Vulgate 1,592, Brenton 1,392); the Vulgate's order of
  chapters; 1750's margin numbers agree with 1738's wherever both are seen.
- **144 footnotes**, glosses, Latin and Hebrew readings and cross-references; at 45:31 (*i)*) Castellio says he put the passage
  together from the Greek and the Latin because the text is badly corrupted. 1750 prints none of them. They are Castellio's
  margins, found in 1573 and 1554 (next section).
- **1750** follows 1738 line for line on the pages compared, in its own spelling (*Israëlitis*, *ae*), without the footnotes and
  without 48:17's indent.

### The Letter of Jeremiah and Baruch in 1738 (phase 1 transcription, 2026-12-13)

Read on the page by three readers (`data/review/bar-epjer-readers/`, `data/review/epjer1-bar1-5-transcription.md`).

- **Place and order.** After Lamentations (which ends on leaf 937), 1738 prints the Letter as a book of its own, its running
  head *IEREMIAE EPISTOLA.*, on leaves 938–940, then *BARVCHVS.* (940–945); Ezekiel begins on 945 below Baruch's end, after a
  band of type ornaments, with no FINIS. The Vulgate and the KJV make the Letter Baruch 6, after Baruch; 1738 puts it first.
  1554's and 1573's order not yet checked (decision 55's page-by-page check, M7).
- **The Letter's heading.** No *CAPVT*: an italic *G. L.* on a line of its own, then the title *Exemplum Epistolæ, quam
  Ieremias ad abducendos Babylonem a Babyloniæ rege captiuos misit, vt eis exponeret, quæ a Deo in mandatis habebat.*, an
  italic summary, and the text from a drop capital *PROPTER*. 1750 sets the *G. L.* the same way (reader 01). Unverified
  what it means; one more *L.* … *G.* pair inside the text (verse 33, *sunt L. istorum numina G. lignea*).
- **Numbering.** 1738's own margin numbers (1750's the same where checked): the Letter **1–58** in one run (the Vulgate's
  Baruch 6 has 72 verses, the KJV 73); Baruch **20, 35, 36, 36, 9** verses (the Vulgate 22, 35, 38, 37, 9; chapter 1 agrees
  with the Vulgate to 1:15).
- **Footnotes.** Lettered, at the foot: the Letter's *a) tectorio.*, *c) sæculum vocat decem annos.*, *d) simulacrorum.*;
  Baruch's b)–o) (b) *Latinus legit, Sadei.* at 1:1, naming the Latin's reading of a name), 943's first printed *ff)*. Not yet
  checked against 1554 or 1573. No marks in Baruch.

### The Letter of Jeremiah and Baruch in 1554 and 1573 (phase 2 notes search, 2026-12-14)

From the notes reader (`data/review/epjer-bar-phase2/notes.md` §A, §E, §F). 1554 = MDZ bsb10196330, hOCR of canvases 7 and 480–488;
1573 = MDZ bsb10141277, hOCR of canvases 16 and 553–562; found by the search API (*furfuribus*, *marmorato*, *BARVCHVS*, *enectorum*,
*comparuit*). **Page images seen**: 1554 canvases 483 (the Letter's head) and 484 (Baruch's head), 1573 canvases 557 (the Letter's head)
and 558 (Baruch's head), 1738 leaf 940; everything else from the OCR (unverified on the page).

- **Place and order** (answers the 1738 section's "not yet checked"): both print **the Letter, then Baruch, after Lamentations and before
  Ezekiel**, not among the Apocrypha, the order 1738 keeps. 1554: the Letter follows Lamentations' end in the same column (canvas 483),
  with no *CAPVT*, under the running head *IEREMIAS.* (483–484); *BARVCHVS*, *CAPVT I.* on 484, running head *BARVCHVS.* 485–486;
  Ezekiel from 487. 1573: the Letter on 557–558 (running head *IEREMIAS*, pp. 1069–1070), Baruch 558–561, Ezekiel beginning on 561.
- **Castellio's word**: the *Ad lectores admonitio* (1573 canvas 16, 1554 canvas 7) lists *epistola Ieremiæ, Barucho* among the books
  not extant in Hebrew and so translated from the Greek, and gives the rule for *G.*, *L.*, *G.L.* … *H.* and for the Latin's additions
  in books from the Greek (quoted in `notes.md` §A).
- **Title and *G. L.***: both print *G.L. EXEMPLVM EPISTOLAE, quam Ieremias ad abducendos Babylonem à Babyloniæ rege captiuos misit, vt
  eis exponeret quæ à Deo in mandatis habebat.* (images), as 1738, the mark marking the whole Letter as in Greek and Latin, not Hebrew
  (as 3 Esdras's *G. L.*). **Baruch** has a *G.L.* too, at 1:1: 1554 beside *CAPVT I.*, 1573 in the margin by verse 1 (images); **1738
  omits it** (leaf 940, image; 1750's OCR shows none). The one *L.* … *G.* inside the Letter (33) is in both (hOCR).
- **Numbering**: the Letter has no chapter in either; 1573 numbers it 1–58 as 1738, and Baruch's five chapters as 1738 where seen
  (to 20, 35, 36, 36, 9); 1554 prints no verse numbers.
- **Apparatus in 1573**: *IN EPISTOLÆ EXEMPLVM Argumentum.* (*Peccatorum cumulus. …*; 1738 prints it as the Letter's italic summary,
  not compared word by word) and *IN TOTVM BARVCHVM Argumentum.* (*Coactum argentum pro templo Iouæ. …*; not in 1738), a summary under
  each *CAPVT*, margin cross-references (*Esaie 44.9*, *Sap. 13.2*, *Esa. 46.6*; *Infra 2.6*, *Dan. 9.5*, *Deut. 28.15*, *Leuit. 26.14*,
  *Infra 5.6*) that 1738 drops. No annotation on either book found.
- **1738's footnotes are Castellio's margins** (answers the 1738 section's "not yet checked"): the Letter's *c)* *sæculum vocat decem
  annos* (1554 canvas 483, image; 1573 557), *d)* *simulacrorum*, *a)* *tectorio*; Baruch's *b)* *Latinus legit, Sadei* (both, images),
  *c)*, *d)*, *ff)* *calamitosorum, et pæne exstinctorum* (1554 486, 1573 559), *g)*, *i)*, *k)*, *l)*, *o)*. 1573 reletters by page.
- **Readings**: the Letter 7 *Meus enim genius uobis adest* in 1554 (canvas 483, hOCR), *angelus* in 1573 and 1738: another *genius*
  revised after 1554 (see 1 Chronicles 21 above). The Letter 52 *nec ut luna lucent* (the sun's clause absent) in both: Castellio's. Baruch 3:3
  *preces enectorum* (the Greek and Vulgate "the dead") and 3:36 *quæ deinceps comparuit in terris* (feminine, against the Vulgate's
  *visus est*) in both.

### 1 Maccabees in 1738 (phase 1 transcription, 2026-12-16)

From the sixteen readers of 1738's leaves 1096–1129 (`data/review/1macc1-16-readers/`, `data/review/1macc1-16-transcription.md`),
read on the page images (archive.org); 1750's margin numbers and letters seen where 1738's gutter or the image's edge cuts them.
1554 and 1573: the next section.

- **Place and title.** 1096, below 4 Esdras's last ten lines and a woodcut ornament: *MACHABAEORVM* (large capitals, no point) over
  *LIBER I.*; then *CAPVT I.* and its italic summary. The book ends on 1129, col. 1 line 3, *est.* (16:24): no FINIS, no rule, a
  blank about two lines deep, a page-wide woodcut ornament (foliage and a basket of flowers), then *MACHABAEORVM / LIBER II.*
  Seen by Claude (1096) and reader 16 (1129).
- **Numbering**: the Vulgate's in 13 of 16 chapters, often divided otherwise inside: 928 verses (Clementine 929, Brenton 924):
  chapter 1 has 64 (the Greek's count, though 1738's 1:31–64 are the Greek's 1:30–63, the Greek's 1:64 not printed), 5 has 69 and 11
  has 75 (the Vulgate's 68 and 74, one verse split); 12 and 13 have the Vulgate's 54 (Brenton 53). Its margin skips 11:59 and 10:24
  (placed by the sequence and 1750). 1750's margin numbers agree with 1738's wherever both are seen.
- **No *G.*/*L.*/*H.* marks** (unlike Tobit, Judith, Wisdom and Sirach); 14 parentheses.
- **Eleven footnotes**, lettered in series by gathering: 1:20 *l)*, 3:50 *a)*, 7:1 *b)*, 7:8 *c)*, 8:5 *d)*, 8:8 *e)*, 9:15 *f)*,
  9:37 *g)*, 10:30 *a)*, 12:50 *b)*, 13:54 *c)*. Six cite Josephus (7:1 *b) videlicet Tripolim, vt est apud Iosephum.*; 7:8
  *c) Mesopotamiæ, vt scribit Iosephus.*; 9:15 *f) Aram vocat Iosephus.* on *Azotum*; 9:37 *g) Latinus habet Medaba, Iosephus
  Gadaba.*; 10:30 *a) Hoc verbum ex Iosepho adiecimus.*, a word added from Josephus; 13:54 *c)* on Hyrcanus). **8:8 is
  Castellio's own correction**: his text has *et Lycaoniam, Myliada, Lydiam … Eumeni regi tribuissent* where the Vulgate has
  *regionem Indorum, et Medos, et Lydos*, and his note *e)* says why: *Et in Græco, et in Latino legitur, Indiam et Mediam: sed est
  locus alioqui corruptus, et hoc quum omnes, tum Liuii refellit historia.* 1750 prints no footnotes. The notes and the 8:8
  reading are Castellio's, in 1554 and 1573: see the next section.
- **Paragraphs**: each chapter's drop capital and eleven indents (1:12, 11:44, 11:52, 11:57, 12:28, 12:35, 13:27, 13:43, 13:49,
  14:4, 15:37), most of them after a short line; 1750 runs several of them on (11:44–57, 15:37).
- **1750** sets 1 Maccabees nearly line for line with 1738, margin numbers included, in its own spelling; a few small differences
  in wording (6:30 adds *et* before *ad pugnandum*; 8:23 *ab eis* for 1738's *ab ei*; 15:10 *ad eum* for 1738's *ad cum*).

### 1 Maccabees in 1554 and 1573 (phase 2 notes search, 2026-12-16)

From the notes reader (`data/review/1macc1-16-phase2/notes.md`). 1554 = MDZ bsb10196330, hOCR of canvases 5, 7, 10, 566–600 and
860–870; 1573 = MDZ bsb10141277, hOCR of canvases 16, 22 and 662–689; both through the search API. **No page image seen**: everything
from 1554 and 1573 is from the hOCR, unverified on the page.

- **The source, in his words.** The *Ad lectores admonitio* (1554 canvas 7, 1573 canvas 16, the same text) lists the Maccabees among
  the books *quæ cum in Hebræo non extent, de Græco transtulimus* (with Judith, Wisdom, Ecclesiasticus, 3 Esdras, the Letter, Baruch
  and parts of Esther and Daniel). No *G.*, *L.* or *H.* mark anywhere in the book, in either edition.
- **The history from Josephus around it.** The same *Admonitio*: the biblical history is *mutila*, having nothing *ab Esdræ temporibus
  usque ad Machabæos, itemque à Machabæis usque ad CHRISTVM*, so he supplied it from Josephus, *Neque verò id feci, quò supplementum hoc
  pro sacris literis habeatur*, but for those who want to know those times, when the Jewish state changed greatly and came under Rome;
  *Quòd si cui tamen displicebit hoc supplementum, licebit non legere*. He shortened Josephus where long or off the sacred history, and
  drew at places on the *Jewish War* where it is clearer than the *Antiquities*. 1554's title page says it too (canvas 5: *adiecit ex
  Flauio Iosepho historiæ supplementum ab Esdræ temporibus usq; ad Machabæos, itemq; à Machabæis usq; ad CHRISTVM*).
- **Place.** In both editions: Malachi; 4 Esdras; the first part, *HISTORIAE CONTINVATIO EX IOSEPHO. EX FLAVII IOSEPHI LIBRO
  IVDAICARVM ANTIQVITATVM Vndecimo: CAPVT VII.* (Bagoses; 1554 canvases 568–575, 1573 661–669), ending with Antiochus Epiphanes turned
  out of Egypt by the Romans; then on the same page 1 Maccabees, headed **1554 *MACHABAEORVM / LIBER PRIMVS.*** (canvas 575, to about
  596) and **1573 *MACHABAEORVM / LIBER I.*** (canvas 669, to 688); 2 Maccabees; the second part of the history (running heads
  *HISTORIAE CONTINVATIO*, 1554 canvases 608–648, 1573 704–742, by the search API, not read); then, in 1573, the New Testament (747).
  **1738 prints neither part**: 1 Maccabees follows directly under 4 Esdras's last lines (leaf 1096), and neither 1738's nor 1750's
  OCR has *CONTINVATIO* or *Bagoses*.
- **1573's *IN I. LIB. MACHABAEORVM Argumentum*** (canvas 669: *Magnus Alexander. Antiochus Hierosolymæ vastator. Mattathiæ pietas
  constans, obitusque. …*) and an italic summary under each chapter; 1738 keeps the summaries, not the *Argumentum*. 1554's not seen.
- **No annotations** on the book: 1554's annotations go from *IN ESDRAE LIB. IIII.* to *IN SAPIENTIAM* (canvas 864); 1573 has no
  *ANNOTATIO* block in 669–688.
- **1738's eleven footnotes are all Castellio's margins**, each at the same word in 1554 and 1573, lettered by page: 1:20 *videlicet
  regni Græcorum* (1554 576, 1573 669); 3:50 *scilicet Nazaræis* (578, 672); 7:1 *videlicet Tripolim, vt est apud Iosephum* (582,
  676); 7:8 *Mesopotamiæ, vt scribit Iosephus* (582, 676); 8:5 *Macedonum* (583, 677); 8:8 *Et in Græco, & in Latino legitur …*
  (583, 677); 9:15 *Aram vocat Iosephus* (584, 678); 9:37 *Latinus habet Medaba, Iosephus Gadaba* (585, 679); 10:30 *Hoc verbum ex
  Iosepho adiecimus* (586, 680), the call standing before ***transiordaninæ***, so that is the word he added (the Greek and the Vulgate:
  the three districts added from Samaria and Galilee; his own 10:38 and 11:34 keep them *ex Samaria*); 12:50 *hoc est audiuissent, nec
  enim erat adhuc mortuus Ionathan* (590, 684); 13:54 *hic etiam Hyrcanus dictus est, autore Iosepho* (591, 685). **One more Josephus
  margin 1738 does not print**: 9:62, by *Bethbasim*, *Bethalaga vocat Iosephus* (1573 679; 1554 585, in pieces). The other margins are
  side-heads (*Alexander Magnus*, *Antiochus Epiphanes Aegyptum depopulatur*, …) and cross-references (1573 671: *Eccl. 45.28*,
  *Iosue 1.1*, *Dan. 3.16* in Mattathias's speech); 1738 drops them.
- **Readings that are his, not 1738's**: 8:8 *Lycaoniam, Myliada, Lydiam* for India and Media (1554 583, 1573 677; 1750 the same).
  Livy 38.39 (The Latin Library's text, seen) lists among Eumenes' gains *Lycaoniam et Milyada et Lydiam*: Castellio's three, *Myliada*
  being Livy's *Milyada* with two letters transposed, in all his printings. Also his: chapter 1's end without the Greek's and the
  Vulgate's *And there was very great wrath upon Israel* (1554 576, 1573 670: *atque ita interierunt*, then chapter 2); 2:65 *Ecce
  Simeon frater vester* (1554 577, 1573 671); 4:15 *Assaremotha* (1573 673); 14:28 *Hierosolymis frequenti … concilio* for *Asaramel*
  (1554 591, 1573 686).
- **Verse numbers**: **1573** numbers the verses as 1738 where looked at (1:12–25, 1:62–64, 8:3–11, 9:34–39, 12:48–52, 13:52–54, 14:28),
  except that it begins 3:50 at *Quid his faciemus?* (canvas 672), where 1738's read lines begin it at *conquerebantur*. **1554** has none,
  only marginal line counts.
- **1:7, 4:10, 9:36 (final audit, 2026-12-19).** 1:7: 1573 (canvas 669, **image seen**) prints *aſſectatores ſuos*, the doubled
  long s without a crossbar; 1554's hOCR has *aſſectatores* (canvas 575); 1738's read lines have *adfectatores* (leaf 1096; the page not
  re-read); the edited text takes *adsectātōrēs*. 4:10 *memores eſte* (1573 canvas 673) and 9:36 *Medaba ingreſsi* (canvas 679), hOCR
  only, are Castellio's, as 1738, against the Greek; kept (`data/review/1macc-audit.md`).

### Susanna and Bel in 1554, 1573 and 1738 (phase 2 notes search, 2026-12-14)

From the notes reader (`data/review/sus-bel-phase2/notes.md` §A, §C, §D, §F). The edition holds them as books of their own (decision
116). 1554 = MDZ bsb10196330, hOCR of canvases 7, 10 and 525–530; 1573 = MDZ bsb10141277, hOCR of canvases 16, 22 and 611–615; found by
the search API (*Susanna*, *Ioacimus*, *Habacucus*, *consentio*). **Page images seen**: 1554 canvases 527 (Susanna's head), 528 (Bel's
head), 529 (Hosea's head); 1573 canvases 612 (Susanna's head), 613 (Susanna 46 and its margin; Bel's head), 614 (Hosea's head); 1738
leaves 1017 (foot) and 1018 (head). Everything else from the OCR (unverified on the page).

- **Place**: all three print Susanna and Bel **inside Daniel**, as *CAPVT XIII.* and *CAPVT XIIII.*, under the running head *DANIEL*
  (1738 *DANIEL. Cap. 13*), after Daniel 12 and before Hosea, with no title of their own; the lists of books (1573 canvas 22, 1554 canvas
  10, hOCR) name *Daniel*, then *Osea*, and neither story. 1554 pp. 1040–1043 (canvases 527–529); 1573 pp. 1179–1183 (canvases 612–614;
  Bel ends on 614 under the running head *OSEA*).
- **The marks**: *G. L.* on a line of its own above Susanna's first verse in all three (images); no mark at Bel in 1554 or 1573 (images);
  the return, *H.*, at Hosea 1:1 in 1554 (*CAPVT I. H.*, canvas 529, image) and 1573 (*H. 1* in the margin, canvas 614, image), **not in
  1738** (read lines leaf 1021). So one *G. L.* covers both stories, Daniel's chapters 13–14, to the Hebrew's return. The *admonitio*
  (1554 canvas 7, 1573 canvas 16) lists *parte Esteræ & Danielis* among what is not extant in Hebrew and so translated from the Greek.
  The text is Theodotion's (`data/review/sus-bel-phase2/maps.md`).
- **Summaries**: 1573 one under each *CAPVT* (*Ioacimus Babylonis incola Susannæ vir. …*; *Astyagis mors. Cyri regnum. …*), 1738 the same
  for Susanna (leaves 1017–1018, image; Bel's not looked at); 1554 none (images).
- **Margins**: 1573 *De Susanna narratio.* (image), *De Belo narratio.* (image), *De dracone Babylonico.* beside Bel 22 (hOCR), the
  cross-references *Exod. 23* (by Susanna 53) and *Deut. 19.19* (62) (hOCR), and the gloss *a in huius necem non consentio.* at Susanna 46
  (image); 1554 *De Susanna narratio* (image), *De Belo narratio*, a part of *De dracone Babylonico* and the 46 gloss (hOCR). **1738 keeps
  only the gloss**, as its footnote *a)* (leaf 1019): Castellio's margin.
- **Numbering**: 1573 numbers Susanna 1–64 as 1738, but with 3 at *bonisque ortam parentibus* (image; 1738's read lines at *et ab
  iisdem*, the margin numeral fitting either), 9 at *vt neque in cœlum* and 32 at *(erat enim velata)* (hOCR); Bel 1–40, its 40 *Deinde eum
  attraxit* inside 1738's 39 (hOCR). 1554 prints no verse numbers.
- **Readings**: Bel 32, 34, 37 *Domini Genius*, *genius*, *Dei genius* in 1554 (canvas 529, hOCR), *angelus* in 1573 and 1738: another
  *genius* revised after 1554, as the Letter 7. Susanna 45 *excitauit animum* (the Greek and Vulgate "the holy spirit") and the trees
  *lentiscus* and *ilex* (54, 58) in all three.
- **No annotation** on either story found in 1573 (canvases 612–614); 1554's *IN DANIELEM* (see "Daniel in 1554 and 1573" below) has
  lemmas in chapters 3–5 only.

### Ecclesiasticus in 1554 and 1573 (phase 2 notes search, 2026-12-13)

From the notes reader (`data/review/sir1-51-phase2/notes.md` §A, §C–§E). 1554 = MDZ bsb10196330, hOCR of canvases 396–425 and 840–846
(the annotations); 1573 = MDZ bsb10141277, hOCR of canvases 457–487; canvases found by the search API (*concinnaui*, *duabus notis*,
*exemplaribus*, *intelligo*). **Page images seen** for 29:15 (1554 canvas 410, 1573 canvas 473, 1738 leaf 799), 17:30 (1573 canvas
466, 1738 leaf 787), 38:37–38 (1554 canvas 414, 1573 canvas 477) and 50:31–32 (1554 canvas 420); everything else from the OCR
(unverified on the page).

- **Castellio's word on the book.** The *Ad lectores admonitio* names *Ecclesiastico* among the books not extant in Hebrew and so
  translated from the Greek, the Latin's additions marked *L.* … *G.* (quoted in the Judith section above).
- **The notice on brackets**, under the title in both, as in 1738: *Quæ sunt inclusa his duabus notis … non in omnibus extant Græcis
  exemplaribus. Neque tamen id ubique notauimus, præsertim ubi eadem Latinè extant.* 1554 (canvas 396) prints the sign as *[ ]* and sets
  square brackets in the text (*[ Domini me-/tus … arcet ]*, *[ Sexto loco mentem … ]*, canvases 397–404); 1573 (canvas 457) as *( . )*
  and sets a parenthesis with a point (*( . Sexto loco …. )*, canvases 458–466), keeping the plain parenthesis for an aside (463 *A
  malefico ( fabricatur enim mala ) caueto*). 1738 sets both kinds as plain parentheses, so the two cannot be told apart from it. The
  bracketed passages are the longer Greek text's (e.g. 1:26, 17:5, 26:23–31, 50:31–32), and 24:41 *sapientia* (from the Latin).
- **The same marks.** *L.* … *G.* in both where looked at (1:2–10, 17:29–30, 24:41, 29:15). At 3:5 both print *G.* (1554 canvas 397,
  1573 canvas 458): 1738's one *H.* is a misprint.
- **1738's footnotes are Castellio's margins**: found in 1573 (10:9 *id transposuimus*, 10:10 *locum puto deprauatum*, 13:5, 13:11 *Hanc
  sententiam non intelligo*, 45:31 *… ex Græco simul & Latino concinnaui, vel potui … deprauata*; canvases 462, 464, 481) and in 1554
  (10:9, canvas 400). 1738 reletters them by leaf. Not compared note by note.
- **One annotation**, on 15:8 (*At veraces per eam tantum consequuntur*): his conjecture that the Latin's *inuenientur* renders
  *εὑρεθήσονται*, "to attain", as Hebrew *מצא*, Phil. 3. 1554 among the annotations (*IN ECCLESIASTICVM. EX CAP. XV.*, canvas 842,
  between Ecclesiastes and Isaiah); 1573 as an *ANNOTATIO* under the text (canvas 465), the only one in the book. 1738 keeps its
  asterisk at 15:8 and drops the annotation.
- **Place and apparatus.** 1554: after Wisdom's end in the same column (canvas 396), title, notice, *Interpretis Græci Præfatio* (run
  on, unnumbered), chapter 51 from canvas 420; no argument, no chapter summaries seen. 1573: canvases 457–484, Isaiah from 485; *IN
  ECCLESIASTICVM Argumentum.* (*Sapientia unde. In parentes pietas …*; 1738 does not print it), the preface numbered 2–9, a summary
  under each *CAPVT* (1738 keeps them as italic summaries; not compared), margin cross-references (*3 Reg. 3.12*, *Iacobi 1.5*,
  *Rom. 11.34*, *Num. 25.13*, *1. Mach. 2.54*) that 1738 drops.
- **Readings.** 29:15 *aſſeret* (both, images), which 1738 prints *adſeret* (image; the read lines had *adferet*). 17:30 *atqui hæc
  quoque deficit, nedum ut nequiter cogitans caro & sanguis L. non refellatur* (1573 image, 1554 hOCR); 1738 moves *deficit* after
  *cogitans* (image), a later printer's change. 38:37–38: 1554 (image) has two brackets, *[uerùm nec sententiam rogantur in
  consultatione populi,]* and *[nec pro tribunalibus sedent,]*; 1573 (image) opens *( verùm* and prints *populi,.*; 1738 runs one
  parenthesis from *verum* to *sedent*. 50:28 *montis Samariæ* in 1573 (canvas 484), as 1738 (1750 *montibus*).
- **The ending.** 50:31–32 in both: the bracket closes after *Prædicetur Deus in perpetuum.*, and *Etiam atque etiam.* stands centred on
  a line of its own (1554 canvas 420, image; 1573 canvas 484, hOCR): Castellio's rendering of the longer Greek's *Amen, amen* (the KJV
  1611's *who giueth wisedome to the godly: blessed be the Lord for euer. Amen. Amen.*, seen in freely-given.org's parallel). 1738 runs
  it on in lower case.
- **Verse numbers**: 1573's are 1738's where looked at (1:2–13, 3:4–7, 17:29–31, 24:39–43, 29:14–16, 38:34–38, 50:27–32); 1554 prints
  none in the text.
- **8:4, 11:11 and 36:28 (final audit, 2026-12-18; images seen).** 8:4: 1554 (canvas 399) prints *ignē lignis confercito* (margin *b.
  loquacitatem*; the Greek *ξύλα*), where 1738 (leaf 779) and 1750 print *linguis*, a printer's slip; the edited text takes *lignīs*.
  11:11: 1554 (canvas 401) prints *Est qui laboret, & moliat, & sat-agat*, the subjunctive, where 1738 (leaf 782) prints *laborat*
  among the subjunctives; the edited text takes *labōret*. 36:28: 1554 (canvas 413) prints *conſidenti* (Greek *καταλύοντι*,
  lodging), where 1738's read lines have *confidenti* (leaf 805; the page not re-read); the edited text takes *cōnsīdentī*
  (`data/review/sir-audit.md`).

### Proverbs in 1738, 1554 and 1573 (phase 2 notes search, 2026-12-02)

From the notes readers (`data/review/prov1-31-phase2/notes-a.md` §H, chapters 1–15; reader B adds 16–31 below), the
transcription (`prov1-31-transcription.md`, `prov1-31-transcription-readers.md`) and the draft fixes. 1554 = MDZ
bsb10196330, its hOCR of canvases 366–373 and 836–846 (cached in `sources/mdz-1554/`), the search API, and one crop
read (canvas 369, 10:1, `z369-prov10_1.jpg`); 1573 = MDZ bsb10141277, its hOCR of canvases 424–440
(`sources/mdz-1573/`), no page image looked at by reader A; 1738 from the lines read on its pages in phase 1. Unverified
on the page unless said.

- **Where**: 1554 prints *SOLOMONIS PROVERBIA* on canvas 366 (column 708), straight after the Greek Psalm 151 and its
  notice *Hactenus ex Hebræo …*; chapters 1–15 fill canvases 366–372, chapter 17 begins on 373 and the running head
  *PROVERBIA* runs to canvas 379 (search API). 1573: canvases 425–439, title *SOLOMONIS PROVERBIA.* (canvas 425).
- **No annotations on Proverbs, in 1554 or 1573.** 1554's annotations at the end of the volume pass from *IN PSALMOS*
  (its last, *EX PSAL. CXXXVIII*, canvas 842) straight to *IN ECCLESIASTEN* (canvas 842; hOCR of 836–846); the search
  API finds *PROVERBIA* only in the running heads and the index (canvas 10). 1573 has one *ANNOTATIO* in Proverbs,
  on 24:16, after chapter 24 (canvas 436; reader B, below); none in chapters 1–15. 1738 has no asterisk in chapters
  1–15 (its one, at 24:16, marks that annotation).
- **Chapter summaries came after 1554.** 1554 sets each *CAPVT* straight above its text, with no summary (hOCR of 1–4,
  and chapter 10 seen). 1573 prints summaries for chapters 1–8 (*Qui sit verbi Diuini usus …* for chapter 1), and
  under *CAPVT IX.* the notice *A IX. Capite ad XXXI. argumenta confici non possunt, ea est promiscuorum sensorum
  confusio* (hOCR, canvas 429), which 1738 prints too (the phase-1 readers). Whether 1556 already had them: not checked.
- **10:1's heading *Solomonis sententiæ.*** (the Hebrew's מִשְׁלֵי שְׁלֹמֹה, "the proverbs of Solomon", which begins the
  second collection) stands under *CAPVT X.* in 1554 (canvas 369, seen: italic, centred, above the drop capital *F*),
  in 1573 (canvas 429, hOCR *Solomonis sententia.*) and in 1738 (read in phase 1, but taken there for the chapter's
  summary, so the printed text and the draft lack it). Castellio's own, and part of the text, like 25:1.
- **Castellio's Greek additions** in 1–15 (3:28, 4:10, 4:27, 6:8, 6:11, 9:6, 9:12, 9:18) all stand in 1554 with the
  marks 1738 prints (*G.*, *G. L.* at 4:27 and 6:11, *H.*; hOCR and search API), so they are his lifetime text, not a
  later printer's.
- **The margins are 1738's footnotes.** 1738 prints 66 lettered footnotes in chapters 1–15 (leaves 718–728). 63 of them
  stand as lettered margins in 1554 beside the same words, word for word but for spelling, and none found differs; the
  other three (6:11, 6:31, 9:12) are not legible in the hOCR's broken margin lines (verses in the KJV's numbering: 1:17
  *ut auis uisum rete uolatu, sic tu malorum insidias præmonitus facile potes effugere*, 1:18, 1:31, 2:17 (two), 2:19,
  3:18, 3:20, 3:27, 4:17, 4:24, 4:27 *Gr. mala uia*, 5:3, 5:15, 6:10, 6:26, 6:30, 6:31, 7:9, 8:26, 8:27, 9:1 *quid sint
  hæ columnæ, ego nescio* (the hOCR *hæ colũne*), and 41 in 10:6–15:27, among them **14:33 *c. negationẽ ex Gręco
  adieci.*** (canvas 372, seen) and 14:34 *peccata expiat* (seen)), and in 1573 (the ones looked at: 1:17, 1:18, 1:31,
  3:18, 3:20, 4:17, 9:12, 13:19, 14:33, 14:34). 1738 leaves out the
  cross-references of both (1554: 1:7 *Psal. 111*, *Eccl. 1*, 1:16 *Esa. 59*, 3:7 *Rom. 12*, 3:9 *Tob. 4*, *Luc. 14*, 3:11
  *Heb. 12*, *Apoc. 3*, 3:31 *Psal. 36*, 10:12 *1. Pet. 4*; 1573: 1:7 *Psal. 11.10* [111:10], *Eccl. 1.16*, 1:16 *Esa.
  59.7*, 1:24 *Esa. 65.12*, *Ier. 7.13*, 14:31 *Infra 17.5*).
- **Readings** (1–15):
  - **3:20** 1554 *& ore fluit æthra* (canvas 367, seen: *ore*, a slip for *rore*; *æthra*, the clear sky, the
    subject), 1573 *& rore fluit … æthra* (hOCR, canvas 426);
    1738 *æthera* (read on the page) and 1750 (OCR *fuitacthera*): the accusative form, which leaves the clause without a
    subject. A slip of a later printing, kept by 1738 and 1750.
  - **4:17** 1554 *& inhumanitatis uinum bibunt*; 1573 and 1738 *iniustitiæ* (hOCR): revised after 1554.
  - **9:18** (the Greek addition) 1554 *tranſibis in alienam aquam, & alienũ fluuium* (canvas 369, seen); 1573 *in
    alienam aquam, & alium fluuium* (hOCR), 1738 *vt alienam aquam, et alium fluuium*: *in* is Castellio's (1554, 1573,
    1750), 1738's *vt* its own (draft fixes §5); *alium* for *alienum* a revision after 1554.
  - **10:3** 1554 *Non ſinit famere Ioua uirum bonum, at im-* (seen; *famere* as printed), 1573 and 1738 *Non sinit fame
    laborare Ioua hominem iustum*: revised after 1554.
  - **13:22** 1554 and 1573 *relinquet* (hOCR), 1738 and 1750 *relinquit*.
  - **14:33** *ignoratur* with the margin on the negation taken from the Greek, in 1554, 1573 and 1738 alike.
  - **Kept by all**: 1:18 *suam ipsorum uitam insidentes* and 1:23 *quæ uos afflabo spiritu meo* (1554, search API;
    1573 and 1738 the same), Castellio's own wording.
  - **Spelling**: 1554 and 1573 print 1:10 *allicient*, 1:23 *afflabo*, 2:19 *assequatur*, 3:3 *illiga* (assimilated),
    where 1738 has *adlicient*, *adflabo*, *adsequatur*, *inliga*: 1738's unassimilated prefixes are its own spelling.
- **Chapters 16–31** (reader B, `data/review/prov1-31-phase2/notes-b.md` §F–H): 1554's hOCR of canvases 373–380 (cached;
  31 begins on 380) and 838–842, two crops read (canvas 377: 24:16, `z377-24_16.jpg`; 25:7–8, `z377-25_7-8.jpg`); 1573's
  hOCR of canvases 432–439 (16 and 17 begin on 432, 31 on 439, followed by *IN ECCLESIASTEM*) and two page images read
  (canvas 435, 23:30–31; canvas 436, 24:16 and its annotation).
  - **1573's one annotation**, after chapter 24 under *ANNOTATIO* (canvas 436, seen): *16 Nam licet ſepties.) Ita
    alicubi interpres hunc locum explicuit. Etiamſi in plurima pericula cadant iuſti (qualia eis impij creare ſolent)
    tamen euadunt …*: the just "fall" into dangers, not into sin, as *casus* in the next verse means adversity sent by
    God's anger. 1554 has no annotation on Proverbs (above), so it is later than 1554 (1556 not checked). 1738's
    asterisk at 24:16 keeps its place.
  - **24:16 *in die*** (*Nam ª licet ſepties G. L. in die H. cadat iuſtus*) is in 1573 (seen) and 1738, **not in 1554**
    (*Nam ª licet ſepties cadat iuſtus, reſurgit: cùm impij corruant in malum.*, seen): added after 1554, with the marks
    for the Greek and the Latin, though Brenton's Greek and the Clementine Vulgate lack it. The margin *a. ex omnibus
    periculis emergunt* (1738 *h)*, *… boni*) is in both.
  - **25:8** 1554 *ne poſtremò non habeas quod agas, turpatus ab altero* (*ne poſtremò* seen, the rest hOCR), 1573 and
    1738 *ne tandem nescias quo te vertas*: revised after 1554. **25:7** 1554 (seen) and 1573 *cernas ipſe tuis oculis*;
    1738 and 1750 lack *tuis* (verse reader r7): a word 1738 drops.
  - **The Greek additions of 16–31** (17:16, 22:9, 23:30, 24:22, 25:10, 25:22, 27:21) stand with their marks (*G.*, or
    *G. L.*, … *H.*; none after 25:22's) in 1554 (canvases 373–378), 1573 (433–437) and 1738 alike. In 23:30 Castellio
    marks *H. et se probe gerentibus G.* inside the Greek's sentence, with the margin (1554 canvas 376, hOCR; 1573 canvas
    435, seen; 1738 footnote *f)*) *Hoc in Hebræo parum aptè positum, interposui Græco*: the Hebrew's בְּמֵישָׁרִים of
    23:31 moved into the addition. 25:22's line is the Greek's and the Vulgate's 25:20, which he set two verses later.
    His 1554 preface explains the marks (canvas 7, search API: *quod in Hebræo non esset, id interſeruimus, & græca
    prænotauimus litera G. latina autem litera L. aut utraque … ad H.*).
  - **Margins**: 1738's 140 footnotes in 16–31 (leaves 729–741) are 1554's and 1573's lettered margins wherever
    compared (24:16, 25:2 *Deus vt magister rem celat …*, 25:8, 25:22 *in causa eris vt Ioua illum vrat ac puniat*, 21:4
    *Lege autem Nereum Gr. et Lat. non Nir.*, 30:31 *Heb. Gallus lumborum, hoc est non castratus*, …); 1738 leaves out
    their cross-references (1573 *Pfal.82.10* by 24:11, *Leuit.19.15* by 24:23, *Rom.12.* by 25:22, hOCR).
  - **Kept by all three** (1554 hOCR): 19:19 *Tardus ad bilem*, 21:12 *Moderatus erga genus impium*, 22:20 *magnopere*,
    24:22 *ei quisquis* (1750 *et*), 28:8 *benefico*, 31:5 *ne potus*.

### Joshua in 1738, 1750, 1573 and Wikisource (stage 2, 2026-11-18/19)

Every line of 1738's Joshua was read on its archive.org leaves (267–292) and compared word by word with Wikisource and
1750's OCR (`data/review/josh1-24-stage2.md`); two places were looked up in 1573 (MDZ search and hOCR, canvases 158 and
160; OCR, not the page image).
- **Wikisource's Joshua is not 1738's text** (unlike its Genesis, which follows 1738's OCR): it spells *allocutus,
  quicquid, loquutus, persequuti, haereditatem, Moyses, unquam, sylvestris* where 1738 prints *adlocutus, quidquid,
  locutus, persecuti, hereditatem, Moses, vmquam, siluestris*, and it shares readings with 1573 against 1738: 4:14
  *fecerant* (1573 canvas 158 *ſicut antea Moſem fecerant*; 1750 the same; 1738 *timuerant*) and 7:12–13 *sacrilegum*
  (1573 canvas 160, both verses, margin *Sacrilegum puniri*; 1738 and 1750 *sacrilegium*). Other wording differs too
  (2:7 *insequebantur* for 1738's *insecuti sunt*, 10:19 *Ipsius* for *Ipsis*), not checked in 1573. Which printing
  Wikisource's Joshua follows is not established.
- **1750 follows 1738** in Joshua line for line in long stretches (chapters 4–6, 13–15, 20–21), and shares 1738's
  *sacrilegium* and 15:34 *Taphna* (Hebrew Tappuah, the Vulgate *Taphua*); at 4:14 it has *fecerant* with 1573 against
  1738.
- **1738's own readings and misprints**: 4:14 *timuerant* (kept: the base edition's, decision 1); 7:12–13 *sacrilegium*
  (corrected to 1573's *sacrilegum* in the edited text, since 7:13's *ante quem* needs the man); misprints *auimaduertisset*,
  *antem*, *eorumqne*, *Scſenna*, *terrra*, *circumſeripta*, *manda-|datum*, *to-|que* (for *totoque*; 1750 *to que*).
- **Castellio's marks**: 16:10 *G. donec Pharao Aegypti rex … dotis nomine dedit. H.*, the Septuagint's addition
  (Brenton: ἕως ἀνέβη Φαραὼ βασιλεὺς Αἰγύπτου … ἐν φερνῇ τῇ θυγατρὶ αὐτοῦ), in 1738 (leaf 283: the *G.* seen by Claude, the *H.* read by the stage-2 reader).
- **Names in 1554 and 1573** (checked 2026-11-19 for the names calls, `data/review/josh1-24-names.md` §"Evidence
  re-checked"; MDZ search of 1554 bsb10196330 and 1573 bsb10141277, page images seen where marked):
  15:34 *Taphna* in 1554 (canvas 132, image seen) and 1573 (canvas 165, image seen), as 1738 and 1750: Castellio's
  own lifetime revision prints it, beside 16:8 *Taphua* (1554 canvas 132, 1573 canvas 166, seen); read as a turned u
  carried from printing to printing (Castellio writes u in all six other places of the name), corrected to *Taphūa* in
  the edited text, kept in the printed text. **12:22 *Iachanamæ***
  in 1573 (canvas 164, image seen) and 1554 (canvas 130, OCR *lachanamæ*), as Wikisource's *Jachanama*: 1738's
  *Iacha-|nanæ* is a misprint (m read as n). 19:11 *Ieconam* and 21:34 *Iecanam* in 1573 (canvases 167, 168, seen):
  Castellio's own two spellings. 24:30 *Thānathserę* in 1573 (canvas 171, seen; the tilde abbreviates *Tham-* or
  *Than-*), 1738 *Thannathseræ*; 19:50 *Thamnathsaram* in 1554 (canvas 134, OCR). 12:21 *Thenaci*, 21:25 *Thanach*,
  17:11 *Tanacenses*, *Magedonenses*, 12:22 *Cadis*, 15:33 *Sarea* (19:41 *Saraa*), 15:41 *Macceda*, 16:5
  *Atarothaddar*, 18:13 *Atarothadar*, 15:35 *Ierimoth*, 12:11 *Ierimothius* in 1573 as in 1738 (OCR); 12:21
  *Thenaci*, 21:25 *Thanach*, 12:22 *Cadis*, 15:33 *Sarea*, 19:41 *Saraa* in 1554 (OCR). Castellio spells Zorah *Saraa*
  also in Judges 13:2, 16:31, 18:2, 18:11 (1554 or 1573, OCR). Shiloh is *Siluntem*, *Silunte* in both (OCR).
- **1738's footnotes**: 7:24 *\*) idem Achor et Achan est.* (foot of leaf 273, its mark after *Achoris* in 7:24; placed
  at 7:1 here before 2026-11-19) and 22:34 *a) hoc est, testis.* (leaf 290, the altar *Ed*). **Both are Castellio's**:
  the lettered glosses in the margin of the 1554 text (MDZ bsb10196330, canvas 127, column 229, *a idem Achor & Achan
  eſt.*; canvas 136, column 247, *a hoc eſt teſtis.*; page images read 2026-11-19, `data/review/josh-notes-1554.md`), as
  in Judges.
- **16:10's marked clause in the printings** (page images read 2026-11-19, `data/review/josh-notes.md` item 3): **1554**
  prints it with both marks (canvas 132, column 240: *ſed tributarij, G. donec Pharao Aegypti rex expeditionem fecit, …
  urbemq; filiæ ſuæ dotis nomine dedit. H.*); **1573 leaves it out** (bsb10141277 canvas 166, column 288: the verse ends
  *ſed tributarij.*, then CAPVT XVII); 1750 leaves it out too (OCR line 32230; not seen on the page); 1738 prints it
  with the marks. So Castellio added it in his lifetime and the 1573 printing dropped it; whether by his last revision
  or by its editor cannot be told from the print. 1738 follows 1554 here, not 1573.
- **Castellio's 1554 annotations on Joshua** (canvas 824, columns 343–344, read 2026-11-19): a preface arguing that the
  book was not written by Joshua, since 10:13 cites the book of *Recti*, which also tells of David (*primi Regum capite
  primo*), and chapter 15 tells of Achsah, whose story Judges 1 puts after Joshua's death: *nec hunc librum à Ioſua, nec
  librum Recti à Moſe fuiſſe ſcriptum, ſed pòſt, aut certè non ante tempora Dauidis*. Then two notes: 6:4 *Septem tubas
  buccinas* (יובל taken as a word for the trumpet's sound, *buccinas* used as an adjective) and 20:6 *Donec cauſam in
  concilio dixerit* (the procedure in the city of refuge). None marks a departure from the Hebrew.

### Castellio's annotation on *rudentem* (Matt 19:24), seen in 1573

1573 prints Castellio's *Annotatio* after Matthew 19 (canvas 766, crop `sources/mdz-1573/crops/Matt.19.24-annotatio.jpg`).
He reads κάμηλος, not a variant. He says the word means both the animal and a ship's cable (*nauticum funem … qui
rudens appellatur*), which he says survives in French *cable*. He notes that Phavorinus would spell it with an iota in
the second syllable, and says that either way it must be taken in the sense that suits the saying, *ne Christum cogamus
hic ineptissima similitudine uti*. He separates hyperbole from absurdity, comparing the beam in the eye: a twig grows
into a beam, and a thread (*per foramen acus solet filum traiici*), however much it grows, never becomes a camel, but
it does become a rope. His rendering of Mark 10:25 and Luke 18:25 follows the same reading.

### Latin Wikisource's transcription and Nathan's 2019 text (checked 2026-11-12)

The Wikisource collection *Biblia Sacra interprete Sebastiano Castellione* was created in September 2021 by one user,
*Ser be etre shi*: the index page on 2021-09-22, Mark, Luke and John on 2021-09-28 (each a single edit; Mark 71 KB),
Acts on 2021-10-05, Genesis on 2021-11-10 (MediaWiki API, first revisions). Its header names as sources the 1738
Leipzig Bible and the 1760 New Testament (archive.org, Google Books), and no other. Nathan's WordPress site, with the
macronized Gospels and Genesis 1–35, dates from 2019.

The evidence that Wikisource's Genesis follows Nathan's text: in Genesis 1–13 it shares six readings with his 2019 site
and his corrected 1726–27 transcription (`TXT/3`) that no printing has (1738, 1750, the 1726 OCR): 4:3 *terrā*, 4:8
*Caīnum*, 5:22 *gentium*, 9:15 *facta*, 13:8 *discidium*, 13:15 *tuī* (`data/review/settled-1738-gen1-13.md`).
Its Gospels likewise follow the 1573/1758 line of his text, not the 1760 it cites (`data/calibration/scans.md`). The
earlier note in HUMAN.md that "WordPress turns out to be Wikisource with macrons" had the direction backwards. The
other books on Wikisource (Exodus and the rest of the Old Testament, Acts–Revelation) are its own, and are where the
edition's working text comes from it (decision 54).

### Capitals for God in 1556

Searched in the e-rara OCR of the New Testament (`sources/erara-1556/`; long s reads as *f*), 2026-11-06. 1556 capitalizes only *Deus* and *Supremus* (*Supremi filius vocabitur*, *Supremi vis*, Luke 1:32, 35) and the title *Sanctus Dei* (Mark 1:24). Everything else is lower case: *a patre meo*, *pater vester coelestis*, *pater tuus*; *Dei filius*, *filio fidem habet*, *filius hominis*; *sancto spiritu*, *spiritum sanctum*. Any capitals this edition gives *Pater*, *Fīlius* or *Spīritus Sānctus* are therefore a modern editorial choice, not Castellio's.

### Names

Castellio spells Enoch *Henochus* in the Old Testament (Wikisource) but *Enochus* in the New (1556 *Enochi*, Luke 3:37; *Enochus*, Heb 11:5). This edition writes *Henōchus* in both (HUMAN.md decision 21). For Jericho he writes *Hierichus, -untis* in the Gospels (1556 *ad Hierichuntem*, Luke 10:30), where Wikisource's Gospels have *Hiericunt-*.

### A change after 1556: Luke 12:6

Castellio wrote *passerculi dipondio* (“two-penny sparrows”, Greek ἀσσαρίων δύο) in 1554 (MDZ page image 692) and 1556 (e-rara 10282355). The posthumous 1573 edition, “from his last revision”, reads *Cum væneant quinq; passerculi duobus assarijs* (MDZ bsb10141277, page image 801), and so do the later printings examined (1681, 1715, 1726–27, 1747, 1750, 1758). Wikisource has *dupondio*. Whether the change is Castellio's own last revision or Perna's editor's cannot be told from the print; the 1573 title claims his. All seen on the page images 2026-11-06. With 1573 as the base (decision 24), this edition keeps *duōbus assāriīs*; *dipondio* is recorded as 1556's variant.

### Words from the Latin marked *L.* … *G.*

In a few places Castellio prints words that follow the Latin (Vulgate) wording, set between an italic *L.* and *G.*: 1573 Matt 19:4 *qui principio fecit L. hominem, G. eos marem & fæminam* (canvas 765), Luke 10:1 *septuaginta L. duos, G. eosque binos* (799), 10:17 *septuaginta L. duo G. cum lætitia* (799), 11:7 *& tibi dare L. si ille pulsare perseuerauerit G.* (800, page image), John 5:4 *qui primus L. in piscinam G. descendebat* (817), Jas 5:3 *L. Pœnam G. vobis congessistis* (919). The marked words match the Clementine Vulgate where checked (Luke 10:1 *septuaginta duos*, 11:8 *si ille perseveraverit pulsans*, John 5:4 *in piscinam*, Matt 19:4 *hominem*). Castellio explains the system for the Old Testament in his *Ad lectores admonitio* (1573 canvas 16, OCR): what he found in the Greek or the old Latin translation of a book extant in Hebrew, and not in the Hebrew, he inserted, marking it *G* (Greek), *L* (Latin) or *G.L.* (both), *usque ad H.*, “which signifies the return to the Hebrew”. In the New Testament the same marks evidently set off words from the Latin (*L.*) until the return to the Greek (*G.*); that reading of the NT marks is an inference from the OT rule and the Vulgate matches. 1556 has the same marks at Luke 11:7 (OCR, e-rara 10282354), and so do 1750 (Luke 11:7) and 1758 (Luke 10:1, 10:17, 11:7); 1715 and 1747 omit the Luke 11:7 clause. Wikisource prints the marked words without the marks.

Found by the aligner on 2026-11-07 (it now records the marks as a flag; `data/witnesses/ocr-*/`): one more place, **Matt 8:18** *iussit L. discipulos G. traijcere* (1573 canvas 755, page image; 1758 OCR). Here the marked word is **not** the Clementine Vulgate's (*jussit ire trans fretum*, `sources/parallel/vulgate`), and the Greek has no word for it either (SBLGNT ἐκέλευσεν ἀπελθεῖν εἰς τὸ πέραν): so at this place *L.* does not mark the Vulgate's wording, which weakens the inference above. Which Latin Castellio followed here is not known. Marks also seen in the OCR of 1715 (Matt 19:4 *L, hominem G.*; Luke 10:1 *L. du-os G,*), 1681 (Luke 10:17) and 1556 (Matt 19:4 *L; hominem*). The OCRs read the marks as *L./I./J.* and *G./C.*; 1747 prints none of them where its OCR was read.

**The Old Testament marks in print** (seen 2026-11-08): 1738 Gen 44:6 *cur bonum malo pensarint? G. cur sibi scyphum argenteum furati sint? H. eum esse, quo suus herus potare …* (archive.org leaf 107: *G.* on the page image, *H.* in the OCR as *if.*). The marked question matches the words the Septuagint adds at Gen 44:5 (“why have you stolen my silver cup?”); that match is from memory of the Greek, not checked against a text here. Wikisource prints the marks; the 1726–27 text (`TXT/3`) omits them and keeps the words.

In Exodus (seen 2026-11-08, 1738 OCR): 2:22 *in terra extranea. G.L. Item alterum, quem Eliezerem nominavit …* (leaf 116; the second son, named here as in the Septuagint and Vulgate, where the Hebrew names him only at 18:4; no *H.* follows in the verse), and 6:20 *Aharonem et Mosem G.L. et Mariam eorum sororem, H. vixitque Amramus …* (leaves 119–120; “and Miriam their sister”). These are the *G.L.* (“both”) of the *admonitio*. Wikisource prints them; the 1726–27 text omits them and keeps the words.

**1738 prints footnotes with alternative renderings.** Exod 1:21 *pietatem ᶜ familias* has the footnote *c) progeniem.* at the foot of the page (leaf 115, page image), offering *progeniem* for *familias*; 1738's OCR runs the note into the text of 2:2. Wikisource, 1750 and the 1726–27 text print the text without the note. Whether the notes are Castellio's own was not checked.

### Castellio's own words, seen in 1573 (Matthew 14–28)

Read on the 1573 page images on 2026-11-07 (canvas numbers in `data/review/matt14-28-stage2.md`), where Wikisource and the draft have something else: Matt 19:24 *facilius esse rudentem per foramen acus traijci* (a ship's cable, reading κάμιλος for κάμηλος; 1750 and Wikisource agree), Matt 28:1 *Ea autem nocte septidui* (“of the week”; also 1747), Matt 22:35 *legisperitus* (νομικός), Matt 26:54 *quo pacto confierent*.

In the settled chapters (read on the 1573 page images on 2026-11-07; `data/review/settled-1573.md`): **John 2:18 is revised between 1556 and 1573.** 1556 has *Quod nobis exemplum praebes, qui ista facias?* (OCR; Wikisource the same); 1573 (canvas 815) and 1758, 1747, 1750, 1715 have *Ede nobis aliquod prodigium, quo intelligamus ista tibi licere* (“show us some sign, by which we may know that you may do these things”). Also Castellio's: Matt 4:16 *in tetræ noctis regione* (“in the region of dark night”), Matt 6:4, 6, 18 *qui occulta videt/cernit*, Matt 13:32 *olerum maximum*, Luke 6:12 *pernox orauit*, Luke 9:12 *diuersentur* (“lodge”), where Wikisource has *terrae*, *occulte*, *holus*, *per nox*, *divertantur*.

### How 1573 is set and spelled (Matthew 14–28, seen 2026-11-13)

Seen while building the text as printed (`data/review/matt14-28-orig.md`): on the page images (canvases 762–773) and, where marked, only in the OCR.

- **Setting.** Every verse starts a new line with its number, and there are no other paragraphs. Each chapter opens with an italic summary and a two-line initial (*PEr id tempus*, 14:1).
- **u/v and i/j.** v starts a word and u stands inside one (*vt*, *vxorem*, *reuixisset*, *Vnde*). i stands for j (*Iesus*, *iureiurando*), and doubled i is printed *ij* (*præterijt*, *filijs*, *exijt*).
- **Ligatures.** *cœlum* and its family, *fœmina*, *pœna*, *pœnitentia*, *fœditas* take œ, but *cæpit* (“took”, 26:26) takes æ. æ is often printed *ę* (*prębitum*, 14:33).
- **Spellings.** *quicquid*, *quatuor*, *eis* for *iis*, *sepulchrum*, *intelligo*, *tento*, *herus*, *humerus*, *quotidie*, *quoties*, *adolescens*, *conditio*, *expecto*, *exequor*, *existo*, *extruo*, *millia*, *literæ*, *monimentum*, *nuncius* and *pronuncio*, *precium*, *ocium*, *charissimus*, *connubia*, *quæcunque*, *nunquam*, *duntaxat*. *numus* has one m (*numis* 27:5–6, *numulariorum* 21:12, no bar on the page). Perfects are printed in full (*iuit*, *iuerunt*, *audiuistis*, *quæsiuisset*).
- **Abbreviations and accents.** *&* and *q;* throughout, and a bar for m or n (*eũ*, *autẽ*, *nũcios*). A grave accent marks adverbs and the conjunction *quòd* (*verò*, *cùm*, *porrò*, *continuò*, *malè*), *à* is the preposition, and *hîc* the adverb.
- **Forms our settled text has otherwise**: *misertus* (14:14 on the page; 18:27, 33 in the OCR), *æquiparet* (16:26), *congenulans* and *congenulantes* (17:14, 27:29), *accersitum* (18:32), *accubationes* (23:6), *decumatis* (23:23), *Noe* (24:38), *dexteram* (27:29), and *septies ne* as two words (18:21). 1573 also prints *Is'ne* (26:25) and *Nihil'ne* (26:62).
- **The MDZ OCR** reads œ as æ (*cœlum* four times out of four checked), *ę* as e, the nasal bar as an accent or not at all, and *q;* as *qs*, *ós* or *ą*.

Across the whole New Testament (the same day; 191 words read on the page images, `data/decisions/*.orig.tsv`):

- **Spelling habits, without exception where read**: *ex-* for *exs-* (*expectans*, *executus*, *extruendum*, *exuperamus*, *exerentes*: 13 words), *tent-* for *tempt-* (12), *nunci-* for *nunti-* (10), *intellig-* (6), *charissimus* (Acts 15:25, 3 John 1), *hyems* (1 Cor 16:6, 2 Tim 4:21), *precij*, *lethi*, *Enochus*, *Mathiam* (Acts 1:26), *ceremonijs* (Heb 8:5), *obediendo* (Rom 6:16), *illiteratus* (1 Cor 14:24), *Syluanus* (1 Thess 1:1, set *SYLVAnus*), *Caius* (3 John 1).
- **Forms the settled text has otherwise**: Luke 1:52 *de solijs* ("from the thrones"; the settled text has *foliīs*, "leaves"), Luke 5:39 *potato vetere*, 2 Cor 11:28 *destinent*, Acts 25:9 *gratificari*, Mark 3:32 *circumsideret*, *misertus* throughout the Gospels, and *dextera* for *dextra* throughout. The first four were checked on the page images (canvases 789, 794, 886, 852).
- **Word division**: Rom 10:19 *an non*, Mark 2:25 *Nunquam ne*, and *quæ'nam* (Mark 1:27, 1 Thess 2:19) and *Intelligis'ne* (Acts 8:30) with a raised mark.
- **Misprints**: John 5:9 *ambulabar* (canvas 817), Acts 16:15 *diuerteremus* (845), Rev 18:21 *ſacietur* for *iacietur* (946), Luke 3:7 *summonuit* for *summouit* (792, read twice). The printed text keeps them (decision 58).
- **Inconsistent within 1573** (a second round of page readings, 86 words): *Iohannes* but Gal 2:9 *Ioannes*; *negotium* but Acts 15:38 *negocium*; *quandiu* (1 Cor 7:39) beside *quamdiu*; *lacrimis* (Luke 7:44) beside *lachrymis*; *Sanctus* and *sanctus* both in *Spiritus Sanctus* (lower case at John 7:39, Acts 11:15); *audiuerunt*, *audiuerant*, *audiuerit* where read, and *audierunt* elsewhere. Where the settled text has *iīs*, all 33 places read have *eis*, though 1573 prints *ijs* elsewhere.
- **æ, œ and ę**: *cœl-* has œ in every place read (18); *quæ*, *præ-*, *Cæsar*, *Pharisæi* are often set with ę (*quę*, *pręcedam*, *Cęsari*, *Pharisęis*). But *seculum* has a plain e (Eph 2:7, 3:21, Rev 22:5), as has *Noe* (Matt 24:37): there the OCR never reads an æ in the stem, and the printed text takes the e (`check_e_caudata`).

### How 1738 is set (seen 2026-11-13)

1738 (Leipzig, archive.org bibliasacraexseb01cast) sets the text in two columns with the verse numbers in the margins. Verses run on, and a paragraph begins with an indent (Gen 44:3 *Mane diluculo*, 44:13 *Tum vero illi*, leaf 107). It prints *quum*, *eis*, *exsisteret* and *exstitit* (with the s, unlike 1573; Gen 1:3), and the marks *G.* … *H.* (Gen 44:6). Its ABBYY OCR writes the æ ligature out as *ae* (*caelum* for *cælum*, Gen 1:1) and reads long s as f.

**Footnotes citing the first edition (Isaiah, read 2026-12-04).** Three of 1738's lettered footnotes in Isaiah end
*1. ed.*, apparently the wording of the first edition (1551) where the text prints a later one: leaf 819 t) *horto
cucumerum, 1. ed.* (1:8, at *in cucumerario*), leaf 820 z) *diuosque, 1. ed.* (ch. 2), leaf 844 c) *Nam sionio populo
Hierosolymis habitante. 1. ed.* (ch. 30) (`data/witnesses/read-1738/Isa1-66.tsv`, read on the page images by readers 01
and 10). No such note was found in the books read before (Genesis to the Song of Songs: none in the read lines or
`text/orig/`). They fit Bünemann's title-page claim to have emended *ex primis editionibus*; whether the notes are his
or carried over from an earlier printing, and whether 1551 reads so, is **unverified** (1551 not yet compared).
1554 does not have 30:19's *1. ed.* wording but does have 1:8's (and 47:9's *copiam*, the word of a fourth, cut footnote,
858 *d)*): see the Isaiah section above (notes reader, 2026-12-04).
Isaiah's footnotes run to 183; most gloss a word (*scilicet …*) or cite a passage (*2 Regum 8.*).

**Jeremiah in 1738 (read 2026-12-05).** Leaves 874–932 (`data/witnesses/read-1738/Jer1-52.tsv`, twenty readers; `data/review/jer1-52-transcription.md`). 156 lettered footnotes, none citing the first edition (no *1. ed.* as in Isaiah; searched in the read lines); most gloss a word (874 *k) amygdalus hebraice a maturando nomen habet.*, 905 *h) femininum in Hebr. est …*). No *G.*, *L.* or *H.* marks. Readings of 1738 worth a later comparison with 1551/1554/1573 (**unverified** there): 39:1–2 give the breach of the city before the siege, one sentence; 52:15 lacks *certain of the poor of the people* (1750 the same); 52:31 *die vicesimoquarto* (the 24th, as the Septuagint; the Hebrew and the Vulgate the 25th); 29:3 *Babylonem ad Babyloniæ regem* and 46:23 without *inquit Ioua*, where 1750 differs. 1738 follows the Hebrew order of the chapters (the oracles against the nations at 46–51, not after 25:13 as the Septuagint).
- **Misprints of 1738 against 1554 (final audit, 2026-12-16; page images seen):** 19:11 1738 *iustum populum*, 1554 *Sic ego iſtum populum urbemque frangam* (canvas 458); 32:38 1738 *et ipse se mihi populum*, 1554 *et ipſi ſe mihi populum* (canvas 466), as Ezekiel 37:23. 1750 copies 1738 in both (OCR lines 115631, 117716). 46:25 1554 capitalizes *turbam Minoanam* (canvas 474), where 1738 prints *minoanam*; 48:6 1554 *ſimiles futuræ ſylueſtris myricæ* (canvas 475), the same as 1738.

**Lamentations in 1738 (read 2026-12-07).** Leaves 932–937 (`data/witnesses/read-1738/Lam1-5.tsv`, two readers; `data/review/lam1-5-transcription.md`), beginning below the end of Jeremiah 52 on leaf 932 under the title *IEREMIAE / LAMENTATIONES.* (*IEREMIAE* the smaller line). Four things the page shows: (1) the Hebrew acrostic letter (א ב ג … ת) is printed in front of every verse's first word in chapters 1–4 (chapter 3 repeats each letter for its three verses; chapter 5 has none), where the Vulgate prints the letter names (*Aleph*, *Beth* …) and Brenton's Septuagint the Greek names (ΑΛΕΦ, ΒΗΘ …); (2) 1738 puts ע before פ in chapters 2–4 (the order of the Hebrew's chapter 1; the Masoretic chapters 2–4 have פ first), seen at 2:16–17 on the page; (3) an unnumbered preamble before 1:1, *POSTQVAM actis in captiuitatem Israelitis … his verbis: H.*, marked *G. L.* at its head and *H.* at its end (the Septuagint's and the Vulgate's *Et factum est, postquam …*, not in the Hebrew); (4) chapter 5 ends with a repeat of verse 21 (*Reconcilia nos tibi, Ioua … quondam.*), 1738's 22, as the Hebrew reading tradition repeats 5:21 after the book's last verse, so 1738 numbers 19 for the KJV's 19–20, 20, 21, 22. Fourteen lettered footnotes (m–z, a, b: glosses such as *per lutum agitur in exsilium …* and *Vide Esai 3.*) and no paragraph indent. Not yet looked at in 1554 or 1573 (unverified).


**Lamentations in 1554 and 1573 (phase 2 notes search, 2026-12-07).** From the notes reader (`data/review/lam1-5-phase2/notes.md`). 1573 = MDZ bsb10141277: Lamentations on canvases 553 (after Jeremiah 52) to 556 (hOCR read; no page image seen). It prints the preamble (*POSTQVAM actis in captiuitatem …*, closed *his uerbis :*) under a Latin argument (*Hierosolymam lamentans vates. Vrbis, & incolarum erumna …*), the Hebrew letters before the verses, and the same numbering as 1738 for chapter 5, including the repeat of 5:21 as its 22 (*Reconcilia nos tibi Ioua … quondam.*), so the repeat is Castellio's own, not a later editor's (1554's text of the book not read). Its margins are the lettered glosses 1738 turns into footnotes m–b (cross-references *Ierem. 14.17*, *Deut. 28.15*, *Esa. 65. 4* also there), and *ANNOTATIONES* under chapter 4 on three places. 1554 = bsb10196330: *IN LAMENTA[TIONES]* on canvas 848 (hOCR only, columns interleaved with the end of the annotations on Jeremiah; no page image seen) with the same three lemmas: **3:5** (he doubts *fatigatione* beside *felle* and suggests the Hebrew *wormwood*), **3:19** (he emends the Hebrew's *meruḏî* "wandering" to *merorî* "bitternesses", a slip of daleth for resh, which is why his Latin has *acerbitātis*) and **4:13** (the "innocent blood" the prophets shed is their false prophecy). 1738 marks the three places with asterisks and prints none of the annotations, as in Isaiah and Jeremiah. All fourteen of 1738's footnotes whose margins the 1573 OCR shows are 1573's lettered margins (some, *r, s, t*, not found in the OCR). 1738 and 1573 print the Hebrew letters; the order ע before פ in chapters 2–4 is 1738's (seen on the page at 2:16–17); whether 1573 has it was not checked. Unverified: the Hebrew reading tradition's repetition of 5:21 as the reason for Castellio's repeat (the transcription's statement, not checked in a Hebrew source).
- 4:11 in 1554 (final audit, 2026-12-16; OCR only, no image seen): *Aſſumpſit Ioua bilem ſua: effudit ardentẽ iram ſuam* (bsb10196330 canvas 482), so 1738's *Adsumsit* is Castellio's word and not a misprint for *Absumsit*.

**Jeremiah in 1554 and 1573 (phase 2 notes search, 2026-12-05).** From the notes reader's part 1
(`data/review/jer1-52-phase2/notes.md` §E–F). 1554 = MDZ bsb10196330 (search API and the hOCR of canvases 847–848; one
search snippet for canvas 454; **no 1554 page image seen**); 1573 = bsb10141277 (hOCR of canvases 519–553; two page
images seen, canvases 519 and 525).
- **Annotations.** 1554 prints *IN IEREMIAM* on canvases 847–848 (after Isaiah's, before *IN LAMENTA[TIONES]* and *IN
  EZECHIELEM*), on 2:33, 3:8, 9:25, 10:11, 11:15 (two), 15:13–14, 16:7, 17:16, 18:7, 18:14, 18:18, 22:6, 28:8, 31:3,
  31:15, 31:22, 33:6, 34:5, 37:21, 46:20, 51:1, 52:15. 1738's 22 asterisks without a note stand at exactly these lemmas
  (all but 34:5's, where none was reported): as in Isaiah, 1738 marks the annotated places and does not print the
  annotations. 1573 prints the same annotations under the chapters (*ANNOTATIO.*/*ANNOTATIONES.*, with verse numbers;
  compared in the OCR for 3:8, 9:25, 10:11, 16:7, 18:18, 22:6, 31:3, 31:15, 31:22, 37:21, 46:20, 51:1, 52:15; no
  word-by-word collation). Several state readings against the Hebrew: 3:8 *videns* in the third person *ut legit uetus
  interpres*; 15:14 emended from 17:4 (*facili mutatione literæ daleth in res*); 16:7 לחם for להם with the Vulgate and
  the Greek; 31:3 לו for לי with the Greek; 33:6 עטרת; 46:20 with Jerome and the Greek; 28:8 רעב offered, not printed;
  34:5 a "better" rendering, the one 1738 prints. 31:15 defends Matthew 2:18's use of the verse (*vatum dicta sæpe
  spectare longius, quam videantur*); 31:22 reads *Ambibit fæmina marem* of women courting the few men left (*Vide Esa.
  4*), not of the Virgin; 51:1 explains *Lebcamai* as the cipher for כשדים (the alphabet counted backwards) and, in 1573
  (canvas 552), adds that 25:26's *Sesac* is the same cipher for בבל.
- **10:11 in Italian.** 1554 (canvas 454, search snippet) and 1573 (canvas 525, **page image seen**) print the verse in
  Italian, in italic: *Cosi gli direte: Gli iddij, i quali non hanno fatto il cielo & la terra, saranno tolti de la
  terra, & di sotto'l cielo.* The annotation: Jeremiah wrote this verse in Chaldee to address the Chaldeans in their
  own tongue, *Id ego imitari conatus, eundem scripsi Italicè*, and gives its sense in Latin. **1738 prints that Latin as
  the verse** (*Quì dii cælum et terram non fecerunt, ii ex terra, et locis cælo subiectis tollentur*, italic, with an
  asterisk and an upright bar; leaf 884), and 1750 the same (OCR). So a later editor replaced Castellio's Italian with
  his gloss; when (after 1573, by 1738) is **unverified** (1681, 1697, 1715, 1726 not checked).
- **52:15 and 52:31 are Castellio's.** 52:15 lacks the Hebrew's "some of the poorest of the people" because he removed
  it: *Hunc locum redundantem emendaui ex 4. Reg. 24. Alioqui plebei iidem & relicti & relegati uiderentur* (1554 canvas
  848, 1573 canvas 553). 52:31's 24th day (the Septuagint's) is 1573's *vigesimoquarto* (canvas 553, hOCR) as well as
  1738's (`data/review/jer1-52-draft-fixes.md`); 1554 not checked for it.
- **Margins.** 1738's lettered footnotes are Castellio's margin glosses where 1573's OCR shows its margins (48 of 156
  found by a script; the OCR reads margins poorly, so the rest is unverified, not absent); 1:12 *a amygda-…* (canvas 519,
  image seen), 7:18 *Iunonem* in 1573 (hOCR) and already in 1554's margin (search API, canvas 452). None of Jeremiah's
  footnotes cites the first edition (no *1. ed.*).

**Ezekiel in 1554 and 1573 (phase 2 notes search, 2026-12-08).** From the notes reader (`data/review/ezek1-48-phase2/notes.md`). 1554 = MDZ bsb10196330: hOCR of canvases 848–853 (no page image seen); 1573 = bsb10141277: hOCR of canvases 554–630 (Ezekiel = canvases 558–600; no page image seen). 1738 leaf 985 seen.
- Misprints of 1738 against 1554 (final audit, 2026-12-17; page images seen, crops in sources/archive/crops/): 8:11 1738 *suumquemque* one word, 1554 *ſuum quemq;* (canvas 491); 33:25 1738 *epulabamini*, 1554 *epulabimini* (canvas 506); 36:36 1738 *conferam* as read, 1554 *conſeram* (canvas 508). Read in 1554's OCR only (no image): 8:2 *ſupra cuius laterum formam ignis erat, infra latera erat forma ſplendoris* (as 1738, the reverse of the Hebrew: Castellio's); 24:4 *offas*, 24:6 *iacta for-te*; 45:19 *quatuor aræ altaris cornua*; 46:14 *olei tertia hinis*.
- **Annotations.** 1554 prints *IN EZECHIELEM* from the foot of canvas 848 (after *IN LAMENTA[TIONES]*) to 853 (OCR page numbers 393–402; canvas 849 a diagram of the chariot), on 1:5 and 1:10 (genders and numbers, the arrangement of the four faces on the whole chariot, *Hasmal* = *ēlectrum* "cum nihil de eo certius haberemus", then read with the alphabet reversed as Christ), 3:3, 14:22, 15:2, 16:53, 17:6, 19:3, 19:7, 19:10, 20:5, 20:29 (*Bamah*), 21:10, 21:25–27, 24:7, 26:18, 26:21, 29:7 (his emendation to העמקת), 31:3, 31:11 (*Deum gentium vocat Cyrum regem Persarum, Assyrii regni eversorem*), 32:18, 33:32, 37:5, 38:2 (Josephus's equivalents for Gomer, Togarmah, Meshech and Tubal; **ends *Sed quale sit hoc de Gog & Magog oraculum, ego nescio. Hæc quidem nondum euenisse suspicor***) and the temple of chapters 40–48 (he gives plans, *ichnographia*; avoids *canna mensoria* for *decempeda*). 1573 prints the same annotations under the chapters (the wording matches 1554's where compared; no word-by-word collation). 1738's asterisks reach only some of them (none reported at 14:22, 19:3–10, 20:5, 20:29, 32:18, 33:32; not checked on the page).
- **The *G.* … *H.* marks are Castellio's own.** 1573 prints them as 1738 does: 20:15 *G. L. eis H.* (canvas 574), 40:43 *G. Supra easdem mensas … interius atrium.* and 40:44 *H. Erant extra portam interiorem G. duo H. coenacula* (canvas 589), 43:7 *Homo G.vides H.* (canvas 596; all hOCR). The Septuagint has the roof of 40:43, 40:44's *two* chambers and 43:7's *you have seen*. 38:6's mark in the candidates file is not Ezekiel's: the same words stand in the OCR of 1738 (line 71035) and 1750 (line 74092) in Judith 2; leaf 985 (38:6) seen, no mark.
- **Readings the same in 1573.** 28:14 *in sacro Dei monte positus ita es, vt sis Deus* (canvas 580), 27:15 *Rhodii* (1738's footnote *Secutus sum Græcum, alioquin Dedan bis poneretur*; 1573's margin not found in the OCR), 40:49 *decem gradibus* with the margin *Lat.* (canvas 589; 1738's footnote *Lat. octo.*: the Vulgate has eight steps). 38:6 reads *Galatiam* in both (Gomer, by Josephus's equivalent in the annotation).
- **1738's 152 lettered footnotes**: 29 of them found as lettered margins in 1573's OCR; none cites the first edition. Unverified: 24:23 *vide cap. 31* and 24:26 *Id factum est cap. 31* (read as a reference to 33:21–22; the numbering not checked).
- **A *G.* … *H.* pair in 1573 that 1738 prints without its marks (2026-12-08, proofreader p4 and Claude).** 41:3: 1573 (canvas 592, hOCR from the scratchpad copy; no page image) prints *ostii latitudinem G.vtriusque humeri H.septenis*; 1738 prints the same words, *ostii latitudinem vtriusque humeri septenis* (leaf 990 lines 35–36, seen by p4; `text/orig/EZK.usfm`), without the marks. So *vtriusque humeri* is Castellio's Greek reading and 1738 dropped the signs, here and at no other place found in Ezekiel. The edition's text has the words (their reading is the Greek's: the Hebrew has no *both*); a note in the form of the four proposed (20:15, 40:43, 40:44, 43:7) would fit, **for Nathan**; not added.

**Daniel in 1554 and 1573 (phase 2 notes search, 2026-12-09).** From the notes reader (`data/review/dan1-12-phase2/notes.md`). 1554 = MDZ bsb10196330: hOCR of canvases 853-866 (no page image seen); 1573 = bsb10141277: hOCR of canvases 601-614 (Daniel = 601-611, Susanna 612-613; no page image seen). 1738 leaf 1002 (the line of 3:1) seen.
- Read in 1554's OCR in the final audit (2026-12-17; no image seen): 7:25 *ad tempus & tempora & dimidium temporis* (canvas 524), where 1738 prints *ad tempus et tempora ad dimidium* (a 1738 misprint); 8:9 *in auſtrum atque Occidentem* (canvas 524) and 10:6 *oculis ignearum facium* (canvas 525), as 1738 (Castellio's own readings; the Hebrew has east at 8:9).
- **Annotations.** 1554 prints *IN DANIELEM* on canvases 861-862 (OCR page numbers 419-420; *IN OSEAM* follows) with five lemmas: 3:15 *Quod si tamen adhuc protinus* (an unfinished sentence, as Luke 13:9), 3:25 *Quorum quartus formam habet Deo nati similem* (*Deo natus* stands for *Deus aut divinus*, as *homine natus* for *homo*; the witch of Endor's *deos ascendentes*), 4:17 *Haec res decreto vigilum* (the angels' deliberation about Nebuchadnezzar, as in 1 Kings 22), 6:5 (those who persecute the pious attack their religion when they cannot fault their conduct) and 11:17 (*Facietque ut mulierem*: Antiochus the Great gives Cleopatra to Ptolemy Epiphanes; the *rector* is the Roman people; Seleucus Philopator and Antiochus Epiphanes follow), **ending: *Quae sequuntur, ego non intelligo* ... *Itaque & haec, & septimum Danielis caput, & alia in Vatibus innumera omittimus, ne caecutiamus*** (an admission, as at Ezekiel 38:2). 1573 prints the same five under the chapters (canvases 605, 606, 608, 611; wording matches where compared, no word-by-word collation). 1738's asterisks without a note (3:15, 3:93, 4:17, 6:5 in the transcription) stand at four of the five; 11:17's was not looked for.
- **The marks.** Castellio's *G.* ... *CHAL.* (the return to the Chaldee, the book's Aramaic part, 2:4-7:28) and *G.* ... *H.*: 1573 and 1738 print *G. L.* before the Greek insertion at 3:23 (1738's 3:24, canvas 603/leaf 1003), *CHAL.* at its end (our 3:24; 1573 canvas 604), *G.* ... at 3:30 (1738's 3:98, canvas 605) with *CHALD.* centred above chapter 4 (1738 leaf 1006 col. 0 line 10 in the read lines, 1573 canvas 605; **`text/orig/DAN.usfm` lacks it**), and *G.* ... *H.* at 7:9 (canvas 608). At 3:1 1573 (canvas 603 hOCR) has a *G.* beside the drop capital and *CHAL.* after *vndevigesimo*; **1738's page (leaf 1002, seen) has *CHAL.* and no *G.***. Brenton's Greek (Theodotion's text; sources/parallel/lxx/files/66-DAGgrcbrent.usfm) has the eighteenth year at 3:1 where Castellio has the nineteenth (**his source for the number unverified**), has 3:97's *all the Jews* (his 3:30 *G.*), and lacks 7:9's *that horn made war against the saints* (which is 7:21's; the Old Greek was not seen).
- **Readings the same in 1573.** 5:2, 5:11, 5:13, 5:18 *avus* and 5:22 *nepos* where the Aramaic, the Vulgate and the Greek have father and son (1573 canvases 606-607, hOCR): Castellio's own, with no annotation.
- **Margins.** 1738's lettered footnotes (leaves 1005-1020) are 1573's margins where its OCR shows them: *b annos* (4:16), *a expalluit* (5:6), *a hoc est homo* (7:13), *a Christum* (beside 9:25, canvas 609), *a Alexander* (8:5, 8:21), *a Xerxes* and *h Berenice* (chapter 11); the rest not found in the OCR (unverified, not absent). None cites the first edition.
- **Not Daniel's.** The candidates file's 3:90 (*G. Halleluia. H.*) is a Psalm's, from the raw OCR; its 13:1 *G. L.* is Susanna's.

**Hosea in 1554 and 1573 (phase 2 notes search, 2026-12-09).** From the notes reader (`data/review/hos1-14-phase2/notes.md`). 1554 = MDZ bsb10196330: hOCR of canvases 529-533 (the text of Hosea, found by the search API) and 862 (the annotations); 1573 = bsb10141277: hOCR of canvases 614-620 (Hosea = 614 foot to 620 head). No page image seen.
- **Annotations.** 1554 prints *IN OSEAM* on canvas 862 (after the end of *IN DANIELEM*, before *IN IOELEM*), nineteen lemmas: 5:9 *Ostendente me* (a participle for a verb, with Ps 69), 6:11 *Tu quoque Iudaee, compara tibi messem* (the imperative for the future), 7:8 *panis depsititius, non inversus*, 8:12, 8:13, 9:4, 9:5, 9:8, 9:13, 10:9 (Gibeah: Israel punishing Benjamin, both guilty), 10:11, 12:1, 12:2, 12:5 (*Et ibi cum eo collocutus*: he reads עמנו "with us" as עמו "with him", *nam ita postulat haec historia*, citing the Greek), 12:6, 12:10, 13:2 (*Qui hominem immolauerint*), 13:13 and 14:3 (*Accipe bonum*: *gratiarum actionem, quam tibi nos pro tauris libabimus*) (1738's verse numbers). 1573 prints the same under the chapters (canvases 616-619; wording matches where compared, no word-by-word collation). **1738's nineteen asterisks without a footnote stand at exactly these nineteen places** (`data/review/hos1-14-transcription.md` item 6), as Daniel's four did: they mark the annotations 1738 leaves out.
- **Margins: the Christian readings are Castellio's.** 1738's footnotes *b) Christiani* (1:10), *c) Messiam*, *d) scilicet captiuitatis*, *e) christianitatis, nam Iezrael diuinum semen significat* (1:11) and *q) cum Christo, qui tertio die reuixit* (6:2) are 1573's margins (*a Christiani*, *b Messiam*, *c scilicet captiuitatis*, the fourth unlettered in the OCR, canvas 614; *a cum Christo*, canvas 616) and already 1554's (*a. Christi[ani]*, *d. Christia[nitatis]* canvas 529, *a cum Christo* canvas 531; hOCR). 1573's letters start at *a*, 1738's at *b)* (it has no *a)*). About twenty of 1738's seventy lettered notes were found as 1573 margins by a word search (*Ier.43*, *Iudic*, *sibimet*, *mannam*, *defectioni* …); the rest not found in the OCR (unverified, not absent).
- **12:14's *1. edit.* note.** 1738's footnote *p) itaque eum ipsius sanguine perfundet, eique reddet ipsius probrum eius Dominus. 1. edit.* (leaf 1029) gives the literal Hebrew sense (the Vulgate's *sanguis ejus super eum veniet, et opprobrium ejus restituet ei Dominus suus*) against the text *itaque ille eum capitaliter foedeque puniet, ac remunerabitur, ut dignus est*, which **1554 (canvas 533) and 1573 (canvas 619) already print** (hOCR; *perfundet* has no hit in either by the search API). So *1. edit.* is presumably 1551, as Isaiah's three *1. ed.* notes, and Castellio's paraphrase dates from 1554 or earlier; **1551 not checked (unverified)**. The first such note found outside Isaiah.
- **Readings the same in 1554 and 1573.** 12:4 *angelum dimicando vicit, sibi flebiliter supplicantem* (the angel weeps and begs Jacob, where the moderns have Jacob weep; 1554 canvas 532, 1573 canvas 618); 13:14 *ero tua pestis, o mors: ero tua lues, o Orce* with the Hebrew's *I will be* (1554 canvas 533, 1573 canvas 619 with the margins *1.Cor.15.55* and *Heb.2.14*); 14:2 *labrorum nostrorum tauros* (1554 canvas 533).
- No *G.*, *L.* or *H.* marks in Hosea (1738; none seen in 1573's OCR).

**Joel in 1554 and 1573 (phase 2 notes search, 2026-12-09).** From the notes reader (`data/review/joel1-3-phase2/notes.md`). 1554 = MDZ bsb10196330: hOCR of canvases 533-535 (the text of Joel, found by the search API) and 862 (the annotations); 1573 = bsb10141277: hOCR of canvases 620-622 (Joel = 620, under the end of Hosea and the head *IN TOTVM IOELEM* with an *Argumentum*, to 622, where Amos begins). No page image seen.
- **Annotation.** 1554 prints *IN IOELEM* on canvas 862 (after *IN OSEAM*, before *IN AMOSVM*) with one lemma, 1:6 *Potens & innumerabilis gens*: Castellio calls the locusts a nation, as Proverbs 30 the ants and conies a people, and Virgil the bees (*Georgics* 4, the line *Magnanimosque duces, totiusque ex ordine gentis / Mores, & studia, & populos, & praelia dicam* quoted). 1573 prints it as *ANNOTATIO.* under chapter 1 (canvas 620). **1738's one asterisk without a footnote (1:6, after *meam*) stands at this lemma**, as Hosea's and Daniel's do.
- **Margins.** All twelve of 1738's lettered footnotes (*t)*-*z)*, *a)*-*g)*, leaves 1030-1032) are 1573's margins (canvases 620-621, hOCR; 1573 letters each page from *a*, 1738 continues Hosea's alphabet). Cross-references in 1573's margin: *Act.2.17* at 2:28, *Rom.10.13* at 2:32, *Apoc.14.15* beside 3:11-13, *Matt.24.29* and others at 2:10.
- **Readings.** 1:13 *ministri Dei mei* in 1554 (canvas 533) and 1573 (canvas 620), where 1738 prints *Dei mel* (1738's misprint, read on its page; `data/review/joel1-3-transcription.md` item 7). 3:13 *Immittite* (plural) in 1554 (canvas 535) and 1573 (canvas 621), where 1738 prints *Immitte* (1738's, or its editor's, singular; the Hebrew is plural). 2:23 *dabit enim vobis doctorem ad iustitiam* (a teacher, the Vulgate's reading of מוֹרֶה, where modern Bibles have the early rain) in 1554 (canvas 534) and 1573 (canvas 621). 3:10 *cudite vomeres vestros in enses* (1573 canvas 621, 1554 canvas 535).
- **Verse numbers.** 1573 numbers the verses with the same clause shifts as 1738 at 2:2 (*dies nubilus*), 2:6 (*tanquam*), 2:8 (*neque de*), 2:16 (*indicite conuentum*), 2:19 (*En ego*) and 2:32 (*Siquidem*), and keeps 2:28-32 in chapter 2 and three chapters, as the KJV (not the Hebrew's 3:1-5 / 4:1-21). At 3:15-16 it sets 16 at *cum tamen Ioua suis erit fiducia* (canvas 621), as Wikisource, where `text/orig/JOL.usfm` places 1738's 16 at *et Ioua ex Sione* by sense (no numeral visible on 1738's page). 1554's verse numbering not checked.
- No *G.*, *L.* or *H.* marks in Joel (1738; none seen in 1573's OCR).

**Amos in 1554 and 1573 (phase 2 notes search, 2026-12-09).** From the notes reader (`data/review/amos1-9-phase2/notes.md`). 1554 = MDZ bsb10196330: hOCR of canvases 535-538 (the text of Amos, found by the search API) and 862-863 (the annotations); 1573 = bsb10141277: hOCR of canvases 622-626 (Amos = 622 to the head of 626, Obadiah following). No page image seen.
- **Annotations.** 1554 prints *IN AMOSVM* on canvases 862-863 (after *IN IOELEM*, before *IN ABDIAM*) with four lemmas: 4:12 *Compone te in occursum Dei tui* (since punishment has not made you better, you seem to want to fight God: then make ready to meet him); 5:25 *Num mihi uictimas* (*Quod uos annis quadraginta defendi, non id feci propter uestra sacrificia, quippe cum nulla adhuc faceritis*: the question read as a denial that Israel sacrificed in the desert); 6:3 *A se triste tempus amouent* (*Voluptati indulgent, & iniusti sunt*); 6:12 *Num per rupes, &c.* (*Tam absurde facitis, quam si quis rupes bubus aret*: plowing rocks, where modern Bibles divide the Hebrew to read "plow the sea with oxen"). 1573 prints the same four as *ANNOTATIO.* under chapters 4 (canvas 623), 5 and 6 (canvas 624; wording matches where compared, no word-by-word collation). **1738's four asterisks without a footnote (4:12, 5:25, 6:3, 6:12) stand at exactly these four lemmas.**
- **Margins.** 1738's lettered footnotes (leaves 1033-1039, *h)* to *i)*) are 1573's margins (canvases 622-625, hOCR), all found by the OCR but *r) oracula fundere* (7:16; unverified, not absent); 1554 has them too where looked (*e sicut*, *f a me*, canvas 538). Among them 9:3 *Leuiathan, hoc est, balæna* on *serpens* (the Hebrew there has "serpent", not Leviathan). Cross-references in 1573's margin include *Actor.7.42* at 5:25 and *Actor.15.16* (OCR *Ator.15.10*) at 9:11-12.
- **Readings the same in 1554 and 1573.** 5:26 *vestri regis umbraculum ... signumque vestrorum simulacrorum* (the "tent" of the old versions, where modern Bibles read the gods' names Sakkuth and Kaiwan; 1554 canvas 537, 1573 canvas 624); 7:14 *bubulcus, & caprificarius* (1554 canvas 537, 1573 canvas 625); 8:2 *corbis aestiua ... Venit exitus* (1554 canvas 537, 1573 canvas 625); 9:7 *Palaestinos ex Cappadocia, & Syros ex Cyrene* (1573 canvas 625); 9:12 *vt possideant Idumaeorum omniumque a me denominatarum gentium reliquias* with the Hebrew's Edom (1554 canvas 538, 1573 canvas 625), where Castellio's Acts 15:17 follows the Greek. 4:3 *Armonam* (1554 canvas 536). 5:24 *Fluat vt aqua ius* (1573 canvas 624), the *vt* lost at the edge of 1738's scan.
- **Verse numbers.** 1573 agrees with 1738's placements at 2:11 (*& ex vestris filijs*), 6:9 (*vt si*), 8:5 (*Ecquando*) and 8:12 (*& à septentrionibus*), but sets **6:3 at *an potius eorum fines*** (canvas 624), as 1750, where `text/orig/AMO.usfm` places 1738's 3 at *qui a se* by sense (the margin cut on 1738's scan).
- No *G.*, *L.* or *H.* marks in Amos (1738; none seen in 1573's OCR).

**Obadiah in 1554 and 1573 (phase 2 notes search, 2026-12-09).** From the notes reader (`data/review/obad1-phase2/notes.md`). 1554 = MDZ bsb10196330: hOCR of canvases 538-539 (the text of Obadiah, found by the search API) and 863 (the annotation); 1573 = bsb10141277: hOCR of canvas 626 (the head *IN TOTVM ABDIAM* with an *Argumentum*, the whole text and its *ANNOTATIO.*, then Jonah's head and *Argumentum*). No page image seen.
- **Annotation.** 1554 prints *IN ABDIAM* on canvas 863 (after *IN AMOSVM*, before *IN MICHAEAM*) with one lemma, 1:16 *Ut enim potaueritis in meo sacro monte*: as the Edomites rejoiced and feasted on Zion when Jerusalem fell, so the nations in turn *potabuntur, hoc est, delebuntur*, swallowed without a trace, while on Zion some escape; God destroys the other nations but only punishes Israel (*quam sententiam in Amosi 9. declaratam inuenies*); the Hebrew reads word for word *Potabunt cunctas gentes*, to be taken as a passive, like Christ's *Nunquid accendunt lucernam* for *accenditur* and *Non ponunt vinum nouum* for *ponitur*. 1573 prints it as *ANNOTATIO.* under the text (canvas 626; wording matches where compared). **1738's one asterisk without a footnote (1:16, before *Vt enim*) stands at this lemma**, as in Hosea, Joel and Amos.
- **Margins.** All five of 1738's lettered footnotes (*k)*-*o)*, leaves 1039-1040) are 1573's margins *a*-*e* (canvas 626, hOCR); 1554 has *a* (*Vide Ierem.49*) and *b* (*pro puluinis …*) on canvas 538, the rest not looked for. 1554 and 1573 also print *In Idumeos* / *Ier.49(.14)* at 1:1 and 1573 *Esa.29.15* beside 1:7-8, which 1738 does not print. The call of *k) vide Ierem. 49, 16* stands after 1:4's *inquit Ioua* in all three printings (Jer 49:16 is 1:4's parallel).
- ***Abdiae oraculum.*** 1554 (canvas 538) and 1573 (canvas 626) set *Abdie oraculum.* on a line of its own above the drop capital of *Sic dicit*, as 1738 does (`data/review/obad1-transcription.md` item 3).
- **Readings.** 1:6 *At quam peruestigati sunt Esaini* in 1554 (canvas 538) and 1573 (canvas 626, *At quàm*), where 1738 (and Wikisource) print *Ad quam*: 1738's misprint, or its editor's. 1:9 *ô Theman* in 1554 (canvas 538), as 1738, against 1750's and Wikisource's *Themam* (1573's OCR *Theunan*). 1:17 *suas possessiones* in 1554 (canvas 538; 1573's OCR *tuas*, presumably *ſuas* misread). 1:16 *potabuntur gentes omnes* in 1554 and 1573 (his passive, as the annotation explains).
- **Verse numbers.** 1573 numbers all 21 verses as the KJV (canvas 626), with 17-21 where `text/orig/OBA.usfm` placed them by sense on 1738's cut margin (17 *At in monte*, 18 *eritque Iacobeorum*, 19 *Possidebunt*, 20 *istius autem*, 21 *existentque*). 1554's verse numbering not checked.
- No *G.*, *L.* or *H.* marks in Obadiah (1738; none seen in 1573's OCR).

**Jonah in 1554 and 1573 (phase 2 notes search, 2026-12-09).** From the notes reader (`data/review/jonah1-4-phase2/notes.md`). 1554 = MDZ bsb10196330: hOCR of canvases 539-540 (the text of Jonah, found by the search API) and 863 (the annotations' pages); 1573 = bsb10141277: hOCR of canvases 626-628 (the head *IN TOTVM IONAM* and its *Argumentum* on 626, the text 627-628, Micah from 628). No page image seen.
- **No annotation on Jonah.** 1554's *IN ABDIAM* is followed directly by *IN MICHAEAM* (canvas 863); 1573 prints no *ANNOTATIO.* in Jonah (canvases 626-628). 1738 prints no asterisk in Jonah, consistent with its asterisks marking only Castellio's annotations.
- **Margins.** 1738's two lettered footnotes, *p) ne nos tamquam insontis interfectores punias* (1:14) and *q) hoc est, Deum, qui alioquin esset erga eos clemens* (2:8; leaf 1041), are 1573's margins (canvas 627) and 1554's (canvas 539). 1573's margin also has headings (*Ionam mittit Ioua Niniuen*, *Ionas Iouam precatur*, *Niniuitae poenitentiam agunt*) and cross-references: *Matt.12.40*, *16.4*, *Luc.11.30*, *1.Cor.15.4* beside 1:17's three days and nights; *Psal.119* at 2:2, *Psal.69.2* at 2:5; *Matt.12.41*, *Luc.11.32* at 3:5-7; *Ioel.2.14* at 3:9; *Ierem.18.11* at 3:10; *Psal.86.5*, *Ioel.2.13* at 4:2 (canvases 627-628, hOCR; places by the OCR's line positions). 1554 has *Matt.12*, *Ier.18*, *psal.85* and two *Ioel* references in its margins (canvas 539).
- **Readings the same in 1554 and 1573** (the KJV's verse numbers). 1:3 and 4:2 *in Ciliciam* for Tarshish (as in every book of his; 1573's *Argumentum*: *Ad Niniuen vates missus, in Ciliciam fugiens*); 1:17 *ingentem piscem* (his Matt 12:40 has *ceti*, from the Greek); 3:3 *vrbs diuinae magnitudinis* (the Hebrew's "great to God"); 3:4 *post quadraginta dies* (not the Septuagint's three); 4:6-10 *cucurbitam* (the Septuagint's gourd, not the Vulgate's ivy; 1573's *Argumentum*: *Cucurbitula, vermis*). 2:6 *et tu meam scilicet vitam, Ioua mi Deus, ab interitu extrahes?*: the psalm's rescue made part of Jonah's despairing question, after 2:4 *Scilicet (inquiebam)*; 1573 prints the question mark (canvas 627), 1554's OCR a colon (canvas 539; unverified on the page). 4:3-4 *melius est. At Ioua* in 1554 (canvas 539) and 1573 (canvas 628), where 1738 prints *melius est, At*.
- **Numbering.** 1554 (canvas 539) and 1573 (canvas 627) follow the Hebrew at the seams, as 1738: chapter 1 runs on to *et in eo piscis ventre Iouam Deum suum precatus est his verbis:*, chapter 2 is the psalm (1573 numbers it 1-8), chapter 3 begins *Tum piscis*. 1573 numbers the verses with 1738's divisions at 1:2 (*& aduersus*), 1:11 (*Cur istud fecisti?*), 3:2 (*& Ioua Ionae iterum*) and 3:3/3:4 (*Erat autem Niniue*); it sets 1:8 at *Expone nobis* and 1:14 at *Quaesumus te*, where `text/orig/JON.usfm` placed 1738's by sense (the margin hidden in the gutter or cut), and 2:4 at *cum aqua*, 2:5 at *& terrae* (1573's and 1738's chapter 2). The psalm is set as running prose in 1573, as in 1738. 1554's verse numbering not checked.
- No *G.*, *L.* or *H.* marks in Jonah (1738; none seen in 1573's OCR).

**Micah in 1554 and 1573 (phase 2 notes search, 2026-12-09).** From the notes reader (`data/review/mic1-7-phase2/notes.md`). 1554 = MDZ bsb10196330: hOCR of canvases 540-542 (the text of Micah) and 863 (the annotations); 1573 = bsb10141277: hOCR of canvases 628-631 (the head *IN TOTVM MICHAEAM* and its *Argumentum* on 628, the text to 631, Nahum following on 631). No page image seen.
- **Annotations.** 1554 prints *IN MICHAEAM* on canvas 863 (after *IN ABDIAM*, before *IN NAHVMVM*) with five lemmas: 2:4 *Perditi sumus, &c.* (a long paraphrase of 2:4-13: the people's lament, the hearers who want glad prophecies, God's threats because they have become his enemies, *hoc enim significat surgere in hostem*; then the promise to the good: after the exile *Dux autem vester erit Messias ... in quo capite erit Ioua ipsius pater: quoniam & in filio pater, & in patre filius est*); 3:6 (no lemma in the OCR of either printing: *Nam malis quidem calamitatem, falsisque vatibus caecitatem & oraculorum vacuitatem denuncio*); 5:1 *Iam impressionem facies in hostes, tu puella Sion* (*Israelitae (qui sunt Christiani) vincent Gogum & Magogum*; Christ the judge of Israel beaten and crucified; *Hoc loco significat Micheas Messiam, quod ad humanitatem attinet, nasciturum Bethleheme: quod ad diuinitatem autem, non esse nasciturum, quippe qui sit sempiternus*); 5:3 *Itaque dedet eos* (God abandons the Jews, who rejected Christ, *donec mater Ecclesia (sic enim vocatur & Apoc. 12.) Christum pariat*, that is, until the gospel reaches the gentiles; then they return *ad Christianos, qui veri sunt Israelitae*; Luke 21 and Romans 11 cited); 5:5 *Erit autem is* (*Videlicet Messias, pax*; *Assyrius* any enemy, with Virgil's *Alter erit tum Tiphys, & altera quae vehat Argo Delectos heroas*, *Eclogues* 4.34-35). 1573 prints the same five as *ANNOTATIO.* under chapters 2, 3 (canvas 629) and 5 (canvas 630; wording matches where compared, no word-by-word collation). **1738's five asterisks without a footnote (2:4, 3:6, 5:1, 5:3, 5:5) stand at exactly these five lemmas.** No annotation on chapter 7 in either printing, so the faint mark a 1738 reader saw at 7:9 (*in lucem*) is not an asterisk.
- **Margins.** All twelve of 1738's lettered footnotes (*r)*-*e)*, leaves 1043-1046) are 1573's margins (canvases 628-631, hOCR; 1573 letters each page from *a*); 1554 has them too where looked (*a scilicet oues*, *b Sion omnium Christianorum sedes*, canvas 541). Among them *x) Sion omnium christianorum sedes* (4:8) and *a) impia: nam impius fuit Amri. 3 Reg. 16, 16* (6:16). Note *e)* (7:10): 1573 reads *perinde ac si ... a Ioua destitutus*, so 1738's *destiturus* is 1738's misprint. Note *z)* (6:14): 1573's OCR suggests a singular (*faemina ... si pepererit*) where 1738 has *feminae ... pepererint* (unverified). Cross-references in 1573's margin: *Ezec.12.27* (OCR) and *Soph.3.3* beside 3:10-11, *Ier.26.18* at 3:12 (Jeremiah quotes Micah 3:12), *Esa.2.1* at 4:1, *Soph.3.19*, *Dan.7.14*, *Luc.1.33* at 4:6-7, *Matth.2.6* and *Ioan.7.42* at 5:2, *Num.22.5* and *23.7* at 6:5, *Deut.28.38* and *Agg.1.6* at 6:15, *Matt.10.36* at 7:6 (canvases 629-631; places by the OCR's line positions). 1554's margins have *Ezech.22*, *Soph.3*, *Ier.26*, *Esa.2*, *Ioan.7* and others (canvas 541).
- **Readings the same in 1554 and 1573.** 1:10-15 the towns' names with their senses carried into the Latin (*apud Bethaphram in puluere*, *Saphiris ... turpiter*, *Marothenses ob bonum amissum*, *domos Axibenses ... fallaces*; 1554 canvas 540, 1573 canvas 628); 5:2 ***Bethlehema** Ephrata, quae es praefecturarum Iudaeae minima* (1554 canvas 541, 1573 canvas 630), so **1738's *Bethlehena* is 1738's misprint**; 6:16 *Amriana instituta* with the capital (1554 canvas 542, 1573 canvas 631; 1738 *amriana*, 1750 *omriana*), where his Kings call Omri *Ambris*; 7:18 *Quis tibi par Deus est?* in 1573 (canvas 631), as 1738, against 1750's *es*.
- No *G.*, *L.* or *H.* marks in Micah (1738; none seen in 1573's OCR).

**Nahum in 1554 and 1573 (phase 2 notes search, 2026-12-09).** From the notes reader (`data/review/nah1-3-phase2/notes.md`). 1554 = MDZ bsb10196330: hOCR of canvases 542-543 (the text of Nahum) and 863-864 (the annotations); 1573 = bsb10141277: hOCR of canvases 631-632 (the head *IN TOTVM NAHVMVM* with its *Argumentum* and chapter 1 on 631, chapters 2-3 on 632, Habakkuk from 633). No page image seen.
- **Annotations.** 1554 prints *IN NAHVMVM* at the foot of canvas 863, its last lemma at the head of 864 (before *IN HABACVCVM*), three lemmas: 2:5 *Recordatur suorum nobil.* (the king of Nineveh, hearing of the enemy, sends his nobles to the walls; they hurry, but find the siege engines ready, and the city is taken by enemies entering through the river mouths); 3:14 *Vade per lutum* (*Abibis in exilium, & ibi seruies in figulina*); 3:16 *Explicabunt se bruchi* (*Abibunt tui, vt solent auolare bruchi*). 1573 prints the same three as *ANNOTATIO.* under chapter 2 and *ANNOTATIONES.* under chapter 3 (canvas 632). **1738's three asterisks without a footnote (2:5, 3:14, 3:16) stand at exactly these three lemmas.**
- ***bruchi* and *tauri scarabei* (3:15-17).** 1554 prints *bruchorum more consumet. Esto tam copiosa quam bruchi ... explicabunt se bruchi* and the margin *c vt conficiuntur & pereunt bru[chi]* (canvas 543); 1573 prints *taurorum scarabeorum more ... tauri scarabei ... explicabunt se tauri scarabei* and the margin *c vt conficiuntur & pereunt tauri scarabei* (canvas 632), as 1738 (and Wikisource's *scarabaeorum*); **the annotation's lemma stays *Explicabunt se bruchi* in 1573**. So the word was changed after 1554 in the text and the margin but not in the annotation: by Castellio (in a copy for a later edition) or by 1573's editor, **unverified** (1551 not checked). Joel 1:4's *taurus scarabeus* (settled) not compared with 1554.
- **Margins.** All eighteen of 1738's lettered footnotes (*f)*-*b)*, leaves 1047-1049) are 1573's margins (canvases 631-632, hOCR); 1554 has them too where looked (canvases 542-543). 1573's *d calamitatibus* (1:8) shows 1738's *calamiratibus* to be 1738's misprint. Among them *p) Nabuchodonosoris* (2:3: the attacker of Nineveh named as Nebuchadnezzar) and *m) Chaldaeo*, *n) Chaldaeum adloquitur* (1:12, 1:14). Cross-references in 1573's margin: *Esa.52.7*, *Rom.10.15* at 1:15 (1554 *Esa.52*, canvas 542), *Esa.13.1* (OCR) near 2:11, *Ezech.24.9* and *Habac.2.12* at 3:1 (1554 *Ezec.23*, *Habac.2*, canvas 543), *Esa.47.5* at 3:5.
- **Readings the same in 1554 and 1573.** 1:1 *liber oraculi Nahumi Elcesei* (1554 canvas 542, 1573 canvas 631); 2:7 *& Husaba abigitur in exilium*, a name (with the margin *e regina*; 1573's chapter summary *Husaba exilium*), where modern Bibles read "it is decreed" (1554 canvas 543, 1573 canvas 632); 3:8 *populosa Diospolis* for No-amon (Thebes; 1573's chapter summary *Diospolis iam diruta iacens*; the Vulgate has *Alexandria*, Brenton's Septuagint *meris Ammon*; where Castellio took the Greek name is unverified; his Ezekiel 30:14 has *Diospolim* too).
- No *G.*, *L.* or *H.* marks in Nahum (1738; none seen in 1573's OCR).

**Habakkuk in 1554 and 1573 (phase 2 notes search, 2026-12-09).** From the notes reader (`data/review/hab1-3-phase2/notes.md`). 1554 = MDZ bsb10196330: hOCR of canvases 543-544 (the text of Habakkuk, found by the search API; Zephaniah from 544) and 863-864 (the annotations); 1573 = bsb10141277: hOCR of canvases 633-634 (the head *IN TOTVM HABACVCVM* with its *Argumentum* on 633, the text to 634, Zephaniah following on 634). No page image seen.
- **Annotations.** 1554 prints *IN HABACVCVM* on canvas 864 (after *IN NAHVMVM*, before *IN ZACHARIAM*: **no annotation on Zephaniah or Haggai**), six lemmas: 1:7 *Orto ex ipsa eius iure* (*Ea sibi vendicauit imperium, nec ex alterius autoritate pendet*), 1:9 *Faciem habentes* (*omnia aduentu suo perurentes*), 1:12 *Eum ad puniendum fundasti* (*Ideo tanta potentia Assyrium fulsisti, ut eum gloriose perdas*: Assyrian for the Chaldean, as printed), 2:6 *Contra teipsum magnam, &c.*, 2:11 *Lapis ex pariete occlamabit*, 2:16 *Vomitus infamis* (which goes on to explain 2:17: *crudelitatis, qua usus es in Libanum, hoc est, in Israelitas* ... *Vocat homines, beluas* ... *Libaniam crudelitatem dicens*). 1573 prints the same six as *ANNOTATIONES.* under chapter 1 (canvas 633) and chapter 2 (canvas 634; wording matches where compared, no word-by-word collation). **1738's seven asterisks without a footnote stand at the six lemmas and at 2:17's *Libania***, the word the last annotation explains (`data/review/hab1-3-readers/reader-01.md`; 2:17's asterisk read from damaged type). 1738 also prints 1:9's annotation as its footnote *d)*, as 1573 prints it twice (margin and annotation).
- **Margins.** All fourteen of 1738's lettered footnotes (*c)*-*k)*, *a)*-*h)*, leaves 1049-1051) are 1573's margins (canvases 633-634, hOCR); 1554 has them too where looked (*a pateris*, *acceptam*, *Vide Deut*, *Pharaon[e]*, canvases 543-544). Among them 3:4 *b) legem. vide Deut. 33.* (the horns read as the law), 3:11 *d) Iosuae iussu*, 3:13 *e) Pharaonem* (chapter 3 read of the Exodus and the conquest). Cross-references in 1573's margin: *Act.13.41* (OCR *Al.13.41*) at 1:5; *Ioan.3.36*, *Heb.10.38*, *Rom.* (OCR *Rom.2.1*, presumably 1:17) and *Galat.3.11* at 2:2-4 (1554 *Ioan.*, *Rom*, *Heb. 10*, *Galat.3*, canvas 544); *Ezech.24.9*, *Nah.3.1* at 2:12; *Iudic.3.8* at 3:7 (*Chusanis*); *Psal.11* at 2:20.
- **Readings the same in 1554 and 1573.** 2:4 *iustus fide sua viuet* with the Hebrew's *his* (where Castellio's Romans 1:17 and Hebrews 10:38 follow the Greek's *Iustus autem fide uiuet*); 2:5 *vinum fallit hominem audacem*, the Hebrew's *wine* (modern Bibles follow the Qumran commentary's *wealth*; 1554 canvas 544, 1573 canvas 633); 3:1 *Habacuci vatis precatio ad defensiones* (Shigionoth rendered as a word, as Psalm 7's *Defensio*; 1554 canvas 544, 1573 canvas 634); 2:17 *Nam te Libania crudelitas obruet* (1554 canvas 544, 1573 canvas 633).
- **Verse numbers.** 1573 numbers chapters 1-2 as 1738 and the KJV; in chapter 3 it sets a *3* at *O Ioua tuum opus* (the second half of the KJV's 3:2) and *4* at *Deo sancto* (the KJV's 3:3), the rest not followed (the OCR misses numerals there). 1554's verse numbering not checked.
- No *G.*, *L.* or *H.* marks in Habakkuk (1738; none seen in 1573's OCR).

**Zephaniah in 1554 and 1573 (phase 2 notes search, 2026-12-09).** From the notes reader (`data/review/zeph1-3-phase2/notes.md`). 1554 = MDZ bsb10196330: hOCR of canvases 544-546 (the text of Zephaniah, found by the search API) and 864 (the annotations' page); 1573 = bsb10141277: hOCR of canvases 634-636 (the head *IN TOTVM SOPHONIAM* and its *Argumentum* on 634, the text 634-635, Haggai from 636). No page image seen.
- **No annotation on Zephaniah.** 1554's *IN HABACVCVM* is followed directly by *IN ZACHARIAM* (canvas 864); 1573 prints no *ANNOTATIO.* in Zephaniah; 1738 prints no asterisk in it.
- **Margins.** All nineteen of 1738's lettered footnotes (*i)*-*s)*, *t)*-*b)*, *c)*, *d)*, leaves 1052-1054) are 1573's margins (canvases 634-635, hOCR; 1573 letters each page from *a*, and calls 1:6's long note with an asterisk) and 1554's where looked (canvases 545-546: *Et qui falsa docent ...*, *obstupe[scatur]*, *aliena oc[cupantes]*, *mercatu ce[lebris]*, *acutissi[me]*, *murorum*, *in captiui[tatem]*, *cedrinis edificijs*, *oratione*, *e gens*, *erga te*, *h tuis*). **1738's *c) ergat.* (3:17) is *erga te* in both** (1573 *& erga te*, 1554 *erga te*): 1738's misprint, as the reader took it. The long note on 1:6 (*Et qui falsa docent, et qui docentur, et qui Baalem simul et Iouam, et qui neutrum colunt, sunt puniendi. Vnus Ioua colendus*) reads 1:4-6 as Baal worshipped beside the LORD. 1573's margin also has *Amos 5.11* (1:13), *Ier.30.7*, *Ioel.2.11*, *Amos 5.18* (1:15), *Ezech.7.19* (1:18), *Es.34.11* (2:14), *Infra 3.8* (1:18), *Ezec.22.27*, *Mich.3.11* (3:3).
- **Readings the same in 1554 and 1573.** 1:5 *vt per regem quoque suum iurent*, the Hebrew's *their king* where modern Bibles read Milcom (1554 canvas 545, 1573 canvas 634); 1:11 *Eiulate Molaris habitatores* (the Mortar; 1573's chapter summary *In Molaris incolas*); 2:14 *coruorum voce* (the Septuagint's and the Vulgate's raven; 1573 canvas 635); 3:8 *ad diem quo tandem surgam* (1554 canvas 545, 1573 canvas 635); 3:10 *Phusaea puella* (the Hebrew's *my dispersed* read as a people, the margin *gens*; 1573 canvas 635).
- **Verse numbers.** 1573 sets its verse 3 at *perimam & aereas volucres* (canvas 634), as 1738 (the KJV's 1:3 begins a clause earlier, `data/review/zeph1-3-transcription.md` item 3); its other verse starts agree with 1738's where compared (canvases 634-635). 1554's verse numbering not checked.
- No *G.*, *L.* or *H.* marks in Zephaniah (1738; none seen in 1573's OCR).

**Haggai in 1554 and 1573 (phase 2 notes search, 2026-12-09).** From the notes reader (`data/review/hag1-2-phase2/notes.md`). 1554 = MDZ bsb10196330: hOCR of canvases 546-547 (the text of Haggai, found by the search API) and 864 (the annotations' page); 1573 = bsb10141277: hOCR of canvases 636-637 (the head *IN TOTVM HAGGAEVM* and its *Argumentum* on 636, the text to 637, Zechariah following on 637). No page image seen.
- **No annotation on Haggai** (1554 canvas 864: *IN ZACHARIAM* follows *IN HABACVCVM*; none in 1573; no asterisk in 1738).
- **Margins.** 1738's one lettered footnote, *e) carissimum et coniunctissimum.* (2:23, *pro annulo*; leaf 1056), is 1573's margin *a charissimum & coniunctissimum* (canvas 637) and 1554's (canvas 547). 1573's margin also has *Deu.28.38*, *Mich.6.15* at 1:6 (1554 *Deut.28*), *Heb.12.* (OCR *Heb.12.5*, presumably 12:26) at 2:6, *Ecc.49.13* at 2:23 (1554 *Eccl. 49*: Ecclesiasticus on Zerubbabel as a signet).
- **Readings the same in 1554 and 1573.** 2:6 *Propediem erit cum ego caelum ...* without the Hebrew's (and the Greek's) *once*, the word Hebrews 12:26-27 argues from (Castellio's own Hebrews has *Adhuc semel*; 1554 canvas 546, 1573 canvas 636); 2:7 *ita ut auide ueniant gentes omnes*: the nations coming eagerly, neither the Vulgate's *desideratus cunctis gentibus* nor the modern Bibles' treasure (1554 canvas 546, 1573 canvas 636); 1:11 *inuexique siccitatem* (1573 canvas 636, as 1738, where 1750 prints *inuexitque*).
- **Verse numbers.** 1573 numbers chapter 1 as 1738 (5 *Hanc ob rem*, 6 *Aduertite*, 13 *quem Ioua eorum Deus*, 14 *Et Haggaeus*, 15 *Igitur excitauit ... anno Darij regis secundo*, no 16; canvas 636) and sets **2:5 at *nam ego vobis adsum***, where the edition follows the KJV (*quemadmodum*; `data/review/hag1-2-transcription.md` item 3, the margin unseen on 1738's page). 1554's verse numbering not checked.
- No *G.*, *L.* or *H.* marks in Haggai (1738; none seen in 1573's OCR).

**Zechariah in 1554 and 1573 (phase 2 notes search, 2026-12-09).** From the notes reader (`data/review/zech1-14-phase2/notes.md`). 1554 = MDZ bsb10196330: hOCR of canvases 547-551 (the text of Zechariah) and 864 (the annotations); 1573 = bsb10141277: hOCR of canvases 637-643 (*IN ZACHARIAM* and its *Argumentum* on 637, the text to 642, the annotations on 641-643). No page image seen.
- **Annotations.** 1554 prints *IN ZACHARIAM* on canvas 864 (after *IN HABACVCVM*, before *IN MALACHIAM*), five lemmas: 11:17 *Heu pastorem stultum* (he reads האולי, *foolish*, as in 11:15, for the Hebrew's האליל, *worthless*); 14:5 *Comitantibus eum sanctis* (*In Hebraeo est, Comitantibus te. Sed melius legisse uidetur uetus*: he follows the old version against the Hebrew, as the modern Bibles do); 14:6 *Non erit chara dies aut concretio* (no alternation of day and night); 14:7 *Vespertino tempore erit lux* (citing the Sibylline Oracles, book 2); 14:18 *Illi uero clade afficientur* (Egypt, watered by the Nile, is not threatened with drought). 1573 prints the same five, 11:17 as *ANNOTATIO.* under chapter 11 (canvas 641), the others as *ANNOTATIONES.* under chapter 14 (canvases 642-643); wording matches where compared (OCR, no word-by-word collation). **1738's three asterisks without a footnote** (11:17, 14:5, 14:6) stand at three of the lemmas; none reported at 14:7 or 14:18.
- **Margins.** 24 of 1738's 28 lettered footnotes on Zechariah (leaves 1056-1065) are seen as 1573's margins in the OCR (canvases 637-642); the other four (*bello carentibus*, *scilicet Israelitis*, *capta est vrbs*, *oues*) not seen in the OCR, not looked for on the page. 1554 has the same where looked (canvases 548, 551). Among them **5:3 *hunc locum verti, vt potui, non enim intelligo*** (1554 canvas 548, 1573 canvas 638): Castellio's admission that he did not understand the verse (as Daniel 11:17's annotation); and two Christian readings, 2:8 *Loquitur autem Christus*, 9:11 *agni paschalis, qui Christus est*. 1573's cross-references: *Mat.21.5*, *Esa.62.11* (9:9), *Mat.27.9* (11:13; OCR *Mar.*), *Ioan.19.37* (12:10; 1554 *Ioan. 19*), *2.Par.35* (12:11, Josiah's mourning), *Mat.26.31*, *Mar.14.27* (13:7), *Luc. 1.78* (3:8, the Branch, where the Vulgate has *Oriens*).
- **Readings the same in 1554 and 1573.** 8:6 *etiam mihi uidebitur arduum* as a statement, where every version asks (1554 canvas 549, 1573 canvas 640); 6:10 *ex Holdaianis, Tobianis, & Idaianis* (the men as families) and 6:14 *Helemus, Tobias, Idaias* (1554 canvas 548, 1573 canvas 639), the Hebrew's two names for the same men; 5:6 *haec eorum species*, the Hebrew's *their eye* where modern Bibles follow the Greek's *iniquity* (1554 canvas 548, 1573 canvas 639); 12:10 *ita ut me, quem confixerint, intueantur, & de eo plangant* (the Hebrew's *me*; 1554 canvas 550, 1573 canvas 641); 14:5 *comitantibus eum sanctis omnibus* (1554 canvas 551); 6:7's last clause at the start of 6:8 (*Cumque illae terram perambulassent*, 1573 canvas 639).
- No *G.*, *L.* or *H.* marks in Zechariah (1738; none seen in 1573's OCR).

**Malachi and the end of the prophets in 1738 (phase 1, 2026-12-09).** From the page reader (`data/review/mal1-4-readers/reader-01.md`;
`data/review/mal1-4-transcription.md`), 1738's page images, leaves 1065–1068.
- **Four chapters**, as the KJV and unlike the Hebrew and the Vulgate (three): 1738 prints *CAPVT IIII.* on 1067 col. 1 at *ADuentat enim dies*. Its 1:3
  begins at *Atqui Iacobum amaui* (the KJV's a clause later). 1573 and 1554 not yet compared for Malachi (the notes search will).
- **No break between the prophets and the Apocrypha.** After Malachi's last words (*et adficiam orbem exitio.*, 1068 col. 1 line 8) 1738 prints only a band of
  fleurons across the page, then *ESDRAE LIBER IIII.* on the same leaf: no *FINIS*, no colophon, no notice separating the Apocrypha; 1068's running head already
  reads *ESDRAE*, and the lettered footnotes run on across the seam (Malachi's *a)*, *b)* on 1067, 4 Esdras' *c)* on 1068). Whether 1554 and 1573 place 4 Esdras
  here too, or mark the books off, is unverified. (Answered below: they place it here, on purpose.)

**Malachi in 1554 and 1573 (phase 2 notes search, 2026-12-09).** From the notes reader (`data/review/mal1-4-phase2/notes.md`). 1554 = MDZ bsb10196330: hOCR of canvases 551-553 (the text of Malachi; 4 Esdras from 553) and 864 (the annotations); 1573 = bsb10141277: hOCR of canvases 643-645. No page image seen.
- **4 Esdras follows Malachi in both, and Castellio says why.** 1554 prints *ESDRAE LIBER IIII* and an *Admonitio ad Lectorem* straight after Malachi's last words (canvas 553); 1573 prints *ADMONITIO AD LECTOREM de IIII. Libro Esdræ* on the same page as Malachi's end (canvas 644), 4 Esdras from 645. The *Admonitio* (1573's OCR): the book survives only in Latin, but in a diction that makes him suspect it went from Hebrew into Greek and then into Latin, or was written in Greek by a Hebraizing author; he made it more Latin than the Latin he had, and *cum ceteris vatibus, quippe vatem, coniunximus, vt omnes in vno corpore habeantur*: he joined it to the other prophets, as a prophet, so that all are in one body; its author calls it the second, but it is to be called the fourth, as is usual. This is why 1738 runs from Malachi into 4 Esdras with no break (above). 1554's *Admonitio* text not compared word for word. In 1554 the annotations likewise run *IN MALACHIAM*, then *IN ESDRAE LIB. IIII* (canvas 864).
- **Annotation.** One lemma, 2:15 *Quod si unus fecit*: *Abrahamus, qui unus est parens uester, ut supra dictum est, duxit quidem peregrinam in matrimonium, Hagarem Aegyptiam: sed id fecit instinctu Dei, nec ideo fuit in priorem uxorem perfidus* (1554 canvas 864; 1573 *ANNOTATIO.* under chapter 2, canvas 644). 1738's one asterisk without a footnote (2:15, before *Quod si vnus fecit*) stands at it.
- **Margins.** Seven of 1738's eight lettered footnotes on Malachi are seen as 1573's margins in the OCR (canvases 643-644; *p) sacerdotis descriptio* not seen); 1554 has two of them where looked (canvas 552). 1573's cross-references: *Rom.9.13* (1:2-3), *Leuit.26.14*, *Deut.28.15* (2:2), *Mat 11.10*, *Mar. 1. 2*, *Luc. 7.27* (3:1), *Zach.1.* (3:7), *Luc. 1.78* (4:2), *Mat. 17.12*, *Mar. 9. 11*, *Luc. 1. 17* (4:4-6).
- **Readings.** 2:16 *Qui odit, repudiet, inquit Ioua* (divorce permitted, with the Vulgate's *Cum odio habueris, dimitte* and the Septuagint, where modern Bibles have *I hate divorce*) in both (1554 canvas 552, 1573 canvas 644). **Two places where 1573 (and 1738) revise 1554:** 2:15 1554 *quid unus ille diuinam progeniem quaerens* → 1573 *quorsum allegatur unus ille, qui diuinam progeniem quaerebat* (canvases 552, 644); 4:6 1554 *& parentum animos liberis, & liberorum animos parentibus reconciliet* → 1573 *qui & parentum animos ad natos, & natorum animos ad parentes conuertat* (canvases 553, 644). Whether 1556 already has the later wording is not checked.
- **Numbering.** 1573 has four chapters (*CAPVT IIII.* at *Aduentat enim dies*, canvas 644) and sets 1:3 at *Atqui Iacobum amaui* (canvas 643), as 1738. 1554 has *CAPVT III* at *Ego mittam* (canvas 552) and the OCR reads *CAPVT III.* again before *Aduentat enim dies* (canvas 553), presumably IIII (not seen on the page).
- No *G.*, *L.* or *H.* marks in Malachi (1738; none seen in 1573's OCR).

### 1738's long ſ read again, and names spelled two ways (seen 2026-12-19)

- **1738 prints ſ where the read lines had f** (`data/review/longs-orig-fixes.md`; each word enlarged from
  `sources/archive/crops/1738-page-<leaf>.jpg`, compared with a sure ſ and f nearby): Ezekiel 22:15 *ſordibus* (leaf 967),
  24:6 *ſorte* (970), 30:23 *ſauciorum* (977), 35:8 *ſauciis* (982); Sirach 36:28 *conſidenti* (805); 4 Esdras 14:31 *ſorte*
  (1091); 1 Maccabees 1:7 *adſectatores* (1096); 1 Samuel 16:15 *adſectatores* (339). So 1738 agrees with 1554 and 1573 at each
  place checked there (Sirach 36:28, 4 Esdras 14:31, 1 Maccabees 1:7): these were the readers' slips, not 1738's.
- **And ff where the read lines had ſſ**: Ezekiel 24:4 *offas* twice (leaf 970), the ligature's crossbar through both stems.
- **Not decidable on this scan**: Ezekiel 35:15 *ſias* or *fias* (leaf 982, the letter joined to the i); `text/orig/` keeps
  *sias* until another copy is seen.
- **Names in two forms, in Castellio's own editions** (MDZ hOCR, searched 2026-12-19; not seen as images): 1573 has 1 Macc
  *Ioppem* (canvas 687) beside *Ioppen*, *Iaribi* at 14:29 (canvas 686) beside *Ioaribo* at 2:1 (670), *Chasleu* in 2 Macc 1
  (688) beside *Casleu* (696), and 2 Macc 14:19 *Matthathiam* (canvas 700, divided *Mattha-thiam*) where 1554 has *Mattathiam*
  (canvas 605): there 1738 follows 1573. 1554 has 1 Macc *Carnaim* (580) and *Carnai* (581), and *Chasleu* (593–594). Judith
  4:5 *Betomæſtæ* (1554 canvas 292, 1573 canvas 340) beside 15:5 *Batomaſthaim* (1554 canvas 299) or *Betomaſthaim* (1573
  canvas 347; 1738 *Bætomasthaim*). Ezekiel 47:17 *Hazarenon* and 48:1 *Hazerenane* in both (1573 canvases 599–600, 1554
  515–516). The edition keeps every form (`data/review/audit-open-questions.md`).

### What the 1573 edition says about itself

Read 2026-11-06 in the BSB copy (MDZ bsb10141277: OCR of canvases 1–24, 740–750 and 961–1026; canvas 8 on the page image).

- **Title pages:** the Bible *ex Sebastiani Castalionis postrema recognitione* (canvas 7); the New Testament, which has its own title page, *ex eiusdem postrema castigatione* (canvas 747). These are the only places it claims a last revision.
- **Where the Apocrypha stand** (2026-11-13, MDZ full-text search, canvas numbers; not yet checked page by page):
  - Tobit (330–338) and Judith (339–340) after Ezra–Nehemiah (306–328).
  - Wisdom and Ecclesiasticus (457–481) after the Song of Songs (446) and before Isaiah (485 on). The errata on
    canvas 948 list them in that order: Psalms, *Sap.* XVII, *Eccl.* XXXIII, Isaiah.
  - Baruch (517–519) by Jeremiah; Susanna (612–613) within Daniel.
  - 3–4 Esdras (645–660) and the Maccabees (669–698) after Malachi (643–646). (Corrected 2026-12-16, hOCR: 645–661 is 4 Esdras alone,
    then the Josephus history from 661; 3 Esdras is at 320–329, after Nehemiah. See "4 Esdras in 1554, 1573 and 1738".)
  - Then the Josephus history, the colophon (746) and the New Testament (747).

  So most of them are interspersed, roughly in the Vulgate's order, and only Esdras and the Maccabees stand between
  the Testaments. Whether 1551 has the same order is not checked.
- **Colophons:** *Basileae, excudebat Petrus Perna, anno salutis humanae M.D.LXXIII mense Augusto* after the Old Testament and the Josephus supplement (canvas 746), and *Basileae, apud Petrum Pernam, mense Augusto M.D.LXXIII* at the end (canvas 1019).
- **A memorial to Castellio** on the back of the title page (canvas 8): *Christo Servatori. Lemano Caelo invisus, Rauraco maxime gratus, illius inclementia dira passus, huius charitate mire complexus, sub Christi tandem crucem dura duriter durans, Deo et Patri coronandus vixit*: hated under Geneva's sky, warmly loved by Basel, he suffered the one's harshness and was embraced by the other's charity.
- **Castellio's own front matter:** the dedication to Edward VI (canvases 9–15), *Ad lectores admonitio* (16–17), which ends with his promise to go on correcting the translation (*deinceps, volente Deo, dabimus operam, ut si quid erratum … cognoverimus, id … corrigamus*), and *Quae via sit recta ad intelligendas sacras Scripturas* (18–19).
- **Testimonials,** *Iudicia doctorum virorum de Bibliis Castalionis* (canvases 20–21): Andreas Hyperius, Fadrique Furió Ceriol, a letter from Melanchthon to Castellio, a letter of 1562 from the Englishman Christopher Carlile to Castellio, and Laurence Humphrey. Letters addressed to Castellio suggest that whoever compiled the edition had his papers; that is an inference, not something the book says.
- **No preface by Perna or an editor:** nothing says where the "last revision" came from, who prepared it, or what changed. The front matter, the start of the New Testament and the end of the volume were all searched.
- The BSB copy has a later owner's handwritten note on an endpaper (canvas 6), legible in the OCR only in part; it names the editions of 1551, 1554, 1556 (*ab eod[em] recognita*) and 1573, and cites Alsted.

### Where the "last revision" came from: what the sources say (searched 2026-11-06)

- **Buisson** (*Sébastien Castellion*, 1892, vol. 2, appendix pp. 307–308 and 358–360; archive.org `sebastiencastell02buisuoft`) lists the 1573 Perna Bible (*postrema recognitione*, 1446 + 404 columns) without discussing where its text came from. He notes that both 1556 and "Perna, 1572" [the 1573 Bible] print only an asterisk at Rom 9:12, where the suppressed annotation stood. His list of separate New Testaments: Oporinus 1551 and 1553, Ludwig Lucius September 1556 (with the annotations), then posthumous Cologne 1564, Basel 1567, Venice 1571 and s.l. 1573 (the last four only from Draudius), Perna's Latin–French New Testament of 1572 ("the French corrected by Minus Celsus"), and a Venice [?] 1583 New Testament *ex ejusdem postrema castigatione*.
- **USTC** lists two 1572 Latin New Testaments titled *Novum Jesu Christi testamentum interprete Sebastiano Castalione. Ex postrema eiusdem castigatione*: one per Peter Perna (no. 678361, 7 copies), one ex officina Johann Oporinus (his successors; no. 678360, 2 copies). These are the earliest uses of the "last revision" label found: the revised New Testament was in print, under Perna's and Oporinus's successors' names, a year before the 1573 Bible. No digital copy of either was found (MDZ has none; the VD16 catalogue sits behind a bot check). A bookseller's description of the 1572 Perna Latin–French New Testament (VD16 ZV 28179 or ZV 228179) says its Latin was edited by Lelio Sozzini; that is unverified, and Lelio died in 1562.
- **Perna** printed other Castellio texts from his papers: the *Dialogi IV* (1578) from manuscript transcriptions, and an undated Psalter with Proverbs, Ecclesiastes and Wisdom *ex versione et postrema castigatione* (Buisson). So "postrema castigatione" was Perna's label for Castellio texts he printed after the author's death.
- **Not found:** any statement, by Perna or a modern scholar, that Castellio left a corrected copy of the Bible, or who prepared the 1572–73 text. Likely places: Guggisberg's biography (*Sebastian Castellio 1515–1563*, 1997; English 2003), studies of Perna's press (L. Perini, *La vita e i tempi di Pietro Perna*, 2002), and the 1572 New Testaments themselves, if a scan can be found (or requested from a holding library).

## Castellio's life, works and the reception of the Bible (read 2026-11-13)

For the front matter (`docs/front-matter.md`). Sources: Buisson, *Sébastien Castellion* (1892; archive.org
`sebastiencastell01buisuoft`, `…02…`, OCR; cited I:1 = vol. I p. 1); Castellio's *Defensio suarum translationum
Bibliorum* (Basel, Oporinus 1562; e-rara 10241269, pp. 1–18 read on the page images); Beza's *Responsio ad defensiones*
(1563; e-rara 859334, dedication and pp. 30–32); the front matter of 1573 (cached hOCR, canvases 7–21, 948, some on the
images); the prefaces in 1738, 1747 and 1750 (archive.org OCR; 1738 pp. 1–3 of Bünemann's preface on the images);
Zahnd, "Tolerant Humanists?" (Brill 2018, full text); Gomez-Géraud's *Avant-propos* to *Sébastien Castellion: des
Écritures à l'écriture* (2013, full text); Mahlmann-Bauer's Verfasserlexikon article (galley, castellio.unibe.ch);
Kaegi, *Castellio und die Anfänge der Toleranz* (1953). Guggisberg's biography (2003) was reached only as its table of
contents and chapter abstracts (ch. 4, "The Bible Translations", pp. 49–72); Eskhult (2012) and Gomez-Géraud (AJFS
2015) only as abstracts or reviews.

**Life.**
- Born 1515 at Saint-Martin-du-Fresne in the Bugey (then Savoy) (Buisson I:1–2; 1573's anonymous note *natione
  Sabaudus*).
- At Lyon, c. 1535–40, at the Collège de la Trinité, where he began writing his name *Castalio* (Buisson I:16–27;
  Mahlmann-Bauer).
- Boarded in Calvin's house at Strasbourg from May 1540 (I:103).
- Régent of the Geneva school, sworn 5 April 1542 (I:141–142).
- Refused the ministry (1543–44), chiefly because he would not hold the Song of Songs to be sacred; Calvin's
  certificate praises his work (I:195–199). Left Geneva in 1544 (I:233).
- At Basel from 1545, probably corrector for Oporinus, poor; Calvin later accused him of stealing firewood, and he
  answered that he had gathered driftwood from the Rhine in flood (I:240, 248–249; Kaegi 5–6).
- Master of arts 1 August 1553 and teacher of Greek at Basel from 1553 (I:260; Mahlmann-Bauer: called May 1553).
- *De haereticis an sint persequendi* (March 1554, as "Martinus Bellius", false imprint Magdeburg) after Servetus's
  burning at Geneva (27 October 1553) (II:1–2, 363).
- Accused before the Basel council in November 1563 on charges drawn from Beza; died 29 December 1563, aged 48, before
  the hearing; buried in the cathedral cloister (II:257–264). The 1573 Bible's anonymous note gives the same day and
  age.
- **How he died** (Buisson II:263 and notes): a long illness, which some called heart disease and others a wasting
  disease, put down to privation, study and overwork. Then a persistent fever with violent stomach pains. He seemed
  to recover on a milk diet, relapsed, and died within days. His friend the physician Theodor Zwinger (*Theatrum
  vitae humanae*) wrote *atrophia correptus, quam assiduis studiis, curis et vigiliis, addo etiam vini abstinentia
  contraxerat … cum lenta febre … tandem cal. Jan. ad Dominum migravit*, dating the death 1 January 1564. A letter to
  Bullinger (31 January 1564) says some thought him worn out more by grief of mind than by illness.
- **Why he left Geneva**: besides the Song of Songs, his doubt about Christ's descent into hell (Mahlmann-Bauer;
  Kaegi 10), and his public attack on the ministers on 30 May 1544 (Buisson I:211).
- ***Contra libellum Calvini*** (written 1554 against Calvin's defence of Servetus's execution; printed 1612), art.
  77, in Buisson's French (II:44): "Tuer un homme, ce n'est pas défendre une doctrine, c'est tuer un homme. Quand les
  Genevois ont tué Servet, ils n'ont pas défendu une doctrine, ils ont tué un homme." The Latin, read on the page image of the 1612 printing
  (sig. E1v; archive.org `contralibellumca00cast`, scan n83, Princeton Theological Seminary copy; also
  `8D6957INV8584FA`, Bibliothèque Sainte-Geneviève): *Hominem occidere, non est doctrinam tueri, sed est hominem
  occidere. Cum Genevenses Servetum occiderunt, non doctrinam defenderunt, sed hominem occiderunt.* It answers
  Calvin's art. 77, *jubeantur Reges pietatis doctrinam suo patrocinio tueri*. The title page: *Contra libellum
  Calvini in quo ostendere conatur haereticos jure gladii coercendos esse*, no place or printer, dated *M.D.LCXII*
  (a misprint for 1612). Modern critical edition: Uwe Plath, *Contra libellum Calvini* (Geneva: Droz, 2019,
  Cahiers d'Humanisme et Renaissance 160), not seen. Gomez-Géraud
  (*Avant-propos*) notes that Maria d'Arienzo uses this "formule devenue fameuse" to warn against anachronism.
- **Romans 9**: his annotation against predestination was cut from the 1554 Bible by the Basel censors; only an
  asterisk stands there in 1556 and 1573; restored in 17th-century editions (Buisson II:56–58). Beza demanded that the
  first edition be destroyed (Mahlmann-Bauer).

**Works** (Buisson's bibliography, II:341–380): *Dialogi sacri* (1543–45, enlarged later; a Latin school reader into
the 18th century: Buisson I:152, Mahlmann-Bauer); *Jonas* in Latin hexameters (1545); *Moses latinus* (1546);
*Psalterium* (1547); *Biblia* (1551, revised 1554, 1556); *La Bible nouvellement translatée* (Basel, Hervagius, 1555);
*De haereticis* (1554); *Contra libellum Calvini* (written 1554, printed 1612); *Defensio suarum translationum* (1562);
*Conseil à la France désolée* (October 1562); *De arte dubitandi et confidendi, ignorandi et sciendi* (manuscript of
his last year, Rotterdam; first printed in full 1981, Mahlmann-Bauer); editions and translations of Greek authors.

**The translation's aims, in his words.**
- 1551 dedication to Edward VI (1573 canvas 9): *operam dedi, ut fidelis, et latina, et perspicua esset haec
  translatio … Sed perspicuitatis et fidelitatis potissimam rationem duximus*; style is the thing's clothing, *et nos
  sartores sumus*.
- The same dedication is a plea against persecution (canvases 11–14): *spirituale bellum terrestribus armis geri*
  is absurd; *multos iudicasse paenituit, iudicium suspendisse non paenituit*.
- *Admonitio* (canvases 16–17): the G/L/H marks; names of plants and animals not to be taken as certain; readers may
  skip his notes and use *nuda translatione*; when he writes that he does not understand a place, he means it; asks
  readers to tell him of errors (*admoneto nos amice*) and promises to yield to a better translation.
- *Defensio* p. 9: about sixteen years earlier (so c. 1546, not 1542), seeing Latin taught in Christian schools from
  largely obscene authors, he wanted a translation *latiniorem … nec non fideliorem et magis perspicuam … ex qua posset
  eadem opera pietas cum Latino sermone disci*.
- *Defensio* p. 12: because some took offence at *lotio* and *genius*, he put *baptisma*, *baptizare* and *angelus*
  back in the New Testament *ultimae editionis* (the Old was already printed). Matt 18:17 *dicito Reipublicae* became
  *Dicito Ecclesiae* (p. 11).
- The *Moses latinus* (Basel, Oporinus, August 1546) has on its title page *Videbis, lector, Mosem nunc demum et
  latine loquentem et aperte* (Buisson II:355, his transcription of the title).
- *Defensio* pp. 15–17: *Res enim dictat Spiritus, verba quidem & linguam loquenti aut scribenti liberam permittit*;
  the apostles hebraized from habit, so a translator need not keep their Hebraisms.
- The French Bible (*La Bible nouvellement translatée*, Basel, Hervagius, March 1555): dedicated to Henri II, for
  readers without Latin, in everyday French; not reprinted, unlike the Latin (Mahlmann-Bauer col. 6); Henri Estienne
  mocked its French (Engammare, Ascona 2015 abstract).
- 1573's anonymous note says he began the translation at Geneva in 1542 and finished it in 1550. That start date
  conflicts with the *Defensio*'s "about sixteen years" and with Mahlmann-Bauer ("from 1546"); the front matter avoids
  it.

**Reception.**
- Beza's 1556 *Annotationes* (quoted in the *Defensio* pp. 13–14) warned that *pro Christianis Ciceroniani
  evademus*.
- The Geneva New Testament of 1560 (preface 10 October 1559) called Castellio an *instrument choisi de Satan* (Buisson
  II:251); Castellio's own Latin for the charge: *selectum Satanae instrumentum* (*Defensio*, preface).
- Beza's *Responsio* (1563) attacked *collegium* for *synagoga* (p. 30) and approved the return to church words:
  *factum ipsius laudo quod illa reposuerit, et genios illos suos eiecerit* (p. 31).
- Praise printed in 1573 and 1750 (*Iudicia doctorum virorum*): Melanchthon (*recta et elegans oratio*), Furió
  Ceriol, Hyperius, John Cheke and Martin Bucer at Cambridge (via Christopher Carlile's letter of 1562), Laurence
  Humphrey (*alibi Cicerones, hic Scoti et Barbari erimus?*). Conrad Gesner's *Bibliotheca* (Buisson II:289).
- Modern scholars warn against the "apostle of toleration" picture inherited from Buisson and Zweig (Zahnd p. 371;
  Gomez-Géraud), and against calling him a programmatic Ciceronian (Zahnd).

**The Leipzig editions and their prefaces.**
- Gottfried Vockerodt, rector at Gotha, revived the New Testament for schools (Frankfurt, 1694/95, with his
  *Dissertatio de pretio et usu singulari Bibliorum Lat. Castellionis*, reprinted in 1738). His method: one boy
  reads the vernacular aloud, the rest follow the Latin.
- Christoph Woll, *Dissertatio critica de eo quod pulchrum est …* (Leipzig 1728, revised for 1729 and 1738): the
  hostility of Calvin and Beza came above all from his stand against persecuting heretics; for the young, *et pietatem
  et Romanae linguae veneres eadem addiscent opera*.
- Bünemann's preface (1738 pp. 1–8; dated Minden 1734): he read the Bible with his Minden pupils, a classmate reading
  two chapters a day in German while the others followed the Latin; finding that every later edition had copied 1573's
  errors, he got the 1551 folio and restored readings from it, admitting nothing not found in some edition of
  Castellio (pp. 2–3, page images). He calls Castellio *vir latinissimus*.
  - His specimens of the restored places (1738 preface, read in the OCR only, 2026-11-18, `sources/archive/1738/text.txt`
    lines 505–560): Gen 42:36 *nusquam* from 1551 for 1573's *numquam*; Exod 8:19 *occalluit animo* from the first
    edition for 1573's *occaluit* and the Leipzig printers' *occultavit* (he compares the LXX ἐσκληρύνθη and Castellio's
    *occallebant* at Acts 19:9); Exod 34:11 *Pherezaeos, Hevaeos* added after *Hettaeos* from the first edition (missing
    in 1554, 1573 and later); Deut 28:61 *superetis* (1551) for *superarit*; Deut 31:19 *eis in os inferas* (1551,
    1554) for 1556 and 1573's *eis in eos inferas*; 3 Kgs 6:7 *advectum* (1551) for *avectum*; 1 Chr 18:4 *corripuitque
    currus* (1573) corrected to *corrupitque* (1551, 1554); 4 Kgs 22:14 *Asaias* as in v. 12 and the Hebrew. At Deut
    23:14 he keeps *avertatur* for *aversetur*, as Castellio's own usage. Names of men and places, he says, are wrong in
    almost every edition, chiefly in Kings, Chronicles and Ezra, and he corrected them from the first edition and the
    Hebrew. The settled Gen 42:36, Exod 8:19 and 34:11 have his readings.
- J. M. Gesner's essay in the Gotha New Testament of 1747 is in German, on the same method, which he used at the
  Thomasschule in Leipzig (§13).
- 1750 has no editor's preface: it prints the 1551 dedication and the *Iudicia*. 1715 prints only Castellio's own
  prefaces; 1681 and 1758 have none.
- In 1755, 800 copies of the New Testament were sent for the schools of Siberia (Buisson II:288, citing the
  *Hannoverisches Magazin*, 1763).

## Still to find out

- **1573** (Perna, *postrema recognitione*): found 2026-11-06 at MDZ (bsb10141277) and collated with 1556 the same day (`data/calibration/scans.md`). It is 1556 revised further: some 30–60 word changes (*incredulitatem → infidentiam*, *orbis → mundi*, *corpore → carne*, *sonat → interpretatur*, *dipondio → duobus assariis*), all carried by 1681, 1726–27 and 1758. Whether Castellio made them (as the title says) or Perna's editor did is still open: the edition has no preface saying (see “What the 1573 edition says about itself”). The Castellio correspondence (e.g. the Castellio Correspondence Project) or studies of Perna's press may say whether Castellio left a corrected copy.
- **Acts–Revelation:** compared with 1556 by OCR (2026-11-06). Wikisource follows the early wording there. Acts was collated against 1573 by OCR on 2026-11-07 (`data/calibration/acts1573.md`): about 92 places where Wikisource has the early line with 1715/1747/1750 (*synagoga → collegium*, *templum → fanum*, *homine natus → filius hominis*, *lavari → baptizari*, *hic sermo → hæc oratio*) and about 62 where it stands alone. Read on the page images in stage 2 (2026-11-09): see “Acts in 1573 against the early wording” above.
- **Why the Leipzig printings (1745, 1750, 1760) went back to the early wording:** Bünemann's preface (1745) should say. Not yet read.
- **Printers and editors** of 1681, 1697, 1715, 1726–27 and 1758, from their title pages.
- **Purpose statements** in the prefaces: Castellio's own (1551 dedication, 1554 and 1556 prefaces), Bünemann's (1745), and Gesner's essay (1747). Not yet read.
