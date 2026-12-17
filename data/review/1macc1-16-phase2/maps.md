# 1 Maccabees, phase 2: the Vulgate's, the Greek's and the WEB's numbering mapped to 1738's

*2026-12-16. Brief: `MAPS-BRIEF.md` here. Decision 90: 1738's own numbering, so its ids are the targets (`text/orig/1MA.usfm`,
approved, decision 133: 928 verses, 64, 70, 60, 61, 69, 63, 50, 32, 73, 89, 75, 54, 54, 49, 41, 24). Sources: the Clementine Vulgate
(`sources/parallel/vulgate/1Macc.tsv`, 929 verses: 67 in 1, 74 in 11, otherwise 1738's counts except 68 in 5), Brenton's Greek
(`lxx`, 924: 64 in 1, 68 in 5, 74 in 11, 53 in 12 and 13) and the WEB (`web`, 924, Brenton's ids throughout).*

| File | `1Macc` |
|---|---|
| `vulgate.map.tsv` | 1 `=` row + 14 rows (13 runs and the `-` row for 1:67), at the end, after the `Bel` (Daniel 14) rows |
| `lxx.map.tsv` | 1 `=` row + 16 rows (15 runs and the `-` row for 1:64), at the end, after the `Bel` rows |
| `web.map.tsv` | 1 `=` row + 16 rows (the same as Brenton's), in place of the stub "numbered as the KJV (assumed …)" |

*No other repo file edited. The rows were built by a scratch script from the per-verse calls below and compressed to contiguous
runs. Each note gives the first five words of the run's first source verse and of 1738's verse.*

## Method

I read every chapter of 1738's text beside the Vulgate and the WEB, comparing the opening and closing words of each verse, and read
the full verses wherever the seams did not match. Brenton was compared with the WEB verse by verse: I screened the Greek/English
length ratio of every verse and read the outliers. Brenton and the WEB divide differently only at 8:11/12, 9:12/13, 9:66/67, 10:75/76
and 15:35/36, where one of them moves a clause across the seam. In each case the source verse still begins in the same 1738 verse, so
Brenton's rows are the WEB's. The summary's table (`../1macc1-16-transcription.md`) and the phase 1 readers' notes were leads only.

Rule (as Sirach's and 4 Esdras's): a source verse goes to **the 1738 verse where its content begins**. Where only a few opening words
fall at the end of the 1738 verse before, it goes to the next. Where the opening clause is about as long as the rest or shorter, and
sending the verse on keeps a 1738 verse from going empty, I sent it on (4 Esdras 15:8 and 37 had the same tie-break). Where the
opening is clearly the bulk of the source verse, it decides even if a 1738 verse goes empty (11:12, below).

## Per chapter

- **1**, **the Vulgate** (67 against 64). 1–20 divide as 1738's. V20 (*comprehendit civitates munitas*) opens with four words at the
  end of 1738's 19 (*munitas vrbes Aegypti cepit*), so → 20. V21 (*Et convertit Antiochus, postquam percussit Ægyptum … 143*) → 20
  (*Aegyptumque victam deprædatus, rediit anno 143*), and V21–31 → 20–30. V23 (*intravit in sanctificationem cum superbia, et accepit
  altare aureum …*) opens at the end of 1738's 21 (*in fanum arroganter intrauit, aureum altare cepit*), but most of it (the
  lampstand, the table, the vessels) is his 22, so → 22, which keeps 21 (V22) and 22 filled. V32 (*irruit super civitatem repente, et
  percussit eam plaga magna*) → 30 (*vrbem de improuiso adortus, magna clade adfecit*), and V33 (*accepit spolia … succendit … destruxit
  domos ejus, et muros*) → 31. That leaves **1738's 32** (*domos et muros circumquaque diruerunt*) with no Vulgate verse of its own.
  V34–49 → 33–48. One call there: **V37** (*et reposuerunt illic: et facti sunt in laqueum magnum*) has its verb at the end of 1738's 36
  (*… prædas posuerunt*) and the rest in his 37. The "few words" part of the rule would send it to 37 and leave 36 empty, so I kept it
  where it begins, at 36. V50 (*Et jussit ædificari aras*) is the second half of 1738's 48, after *sanctuarium sanctosque
  contaminarent* (V49), so → 48. V50–66 → 48–64; V65 (*definierunt … ut non manducarent immunda*) → 63, V66 (*noluerunt infringere
  legem*) → 64. **V67** (*et facta est ira magna super populum valde*) is not in Castellio: `-`.
- **1**, **the WEB and Brenton** (64 against 64, divided otherwise). 1–3 are as 1738's. W3 ends *He was exalted. His heart was lifted
  up* (1738's 4, *ipse elatus, et animo insolescens*). W4 (*He gathered together an exceedingly strong army and ruled over
  countries*) opens with three words at the end of his 4 (*coacta manu validissima*), so → 5. That leaves **1738's 4** with no Greek
  verse of its own. W4–19 → 5–20; W19 (*took possession of the strong cities … spoils*) → 20 under the same rule. W20 (*Antiochus,
  after he had defeated Egypt, returned*) → 20, and W20–31 → 20–31 as 1738's. W31 (*took the spoils, set it on fire, pulled down its
  houses and its walls*) holds 1738's 31 and 32, so **1738's 32** has no Greek verse either. W32–41 → 33–42. W42 (*and that each should
  forsake his own laws. All the nations agreed*) opens with the end of 1738's 42 (*omissis suis quique moribus*), but the opening is
  shorter than the rest (*Quod regis imperium quum ceteræ gentes omnes admisissent*, his 43), so → 43. W42–45 → 43–46. W45 ends *and
  should profane the Sabbaths and feasts* (1738's 47, which gets no verse of its own). W46 (*and pollute the sanctuary and those who were
  holy*) → 48, and W47 (*build altars …*) → 48, W48 → 49. W49 (*so that they might forget the law*) falls inside 1738's 49 → 49, and W49–51
  → 49–51. W51 holds 1738's 51 and **52** (*commanded the cities of Judah to sacrifice*). W52–63 → 53–64. **W64** (*Exceedingly great wrath
  came upon Israel*) is not printed: `-`.
- **2, 3, 5, 7, 8, 9, 10, 12 (Vulgate), 13 (Vulgate), 14: divide as 1738's throughout.** I checked the seams the summary flagged (2:8
  *et hic interea*, 2:26 *aramque*, 2:44 *a quibus*; 3:19, 21, 35; 5:21–22 *Ptolemaidis*, 5:47–48; 7:2–6; 9:56, 63, 66–67; 10:16–17,
  28–29, 36–37, 61–63, 75–78; 13:42, 46, 50; 14:19–20, 26–29). In each the source verse begins inside the same-numbered 1738 verse,
  or opens with only a few words at the end of the one before. Two calls kept by the tie-break: 7:5 (*venerunt ad eum viri iniqui et
  impii ex Israël: et Alcimus dux eorum*; the first half is the end of 1738's 4 *adierunt eum Israelitarum improbissimi quique*, the
  second his 5 *ductu Alcimi*) → 5, and 13:42 (*cœpit populus Israël scribere in tabulis …*, half at the end of his 41) → 42. Both keep
  the verse before and this one filled. In 5 the Vulgate's 68 holds 1738's 68 and **69** (*eorumque aras sustulit*), and so do the Greek's
  and the WEB's: 1738's 69 has no source verse.
- **4** (all three): 4:13 (*exierunt de castris in prælium*: the Gentiles, the end of 1738's 12, then *tuba cecinerunt*) → 13. 4:14
  (*congressi sunt: et contritæ sunt gentes, et fugerunt in campum*) falls inside 1738's 13 (*conflixerunt: fusisque extraneis …*) → 13.
  4:15 (*Novissimi autem omnes ceciderunt in gladio …*) → 14 (*ferro cæsis extremis quibusque*), and holds his **15** (the pursuit to
  *Assaremotha*), which gets no source verse. 4:16 → 16. 4:22 (*fugerunt omnes*) falls inside 1738's 21 → 21; 4:23 (spoils) → 22; 4:24
  (*hymnum canebant, et benedicebant Deum … quoniam bonus est*) → 23, and holds his **24**. 4:25 → 25.
- **6** (all three): 6:45 (*cucurrit ad eam audacter in medio legionis, interficiens a dextris et a sinistris*) is the second half of
  1738's 44 (*in eam animose per medium agmen dextra læuaque stragem edens*), the bulk of it, so → 44. 6:46 (*ivit sub pedes elephantis*)
  → 45 (*sub elephantum subiit*). 1738's **46** (*eoque … collapso, ibi mortuus est*) is the end of 6:46.
- **11** (all three; 75 against 74): 11:12 (*abstulit filiam suam, et dedit eam Demetrio, et alienavit se ab Alexandro, et manifestæ sunt
  inimicitiæ*) is almost all in 1738's 11 (*ei filiam suam abstulit, Demetrioque dedit, et ab Alexandro alienatus est*). His 12 is only
  *Ita patefactæ sunt eorum inimicitiæ*, so → 11, and **1738's 12** has no source verse. 11:66 → 66, and it holds his **67** (*eis
  illinc eiectis, oppidum cepit*). 11:67 (*applicuerunt ad aquam Genesar*) → 68; 11:68 (the foreigners in the plain, the ambush in the
  mountains) → 69, holding his **70** (*Collocauerant autem hostes … insidias in montibus*). 11:69 (*Insidiæ … commiserunt prælium*) and
  11:70 (the flight, Mattathias and Judas left) are both his 71 → 71. 11:71–74 → 72–75.
- **12, 13** (the WEB and Brenton, 53 against 54): 12:53 holds 1738's 53 and **54**. The Greek's 13:52 holds his 52 and **53** (*templique
  montem apud arcem positum …*), and 13:53 (John made captain, at Gazara) → 54.
- **15** (all three): **Castellio's 15:11–12 reverse the sources' 11–12.** His 11 (*Tryphon videns, exitium sibi conflari, seque a
  militibus esse destitutum*) is the sources' 12 (*sciebat enim quod congregata sunt mala in eum, et reliquit eum exercitus*), and his
  12 (*recepit se fuga in oppidum Doram*) is the second half of their 11 (*et venit Doram fugiens per maritimam*). Their 11 opens with
  the pursuit, *insecutus est eum Antiochus rex*, which is the end of 1738's 10 (*Tryphonem … persecutus est*). To keep the map
  monotonic as the brief asks, 11 → 10 and 12 → 11, and **1738's 12** gets no source verse. The crossing (11 → 12, 12 → 11) would put
  each beside its own words; see "For Claude to decide".
- **16** (all three): 16:11 (Ptolemy over the plain of Jericho, with silver and gold) → 11, holding his **12** (*Is quum argenti aurique
  multum haberet*). 16:12 (*erat enim gener summi sacerdotis*) is the parenthesis that opens his 13 (*(erat enim gener pontificis,)
  tantos sibi spiritus sumsit …*) → 13, with 16:13.

## Crossings and unaligned verses

- **Crossings: none** (15:11–12, above, kept monotonic). Checked: the resolved ids run monotonic in all three maps.
- **Left out (`-`)**: the Vulgate's 1:67 and the Greek's and the WEB's 1:64, the same sentence (*facta est ira magna super populum
  valde*), which Castellio does not print. Nothing else is dropped.

## Check (`parallel.aligned(key, "1Macc")`, after writing)

Every source verse resolves to a 1738 id that exists, or is dropped by the `-` row. The resolved ids are monotonic. The unit tests
pass (246, 4 skipped).

| | source verses | 1738 verses reached | left out |
|---|---|---|---|
| Vulgate | 929 | 918 | 1 (1:67) |
| Brenton | 924 | 913 | 1 (1:64) |
| WEB | 924 | 913 | 1 (1:64) |

**1738 verses with no source verse of their own.** Their text is in the source verse mapped to the verse before, which `aligned`
shows there.
- Vulgate (10): 1:32, 4:15, 4:24, 5:69, 6:46, 11:12, 11:67, 11:70, 15:12, 16:12.
- Brenton and the WEB (15): the same ten, and 1:4, 1:47, 1:52, 12:54, 13:53.

All of them are forced (the source verse holding them begins in the verse before) except 11:12 and 15:12, the two calls above.

## For the notes search

Where Castellio's text has something the Vulgate or the Greek lacks, or lacks what they have. These are only what the reading for
numbering met; the notes reader should search the whole text.

- **1:64 (the Greek) / 1:67 (the Vulgate)**: *And there was very great wrath upon Israel*. Castellio ends the chapter with the martyrs'
  death, *atque ita interierunt*.
- **8:8**: Castellio's *Lycaoniam, Myliada, Lydiam* where the Vulgate has *regionem Indorum, et Medos, et Lydos* and the Greek *χώραν
  τὴν Ἰνδικὴν, καὶ Μήδειαν, καὶ Αυδίαν* (so Brenton): India and Media.
- **15:11–12**: the two clauses in the reverse of the sources' order (above).
- **14:28**: *Hierosolymis frequenti … concilio* where the Vulgate has *in Asaramel* (at its 14:27) and Brenton *ἐν Σαραμὲλ*.
- **4:15**: *vsque ad Assaremotha* where the Vulgate has *usque Gezeron* and the Greek *ἕως Γαζηρὼν*.
- **6:43**: *Eleazarus Abaran* (as at 2:5) where the Vulgate has *Eleazar filius Saura* and the Greek *Ἐλεάζαρ ὁ Σαυαράν*.
- **11:69**: *per campum Asorem* where Brenton has *εἰς τὸ πεδίον Νασώρ* (the Vulgate *in campo Asor*, the WEB *Hazor*).
- **9:66**: *Odomeram … Pharisonis filios* against the Vulgate's *Odaren … filios Phaseron* and the Greek's *Ὀδοαῤῥὴν … Φασιρών*.

## For Claude to decide

- **15:11–12**: kept monotonic (11 → 10, 12 → 11, his 12 empty), or the crossing (11 → 12, 12 → 11), which matches the content.
- **11:12** → 11 (its bulk), leaving 1738's 12 (*Ita patefactæ sunt eorum inimicitiæ*) empty; 12 → 12 would fill it.
- **1:37** (the Vulgate) → 36, where it begins (one word), rather than 37 by the "few words" rule, so that 36 is not left empty.
- **1:23** (the Vulgate), **1:42** (the WEB/Brenton), **7:5** and **13:42**: sent to the next verse because the opening clause is no
  longer than the rest and the next verse would otherwise be empty.
