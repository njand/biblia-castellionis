# Wisdom, phase 2: the Vulgate's, the Septuagint's and the WEB's numbering mapped to 1738's

*2026-12-12. Brief: `MAPS-BRIEF.md` here. Decision 90: Wisdom keeps 1738's own numbering (434 verses: 16, 23, 18, 20, 24, 26, 30,
21, 19, 21, 26, 27, 18, 30, 19, 29, 21, 25, 21), so 1738's ids are the targets. Rows written: `Wis` in
`data/versification/vulgate.map.tsv` (1 `=` row and 47 rows: 46 shifts and one `-`), `lxx.map.tsv` (1 + 43) and `web.map.tsv`
(1 + 43; its old row "numbered as the KJV (assumed …)" replaced in place). Placed after the `Jdt` rows (at the end of `vulgate` and
`lxx`). Nothing else edited. The rows come from a per-verse table (scratch script, outside the repo), compressed to contiguous runs
of the same offset; each note gives the first five words of the source verse and of 1738's verse (`text/orig/WIS.usfm`, Castellio's
*L.*/*G.* marks left out of the quotation; 19:15's *Iam ve ro* as printed).*

## Method

Every chapter read side by side: 1738's verses beside the Clementine Vulgate and the WEB (`sources/parallel/<key>/Wis.tsv`).
Brenton's Greek has the same 436 verse ids as the WEB. To find where the two divide differently, every verse's English/Greek length
ratio was screened and the outliers read: they differ at four seams only, 2:21–22 (Brenton's 2:22 begins *Θεοῦ, οὐδὲ μισθὸν*),
3:2–3 (Brenton's 3:3 begins *καὶ ἐλογίσθη κάκωσις ἡ ἔξοδος*), 14:16–17 (Brenton's 14:17 begins *καὶ τυράννων ἐπιταγαῖς*) and
18:15–16 (Brenton's 18:16 begins *καὶ στὰς ἐπλήρωσε*), and at each the target is the same in both. The Greek was also read at every
seam where a call depended on where a verse begins (2:8–9, 3:5, 4:2, 4:18, 5:13–14, 5:20–22, 6:1, 6:12–13, 6:17–19, 7:8, 7:21–22,
8:1, 8:16, 10:2, 10:16, 11:6–8, 12:11, 12:21, 13:18–19, 14:5, 17:9–11, 17:17, 19:12–16). So `lxx` and `web` carry the same rows;
only the notes differ (Greek first words or English). The readers' notes (`wis1-19-readers/`, the transcription summary) were used as
leads only; they agree with what the reading found (1738's counts mostly the Vulgate's, its divisions Castellio's own).

Rule (as Tobit's and Judith's): **the 1738 verse where the source verse's content begins**; but where only a few opening words (a
tag, a clause ending the sentence before) fall at the end of the 1738 verse before and the bulk lies in the next, the next. Where the
opening is a clause of its own and about as long as the rest, it decides. The borderline calls:

- Few words, sent to the next verse: Vulgate 2:9 / Greek 2:9 (*nemo nostrum exsors sit luxuriæ nostræ*, 1738's 2:8 end) → 2:9;
  Vulgate 3:13 / Greek 3:13 (*Maledicta creatura eorum*, 1738's
  3:10 *genus exsecrandum*) → 3:11; Greek 4:18 (*They will see, and they will despise*) → 4:17 *Verum deridebit eos Dominus*; Vulgate
  6:19 (*Cura ergo disciplinæ dilectio est*) → 6:19; Greek 7:22 (*for wisdom, that is the architect of all things, taught me*) → 7:22;
  Vulgate 8:16 / Greek 8:16 (*Intrans in domum meam, conquiescam cum illa*, 1738's 8:15 end) → 8:16; Vulgate 11:8 (*Qui cum
  minuerentur in traductione infantium occisorum*) and Greek 11:7 (*εἰς ἔλεγχον νηπιοκτόνου διατάγματος*), the clause 1738 ends 11:5
  with, → 11:6, where the water is given; Vulgate 13:19 (*Et pro itinere petit*, 1738's 13:17 end) → 13:18; Vulgate 14:5 / Greek 14:5
  (*Sed ut non essent vacua sapientiæ tuæ opera*, 1738's 14:4 end) → 14:5; Greek 14:17 (*καὶ τυράννων ἐπιταγαῖς ἐθρησκεύετο τὰ
  γλυπτά*) → 14:17.
- A clause of its own, kept in the verse before: Vulgate 3:5 / Greek 3:5 (*In paucis vexati sunt, in multis bene disponentur*, which
  is 1738's 3:3 *leuiter castigati magna bona consequuntur*) → 3:3; Vulgate 4:2 / Greek 4:2 (*Cum præsens est, imitantur illam*) →
  4:1; Vulgate 4:18 (*Videbunt, et contemnent eum; illos autem Dominus irridebit*, the halves equal) → 4:16; Vulgate 5:21 / Greek 5:20
  (the sword of wrath) → 5:20; Vulgate 5:23 / Greek 5:22 (the hailstones) → 5:22; Vulgate 7:8 / Greek 7:8 (*et præposui illam regnis
  et sedibus*) → 7:6; Vulgate 10:2 (*et eduxit illum a delicto suo*) → 10:1 (the Greek's 10:1 holds this clause, so its 10:2 → 10:2);
  Vulgate 10:16 / Greek 10:16 (*Intravit in animam servi Dei*) → 10:15; Vulgate 12:11 / Greek 12:11 (*Semen enim erat maledictum ab
  initio*) → 12:10; Vulgate 12:21 / Greek 12:21 (*cum quanta diligentia judicasti filios tuos*) → 12:20.
- Across chapters: Vulgate 8:1 / Greek 8:1 (*Attingit ergo a fine usque ad finem fortiter*) → 7:30 (*quin ea ab extremo ad
  extremum valentior pertingat*): Castellio ends chapter 7 with it.

## The Vulgate (Clementine)

**Recension**: 439 verses. Castellio translates the Greek and marks eleven passages *L.* … *G.* taken from the Latin; those read
here match the Clementine where it has them (2:8 *nullum pratum sit*, 5:14 *Talia dixerunt in inferno*, 5:17 *brachio sancto*, 6:1
*Melior est sapientia quam vires*, 8:11 *facies principum mirabuntur me*, 11:5 *a defectione potus … cum abundarent*, 11:9
*quemadmodum tuos exaltares*, 17:1 *Domine … verba tua*, 17:6 *quæ non videbatur*). 47 rows.

**Left out (`-`), one verse**: 6:23 *diligite lumen sapientiæ, omnes qui præestis populis*. Neither Castellio nor the Greek has it;
1738's 6:21 ends *vt perpetuo regnetis*, the Vulgate's 6:22.

**Crossings**: none. Every source verse runs forward through 1738's numbering.

## Brenton's Septuagint and the WEB

**Recension**: the common Greek text, 436 verses, which Castellio translates. It lacks the two longer *L.* passages (5:14 and 6:1, so
its 6:1–12 are 1738's 6:2–13) and the short ones. 43 rows each; none left out; no crossings. The WEB divides as Brenton does except
at the four seams under Method.

## 1738 verses no source text reaches (from `aligned`, after writing)

Most are content carried by a neighbouring source verse (a source verse cannot be split).

- Vulgate (30): 1:12; 3:7, 13; 4:2, 18, 19; 5:4, 21, 23; 6:14, 23; 7:8, 10; 8:7, 9, 21; 10:2, 16; 11:9, 13, 19, 24; 12:8, 11, 21;
  14:11, 29; 17:11; 19:14, 21.
- Brenton and the WEB (30): 1:12; 3:7, 13; 4:2, 19; 5:4, 14, 21, 23; 6:1, 14, 23; 7:8, 10; 8:7, 9, 21; 9:19; 10:16; 11:9, 13, 19, 24;
  12:8, 11, 21; 14:11, 29; 17:11; 19:13.

Where the content itself is missing: in the Greek, 5:14 and 6:1 (Castellio's *L.* passages from the Vulgate). Elsewhere these are
verses Castellio makes of a clause the sources run into a neighbour (3:7 *gratia et pax*, 17:11 *Semper autem augentur aduersa*, 19:21
*Etenim per omnia*, the Vulgate's 19:20 end and the Greek's 19:22).

## For the notes search

Passages only Castellio has (in neither the Vulgate nor the Greek at hand):

- **1:15** *L. Iniustitia autem mortis est conciliatio. G.*: marked as from the Latin, but the Clementine's 1:15 is only *Justitia
  enim perpetua est, et immortalis*, and the Greek has no such clause either. His Latin text must have had it (not checked here
  which).

Places where the Vulgate or the Greek has what Castellio lacks (or reads otherwise):

- Vulgate 6:23 (*diligite lumen sapientiæ*), left out above.
- The Greek lacks Castellio's *L.* passages: 2:8 *Nullum pratum sit …*, 5:14 *Talia dicunt apud inferos, qui peccarunt*, 6:1
  *Potior est sapientia, quam vires …*, 8:13 *principibus me coram stupentibus*, 11:4 *videlicet potionis penuria, iisdem abundantes
  ipsi recreati sunt*, 11:6 *et tuos extolleres*, 17:1 *Domine* and *verba*, 17:6 *non* (the Greek: they thought what they saw worse
  than the sight they could not gaze on; Castellio with the Vulgate: worse what was not seen), 5:17 *sancto*.
- The chapter seam 7/8: Castellio ends chapter 7 with the Vulgate's and the Greek's 8:1.
- Small differences the reading saw, where Castellio follows the Greek against the Vulgate: 1:14 *fueritque mundi origo incolumis*
  (Vulgate *sanabiles fecit nationes orbis terrarum*); 12:4 *cruentas … dapes* (the Vulgate's 12:5 *devoratores sanguinis a medio sacramento tuo*); 17:14
  *ab impotentis orci recessibus* (Vulgate *ab infimis et ab altissimis inferis*); 19:15 (Vulgate 19:14 *Et non solum hæc, sed et alius
  quidam respectus illorum erat*).
