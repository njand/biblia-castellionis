# The Letter of Jeremiah and Baruch, phase 2: the Vulgate's, the Septuagint's and the WEB's numbering mapped to 1738's

*2026-12-14. Brief: `MAPS-BRIEF.md` here. Decisions 90 and 112: both books keep 1738's own numbering, the Letter a book of its
own (`EpJer`, one chapter, 1738's margin 1–58, `text/orig/LJE.usfm`), Baruch `text/orig/BAR.usfm` (20, 35, 36, 36, 9), so 1738's
ids are the targets. Rows written, after the `Sir` rows (book order Sir, EpJer, Bar):*

| File | `EpJer` | `Bar` |
|---|---|---|
| `vulgate.map.tsv` | 1 `=` + 31 rows (every verse of its Bar 6, none left out) | 1 `=` + 11 rows |
| `lxx.map.tsv` | 1 `=` + 30 rows (only where the number differs; one `-`) | 1 `=` + 11 rows |
| `web.map.tsv` | 1 `=` + 32 rows (every verse of its Bar 6; one `-`) | 1 `=` + 10 rows; its old row "numbered as the KJV (assumed …)" replaced in place |

*Nothing else in the repo edited. The rows come from a per-verse table (scratch scripts, outside the repo), compressed to
contiguous runs; each note gives the first five words of the source verse and of 1738's verse (Castellio's L./G. marks left out
of the quotation).*

## Method

Every verse read side by side: 1738's printed text beside the Clementine Vulgate (`sources/parallel/vulgate/Bar.tsv`, its
chapter 6 the Letter), the WEB (`web/Bar.tsv`, chapter 6 the Letter) and Brenton (`lxx/Bar.tsv` 1–5 and `lxx/EpJer.tsv`). The
readers' notes (`bar-epjer-readers/reader-01.md`–`03.md`) were used as leads only; I differ from reader 03 at Baruch 3:36 (below).
**The WEB divides exactly as Brenton** in the Letter (73 verses, the same seams throughout) and in Baruch 1–3 and 5; in Baruch 4
they differ only at 4:17–20 (Brenton's 4:17 holds the WEB's 17–18, and he splits the WEB's 4:20 into 19–20). So the WEB's and
Brenton's rows are the same except for the Letter's id form (`Bar.6.N` against `EpJer.1.N`) and Brenton's 4:18.

Rule (as Sirach's): **the 1738 verse where the source verse's content begins**; where only a few opening words fall at the end of
the 1738 verse before, the next; where the opening is a clause of its own and about as long as the rest, it decides. Calls:

- **A clause of its own, kept in the verse before** (all leave the next 1738 verse without that source's text):
  - Letter: Vulgate 6:5 *Visa itaque turba de retro et ab ante* → 5 (6 *sed ita animis cogitate* gets no Vulgate text; the
    Greek and WEB divide as Castellio, 5 → 5, 6 → 6); Vulgate 6:9 *Coronas certe aureas habent super capita sua dii illorum* → 9
    (the end of his 9, *coronas … conficiunt*; the rest, *unde subtrahunt sacerdotes*, is his 10); Brenton/WEB 11 *Δώσουσι … ταῖς ἐπὶ
    τοῦ στέγους πόρναις* → 10 (*et inde domesticis scortis impertiunt*; his 11 *eosque tamquam homines vestimentis ornant* is the
    rest); Brenton/WEB 16 *Ὅθεν γνώριμοί εἰσιν οὐκ ὄντες θεοί* → 14 (*vnde perspicuum est, eos non esse deos*), Vulgate 6:22 and
    Brenton/WEB 23 (*Unde sciatis quia non sunt dii*) → 19 the same way; Vulgate 6:34 and Brenton/WEB 35 (*Similiter neque dare
    divitias*) → 30; Vulgate 6:55 and Brenton/WEB 56 (*Regi autem et bello non resistent*) → 44.
  - Baruch: 2:5 in all three (*et facti sumus subtus, et non supra*, his 2:4 end *inferiores sint, non superiores*) → 2:4, so his
    2:5 *Peccauimus enim* has no row of its own; 2:33 (*et avertent se a dorso suo duro*, his 2:32 end *desciscent a sua tanta
    pertinacia*) → 2:32; Vulgate 3:33, Brenton/WEB 3:33 (*qui emittit lumen, et vadit*, his 3:31 end *quo mittente, it lux*) →
    3:31; Vulgate 3:37, Brenton/WEB 3:36 (*Hic adinvenit omnem viam disciplinæ*, his 3:35 end *omnem scientiæ viam peruestigauit*)
    → 3:35 (reader 03 put it at 36: only *Iacoboque …* is his 36).
- **Few words, sent to the next verse**: Letter Brenton/WEB 20 (*Ἔστι μὲν ὥσπερ δοκὸς τῶν ἐκ τῆς οἰκίας*, the end of his 17 *suntque
  perinde ac trabes in ædibus*) → 18; Baruch 1:15 in all three (*et dicetis*, his 1:14 end *atque ita dicetis*) → 1:15; 2:2
  Brenton (*καὶ ἐπὶ ἄνθρωπον Ἰσραὴλ καὶ Ἰούδα*, his 2:1 end *Israelitisque et Iudæis*) → 2:2; Brenton/WEB 2:23 (*ἐκλείψειν ποιήσω ἐκ
  πόλεων Ἰούδα καὶ ἔξωθεν Ἱερουσαλὴμ*, his 2:22 end) → 2:23; Vulgate 4:20 and WEB 4:20 (*Exui me stola pacis*, his 4:19 end *exuto
  pacis vestitu*) → 4:20 (Brenton has that clause as a verse of its own, 4:19 → 4:19).
- **A source verse falling inside a 1738 verse after its start**: e.g. the Letter's Vulgate 6:16 (*Constitutis illis in domo,
  oculi*) → 15; 6:24, 6:27 → 21, 24; Vulgate 6:51 (*Unde ergo notum est quia non sunt dii*, a doublet of 6:50's end) → 43, where
  Castellio has the Greek's *Τίνι οὖν γνωστέον* (*Quis nesciat, non esse deos*); Brenton/WEB 51 (*Τοῖς ἔθνεσι πᾶσι τοῖς τε
  βασιλεῦσι φανερὸν*) → 42 (*vt cunctis gentibus … vtque regibus perspicuum sit*). Baruch 1:16 (*regibus nostris, et principibus*)
  → 1:15, whose end has the kings, princes, priests and prophets (only *maiorum nostrorum* is his 1:16); 1:17–18 → 1:16; Vulgate
  3:18 (*qui argentum thesaurizant*) → 3:17.

## The heading of the Letter

- **Brenton** `EpJer.1.1` (*ΑΝΤΙΓΡΑΦΟΝ ἐπιστολῆς ἧς ἀπέστειλεν Ἱερεμίας …*) and **the WEB** `Bar.6.1` (*A copy of a letter that Jeremy
  sent …*) hold the heading only, which 1738 prints as the book's title (`\mt1 Exemplum Epistolæ, quam Ieremias …`), not a verse:
  both `-` (they hold none of the text's start). Their 2 (*Διὰ τὰς ἁμαρτίας*) is 1738's 1.
- **The Vulgate** here has **no heading verse**: the brief expected *Exemplum epistolæ …* as its 6:1, but this Clementine file's
  6:1 is *Propter peccata quæ peccastis ante Deum* (the heading is not in `vulgate/Bar.tsv` at all), so 6:1 → 1, and the
  Vulgate's 72 verses are the Greek's 2–73.

## The Letter (`EpJer`)

**Vulgate** (Bar 6, 72 → 1738's 58): every verse moved by a row, none left out. 1→1, 2→2, 3→4, 4–5→5, 6→7, 7→8, 8–9→9, 10→10,
11–12→12, 13→13, 14→14, 15–16→15, 17→16, 18→17, 19→18, 20–22→19, 23→20, 24→21, 25→22, 26→23, 27→24, 28→26, 29–31→28, 32→29,
33–34→30, 35→31, 36–37→32, 38→33, 39–41→34, 42→35, 43→36, 44→37, 45–46→39, 47→40, 48–49→41, 50→42, 51–53→43, 54–55→44, 56–57→45,
58→46, 59→48, 60→49, 61–62→50, 63–64→51, 65–67→52, 68→53, 69→54, 70→55, 71→57, 72→58.

**Brenton and the WEB** (73 → 58): 1 `-` (heading); 2→1, 3→2, 4–10 the same, 11→10, 12–13→12, 14→13, 15–16→14, 17→15, 18→16,
19→17, 20→18, 21–23→19, 24→20, 25→21, 26→22, 27→23, 28→24, 29→26, 30–32→28, 33→29, 34–35→30, 36→31, 37–38→32, 39→33, 40–42→34,
43→35, 44→37, 45–46→39, 47→40, 48–49→41, 50–51→42, 52–54→43, 55–56→44, 57–58→45, 59→46, 60→48, 61→49, 62–63→50, 64–65→51,
66–68→52, 69→53, 70→54, 71→55, 72→57, 73→58. Brenton's rows are written only where the number differs (from 2 on, all but 4–10
and 12).

## Baruch (`Bar`)

The same in all three except chapters 3 and 4 as noted:

- **1** (22 → 20): 1–15 the same; 16→15, 17–18→16, 19–22→17–20. Castellio's 16 joins the Greek's 16 end (*the fathers*) to 17–18
  (*sinned … not listened*), as the readers found.
- **2** (35 → 35): 5→4, 33→32 (above); the rest the same.
- **3** (Vulgate 38, Brenton/WEB 37 → 36): 3→2 (*quia tu sedes in sempiternum*, his 2's end *manentem perpetuo, pereuntes ipsi
  perpetuo*), 4→3, 25→24 (*magnus est, et non habet finem*: his 24 *magnitudine infinitus, altitudine immensus*), 26–27→25,
  28→26 … 33→31, 34→33 (the stars), then: Vulgate 35→34, 36–37→35, 38→36 (with its 18→17); Brenton/WEB 35→35, 36→35, 37→36 (they
  join the Vulgate's 34–35 in their 34, so 1738's 34 is reached only by the Vulgate).
- **4** (37 → 36): 31–37 → 30–36 (the Vulgate's and Greek's 31 *Nocentes peribunt, qui te vexaverunt* is inside his 30, *infelices,
  qui te vexarunt*); Brenton also 18 → 19 (his 4:17 holds 1738's 17–18).
- **5** (9 = 9): no rows.

## Crossings

None: every source runs forward in 1738's order (checked).

## Left out (`-`)

Only the Letter's heading in Brenton (`EpJer.1.1`) and the WEB (`Bar.6.1`). No verse of the Vulgate, and no verse of Baruch in any
source, lacks a counterpart in Castellio.

## The check (`parallel.aligned`, after writing)

Every source verse resolves to an existing 1738 id or is left out; `aligned(key, "EpJer")` holds only `EpJer.1.*` ids (no `Bar.6.*`
left) and `aligned(key, "Bar")` none of chapter 6; the order is monotonic. Unit tests pass (246).

| Source | Letter: rows → 1738 verses reached of 58 | Baruch: rows → reached of 136 |
|---|---|---|
| Vulgate | 72 → 50 | 141 → 131 |
| Brenton | 73 (1 left out) → 50 | 140 → 130 |
| WEB | 73 (1 left out) → 50 | 140 → 131 |

1738 verses no source reaches (all three): the Letter's 3, 11, 25, 27, 38, 47, 56; Baruch 2:5, 2:33, 3:4, 3:32. Also unreached by
one or two: the Letter's 6 (Vulgate), 36 (Brenton, WEB); Baruch 3:18 (Vulgate), 3:34 (Brenton, WEB), 4:18 (Brenton). All are
Castellio's finer division of text a neighbouring source verse holds (e.g. 3 *postea illinc ego vos educam* in the Vulgate's 2;
47 *potior ianua domus* in 6:58; 56 *Item iacenti in tenebris mortuo* in 6:70), not content missing from the sources.

## For the notes search

Passages only Castellio has, or has otherwise, among the texts at hand:

- **The Letter 33** *Montanis saxis similia sunt L. istorum numina G. lignea*: his one L. … G. pair; *istorum numina* is the
  Vulgate's *dii illorum* (6:38), which the Greek (39 *τὰ ξύλινα*) lacks.
- **The Letter 47** *potior regiæ columna lignea, quam dii falsi*: the Greek's and WEB's 59 have the wooden pillar in a palace; the
  Vulgate's 6:58 lacks it.
- **The Letter 52** *nec vt luna lucent*: all three sources have both *neither shine as the sun* and *nor give light as the moon*
  (Vulgate 6:66, Greek/WEB 67); Castellio has only the moon.
- **The Letter 57** *et marmorato* (footnote *a) tectorio*), the Greek's *μαρμάρου* (72); the Vulgate's 6:71 reads *murice*.
- **The Letter 35** *furfuribus suffientes* (the Greek's bran, *πίτυρα*, 43); the Vulgate's 6:42 *succendentes ossa olivarum*.
- **The Letter 34** *nec tamen possunt ea sensus expertia cogitare, itaque relinquere* (the Greek's 42); the Vulgate's 6:41 *Et ipsi,
  cum intellexerint, relinquent ea* says the opposite.
- **The Letter 39** *quod ea esse volunt artifices* (Greek 45 *οἱ τεχνῖται*); the Vulgate 6:45 *sacerdotes*.
- **The Letter 40** *Ostendunt enim ex iis, quæ accidunt, quam falsi sint, et probrosi*: the Greek's 47 and the Vulgate's 6:47 say
  they *left lies and reproach to those who come after*; Castellio's sense differs.
- **The Letter 7** *is qui vestros animos explorat* (the angel, the Greek's *αὐτός τε ἐκζητῶν*); the Vulgate's 6:6 *ipse autem
  exquiram animas vestras* (first person).
- **The Letter 3** *ad septem sæcula* with footnote *c) sæculum vocat decem annos* (the Greek *γενεῶν ἑπτά*, the Vulgate
  *generationes septem*).
- **Baruch 1:1** *Asadiæ* with footnote *b) Latinus legit, Sadei* (Vulgate *Sedei*; Greek *Ἀσαδίου*); 1:8 *Siban* (Vulgate *Sivan*,
  Brenton *Σειουὰλ*).
- **Baruch 2:22** *Iouæ dicto* for the Greek's *Κυρίου* and the Vulgate's *Domini Dei vestri*.
- **Baruch 3:4** *preces enectorum Israelitarum* where the Vulgate and the Greek have the prayer of *the dead* (*mortuorum*,
  *τεθνηκότων*).
- **Baruch 3:36** *quæ deinceps comparuit in terris*: Castellio makes wisdom the subject; the Vulgate's 3:38 *visus est*.
- **Baruch 4:30–31** *infelices … infelices vrbes … infelix* (the Greek's *Δείλαιοι*); the Vulgate's 4:31–32 *Nocentes peribunt …
  punientur*.
- **Baruch 5:6** *vt filios regios* (Vulgate *sicut filios regni*); the Greek and WEB *as a royal throne* (*ὡς θρόνον βασιλείας*).

Places where the Vulgate or the Greek has what Castellio lacks:

- **The Vulgate's stone gods**: *lapideos* (6:3), *lapidei* (6:38, 6:56); the Greek and Castellio have silver, gold and wood only.
- **The Vulgate's 6:51**, a doublet of 6:50's end (*sed opera manuum hominum, et nullum Dei opus*), not in Castellio (who follows
  the Greek's 52).
- **The Letter's heading as a verse** in the Greek and the WEB (1), which Castellio prints as the title.
- **Baruch 3:2** *quia Deus es misericors* (Vulgate; the WEB *for you are a merciful God*), not in Brenton's 3:2 nor in Castellio.
- **Baruch 1:17** the Vulgate's *et non credidimus, diffidentes in eum*: Castellio's 1:16 follows the Greek (*ἠπειθήσαμεν*).

## For Claude to decide

- The clauses kept in the verse before by the rule (Vulgate 6:5, 6:9; Brenton/WEB 11; Baruch 2:5 in all three, 3:33, 3:36/37):
  each leaves the next 1738 verse empty in that column (the Letter's 6 in the Vulgate; Baruch 2:5 in all three). Sending them to the
  next verse instead would fill those verses at the cost of the rule.
- The Vulgate's 6:51 doublet to 43 (*Quis nesciat*) rather than 42.
