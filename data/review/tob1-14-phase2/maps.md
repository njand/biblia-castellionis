# Tobit, phase 2: the Vulgate's, the Septuagint's and the WEB's numbering mapped to 1738's

*2026-12-09. Brief: `MAPS.md` here. Decision 90: Tobit keeps 1738's own numbering (329 verses and the opening paragraph as 1:0), so
1738's ids are the targets, as the KJV's are for the other books. Rows written: `Tob` in `data/versification/vulgate.map.tsv` (1 `=`
row and 99 shifts), `lxx.map.tsv` (1 + 90) and `web.map.tsv` (1 + 88; its old row "numbered as the KJV (assumed …)" replaced in
place). Nothing else edited. Rows generated from a per-verse table (scratch script, outside the repo) and compressed to the fewest
contiguous runs; each note gives the first words of the source verse and of 1738's verse.*

## Method

Every chapter read side by side: 1738's verse (`text/orig/TOB.usfm`) beside the Clementine Vulgate, the WEB (English) and Brenton's
Greek (`sources/parallel/<key>/Tob.tsv`). The WEB and Brenton translate the same Greek and agree verse for verse except where noted below,
so each Greek seam was read in the WEB and checked in Brenton's Greek wherever their verse ends differ.

Rule used for each source verse: **the 1738 verse where its content begins**; but where only a few opening words (a speech tag, a
subordinate clause, the tail of the previous sentence) fall at the end of the 1738 verse before and the bulk lies in the next, the
next. Examples: Vulgate 1:13 *Et quoniam memor fuit Domini … dedit illi Deus gratiam* → 1:8 (*gratiam conciliauit*), not 1:7; Vulgate
1:22 *At ubi nuntiatum est regi, jussit eum occidi* → 1:21; WEB/Brenton 3:15 *and that I never polluted my name … I am the only
daughter of my father …* → 3:17. Where the opening is a full sentence of its own, it decides (Vulgate 3:10 *Numquid et occidere me
vis* → 3:8; Brenton 8:8 *ἀμήν* → 8:10).

No verse is left out as unaligned (`-`): every source verse has a place where its content begins in 1738. The cost is that some source
verses carry content that 1738 spreads over several verses (listed below), which a note can point to.

## The Vulgate (Clementine)

**Recension**: the Vulgate's own (Jerome's), 298 verses: shorter than Castellio in the narrative (no Sennacherib story, no Amos 6:6
complaint, no Hebrew prayer forms), longer in the passages Castellio marks *L. … H.* (he took them from it: 2:13–17 Job, 6:16 and
6:19–20 the three nights, 7:10–14, 8:4–6, 9:2, 11:9–11, 11:14 the dog, 11:16–19, 12:19). 99 shift rows.

Judgment calls (all in the rows' notes):
- 1:1–2 (*Tobias ex tribu … cum captus esset in diebus Salmanasar*) → 1:0, the opening paragraph.
- 3:5 (*magna judicia tua*) → 3:6 (*cuius tot tamque veræ sunt rationes*); 3:23 (*Sit nomen tuum … benedictum*), which has no
  counterpart, → 3:18, the end of Sara's prayer.
- 4:23 (*Noli timere … pauperem quidem vitam gerimus, sed multa bona habebimus si timuerimus Deum*) → 4:25 (few-words rule).
- 7:10 (*Hic ego hodie non manducabo … nisi … promittas mihi dare Saram*) → 7:9, Tobias's request, which 7:10 *Qua re audita
  Raguel* answers as the Vulgate's 7:11 *Quo audito verbo* does; its wording is 1738's 7:16 (*cibum ego non capiam … quin*).
- 9:4–5 cross: Vulgate 9:4 (father counts the days) → 9:5, 9:5 (Raguel's oath) → 9:4.
- 10:9 (*pater meus et mater mea modo dies computant*) → 10:9 by content, though it answers Raguel's 10:8 (= 1738 10:10).
- 12:4 (*ut roges eum … medietatem*) → 12:4, between the two places 1738 speaks of the half (12:2, 12:5).
- 13:20 (*Beatus ero si fuerint reliquiæ seminis mei*), no counterpart, → 13:21 with the soul's blessing and the walls.
- 14:2 (*Completis annis centum duobus, sepultus est*) → 14:17, the death and burial, out of the Vulgate's order.

## Brenton's Septuagint

**Recension**: the short Greek text (Vaticanus/Alexandrinus): 1:1 *ΒΙΒΛΟΣ λόγων Τωβὶτ*, 1:21 fifty days, 4:7a–l and 13:7a–c
printed as lettered additions (the rows move them with lettered sources: `Tob.4.7c-e`, `Tob.13.7b-c` etc.; 4:7a, 7b, 7f–l and 13:7a
with their own rows or the verse's). Castellio's *G. … H.* passages agree with it wherever checked: 1:9 *qui in Mediæ prouincia ragensi
erat* (Greek 1:14), 4:24 *neue hoc te terreat, quod pauperes sumus* (4:21), 6:13 *nisi velit capitale crimen committere* (6:12
*ἔνοχος θανάτου*), 8:17 *te sancti tui … angeli electique tui* (8:15), 9:12 *suæque uxori fausta precatus est Tobias* (9:6), 10:2
*exacta peregrinationis die, quum illi non venirent* (10:1), 10:15 *qui nunc tui parentes sunt* (10:13), 11:5 *subsequente cane*
(11:4), 12:14 *sanctorumque preces deferunt* (12:15). Not from the repo: the long text (Sinaiticus) was found only in 1844, so
Castellio's Greek can only be the short text of the printed Bibles; his remark at 13:6 (*Hactenus ex hebræo …*) says chapters 1–13:6
follow a Hebrew text (not at hand here; unverified which). 90 shift rows.

## The WEB

**Recension**: an English translation of the same short Greek. Numbered 4:8–18 and 13:8–10 where Brenton letters (4:7a–l,
13:7a–c), and dividing otherwise at 1:16–17, 2:11–12, 6:16–17, 7:4–5, 7:9–10, 8:8–9 and 10:7–13 (12 verses in chapter 10 against
Brenton's 13: its 10:7 holds Brenton's 10:7–8). 88 shift rows. Where the two divide differently the targets differ only at 7:9
(WEB *So he communicated the thing to Raguel. Raguel said to Tobias, "Eat, drink"* → 7:14; Brenton 7:9 *Καὶ μετέδωκε τὸν λόγον τῷ
Ῥαγουήλ* alone → 7:10 *Qua re audita Raguel*) and in chapter 10 (Brenton 10:8 *εἶπε δὲ Τωβίας τῷ Ῥαγουὴλ, ἐξαπόστειλόν με* → 10:8;
in the WEB it ends 10:7 → 10:6).

## Greek seams to know (WEB and Brenton alike)

- 2:1 *when I had come home again, and my wife Anna was restored to me* (1738 1:33) → 2:1.
- 3:17 ends *At that very time, Tobit returned and entered into his house, and Sarah … came down from her upper chamber*: 1738 4:1.
- 4:21 (*fear not, my child, because we are made poor. You have much wealth, if you fear God*) → 4:25; its first clause is 1738
  4:24's *G. neue hoc te terreat, quod pauperes sumus* (few-words rule), so 4:24 shows no Greek.
- 6:17 ends *καὶ ἦλθεν εἰς Ἐκβάτανα* (Brenton; the WEB drops it): 1738 7:1.
- 10:13 (Brenton; WEB 10:12): Raguel to his daughter → 10:15; Edna's words to Tobias in it are 1738 10:17–19 (*G. … H.*).
- 13:5 (*He will scourge us … gather us*) → 13:7, where 1738's Greek begins; 13:6 holds 1738 13:8–11; 13:1–4 → 13:1–3.
- 14:4 holds 1738 14:4–7; 14:10 (*Bury me … Aman … Manasses*) → 14:14 and holds 14:13 end–16.

## 1738 verses no source text reaches (from `aligned`, after writing)

| ch | Vulgate | Brenton | WEB |
|---|---|---|---|
| 1 | 13–20, 24–31, 33 | 13–19, 21, 24–31, 33 | as Brenton |
| 2 | 2, 10, 12, 19, 20 | 2, 9, 12–16, 20–22 | as Brenton |
| 3 | 5, 11, 17, 21, 22 | 5, 11, 14–16, 18, 21, 22 | as Brenton |
| 4 | 1, 2, 5, 14, 15, 18, 21, 22 | 1, 5, 7, 14, 16, 18, 21, 22, 24 | as Brenton |
| 5 | 5, 10, 12, 20, 23–25, 27 | 4, 5, 11, 12, 14–17, 20, 23, 26, 28, 29 | as Brenton |
| 6 | 17, 18, 21 | 3, 11, 16, 18, 19, 22 | as Brenton |
| 7 | 12, 14–18 | 9, 11–13, 16, 18 | 9–13, 16, 18 |
| 8 | 5, 14, 20, 21 | 5, 6, 14, 16, 20, 21 | as Brenton |
| 9 | 9 | 2, 7, 9–12 | as Brenton |
| 10 | 1, 7, 8, 11, 16–19 | 2, 7, 9, 14, 16–19 | 2, 7–9, 14, 16–19 |
| 11 | 1, 7, 8, 11–13, 20, 22, 23, 25, 26 | 2, 9, 11, 13, 14, 16, 17, 22, 25 | as Brenton |
| 12 | 9, 19, 20, 22, 24 | 9, 19, 20, 22 | as Brenton |
| 13 | 4–6, 8, 11, 16, 20 | 4–6, 9–11, 16, 20, 23 | as Brenton |
| 14 | 4, 6, 7, 9, 14–16, 18 | 5–7, 9, 15, 17 | as Brenton |

Many of these are only content carried by a neighbouring source verse (a source verse cannot be split); the lists below are the
places where the content itself is missing. Verses receiving two or more source verses were each read again; none placed wrongly.

## For the notes search: what Castellio has that none of the three has

- **1:13–17**: why the calamity came (the tribes did not grieve for their kin; the Amos 6:6 complaint, *qui vinum phialis bibebant …
  Iosepheorum cladem non dolebant*; Judah carried to Babylon). None.
- **1:19**: his prayer while burying (*o Ioua … iustus es … et nos egimus impie*). None.
- **1:24–29**: Sennacherib asks his counsellors why Jova favours Israel; Abraham's offering of his son; the king's plan to sacrifice his
  two sons; Adramelech and Sarasar kill him at prayer to *Dagonem*, quoting 2 Kings 19:37. None (the Greek 1:21 has only the
  murder and the flight to Ararat; the Vulgate 1:24 only the murder).
- **1:30–31**: Esarhaddon succeeds; Aquicar set over all. The Greek 1:21 has it (Sarchedonus, Achiacharus); the Vulgate not.
- **2:2**: none will eat before Tobias returns (the Greek 2:2 *Behold, I wait for you* comes close).
- **2:10**: the bath and the impurity of a foreign land, quoting Jeremiah (*aliquanto post non iam purificabere*). None; the Greek 2:9
  says only *being polluted*.
- **2:12**: blind four years. None.
- **3:5**: Sodom and Gomorrah (Isaiah 1:9). None.
- **3:9**: *Zara* (note b), the *L. … H.* three days' fast (Vulgate 3:10–12).
- **3:11**: *omnium spirituum … Deus dæmonum*. None.
- **4:12**: *ego per beneficentiam conspectum tuum videbo* (cf. Psalm 17:15). None.
- **5:8**: Rages two days from Ecbatana, mountainous, Ecbatana on the plain. None (the Vulgate: *quæ posita est in monte Ecbatanis*).
- **8:21**: *qui vulneras et sanas, qui occidis et vitam das* (Deuteronomy 32:39) in Raguel's prayer. None; Castellio's 11:23 has it
  again (the Greek 11:15 *you scourged, and had mercy*).
- **10:12**: the gifts listed (byssus, purple, vessels of silver and gold); the Greek and Vulgate have servants, cattle, money.
- **13:4–6** (the Hebrew's end): *fortes vos … præbete: nam vestrum opus manet merces* (2 Chronicles 15:7), alms and prayers that
  avert calamity, *laudetur Ioua … amen, amen*; and Castellio's remark *(Hactenus ex hebræo …)*. None.
- **1:0**: the Greek's 1:1–2 in the third person (*Tobæi liber … Is igitur Tobæus in hunc modum loquitur*); the Vulgate 1:1–2 too, in its own form.

## And the reverse (in a source, not in Castellio)

- Vulgate: Tobit's ages (lost sight at 56, healed at 60, lived 42 more, died at 102: 14:1–3), Tobias's 99 years and five
  generations (14:15–16), the family's lasting good life (14:17); 1738 follows the Greek (58, eight years, 158, 127). The heart *and
  liver* (6:5, 8:2: *partem jecoris*); 1738 has the heart. Sara in *Rages* (3:7); 1738 Ecbatana.
- Greek: *until I went into Elymais* (2:10); Sara thinks of hanging herself (3:10); Achiacharus cupbearer, keeper of the signet and
  steward (1:22); Tobias blesses Raguel and Edna on leaving (11:1) and tells his father the great things in Media (11:15).
