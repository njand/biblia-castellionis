# Susanna and Bel, phase 2: the Vulgate's, the Septuagint's and the WEB's numbering mapped to 1738's

*2026-12-14. Brief: `MAPS-BRIEF.md` here. Nathan, 2026-12-14: Susanna and Bel are books of their own (OSIS `Sus`, `Bel`, one
chapter each), though 1738 prints them as Daniel 13 and 14; decision 90: 1738's own numbering, so its ids are the targets
(`text/orig/SUS.usfm` 1–64, `text/orig/BEL.usfm` 1–39). Rows written after the `Bar` rows (order Bar, Sus, Bel):*

| File | `Sus` | `Bel` |
|---|---|---|
| `vulgate.map.tsv` | 1 `=` + 2 rows (every verse of its Daniel 13: 1–64 moved, 65 `-`) | 1 `=` + 4 rows (every verse of its Daniel 14: three runs, 42 `-`) |
| `lxx.map.tsv` | 1 `=`, no rows (divides as 1738) | 1 `=` + 3 rows |
| `web.map.tsv` | 1 `=`, no rows (divides as 1738) | 1 `=` + 3 rows |

*Nothing else in the repo edited. Rows built by a scratch script from a per-verse table, compressed to contiguous runs; each
note gives the first five words of the run's first source verse and of 1738's verse.*

## Method

I read every verse of 1738's Susanna and Bel side by side with the Clementine Vulgate (`sources/parallel/vulgate/Dan.tsv`,
chapters 13–14), Brenton (`lxx/Sus.tsv`, `lxx/Bel.tsv`) and the WEB (`web/Sus.tsv`, `web/Bel.tsv`). Rule as in the earlier
books: a source verse goes to the 1738 verse where its content begins, or to the next one if only a few opening words fall at
the end of the verse before.

**Which Greek.** Brenton's Susanna and Bel are **Theodotion's** text, not the Old Greek: the opening *Καὶ ἦν ἀνὴρ οἰκῶν ἐν
Βαβυλῶνι*, the two trees *σχῖνον* and *πρίνον*, Bel opening with Astyages' death. The WEB's Greek Daniel 13–14 is the same text,
divided exactly as Brenton's (64 and 42 verses, the same seams). **Castellio follows Theodotion**, in places against the
Vulgate (see the notes list below).

## Susanna

- **Vulgate, Brenton, WEB: 1–64 divide as Castellio's 1–64.** Verse by verse I found no seam that the rule would move:
  - 3 (*parentes enim illius … erudierunt*, Greek *Καὶ οἱ γονεῖς αὐτῆς δίκαιοι*): his 2 ends *bonisque ortam parentibus*, a few
    words, so 3 → 3 (*et ab iisdem in lege Mosis eruditam*).
  - 9 (*et everterunt sensum suum*): his 8 ends *a recto mentes deflexerunt*, a few words, so 9 → 9 (*et oculos*).
  - 12/13: the Vulgate's 12 ends *Dixitque alter ad alterum*, the start of his 13; 12 → 12.
  - Greek/WEB 14 opens *Καὶ ἐξελθόντες διεχωρίσθησαν ἀπʼ ἀλλήλων* = his 13's end *digressi sunt*, a few words, so 14 → 14.
  - 27: the Vulgate's 27 ends *Et facta est dies crastina* (his 28 *Postridie*); 27 → 27.
  - 48 (*Qui cum staret in medio eorum, ait*): his 47 ends *ipse in medio eorum stans, ita fatus est*, a few words, so 48 → 48.
  - 61–62: the Vulgate's 61 runs on to *feceruntque eis sicut male egerant* (his 62 *suntque eadem … pœna … multati*), but it
    begins *Et consurrexerunt adversus duos presbyteros* = his 61; 61 → 61, 62 → 62. The Greek divides as he does.
- **The Vulgate's 13:65** (*Et rex Astyages appositus est ad patres suos*) is the opening of Bel: Castellio's (and the Greek's)
  Bel 1, *Astyage rege vita defuncto*. `aligned("vulgate", "Bel")` reads only Daniel 14, so it cannot get there: mapped `-`.
  Bel 1 still gets Vulgate text from 14:1.
- Because `aligned("vulgate", "Sus")` reads Daniel 13's ids, the Vulgate needs a row for every verse: `Dan.13.1-64 Sus.1.1`.
  Brenton and the WEB already use `Sus.1.N` and match 1738, so they get only the `=` header.

## Bel and the Dragon

Per-verse calls (Greek = Brenton and the WEB, which agree):

- **1738's 1** holds Astyage's death and *cuius regis Daniel erat conuictor*: Greek 1–2 → 1 (2, *Καὶ ἦν Δανιὴλ συμβιωτὴς*, falls
  after its start); Vulgate 14:1 (*Erat autem Daniel conviva regis*) → 1.
- Greek 3–20 → 2–19, the Vulgate's 2–19 → 2–19.
- **19/20**: Greek 20 runs *ὁρῶ τὰ ἴχνη … καὶ ὀργισθεὶς ὁ βασιλεὺς τότε συνέλαβε τοὺς ἱερεῖς, καὶ τὰς γυναῖκας*, and 21 begins
  *καὶ τὰ τέκνα αὐτῶν, καὶ ἔδειξαν*. His 19 is only *Equidem video vestigia …*; his 20 opens *Tunc iratus rex, sacerdotes, et
  eorum coniuges, liberosque comprehendit*. So Greek 20 → 19 (where it begins) and 21 → 20, which falls inside his 20 after its
  start. The Vulgate's 19 (*… Et iratus est rex*) → 19 and 20 (*Tunc apprehendit sacerdotes*) → 20.
- Greek 22–30 → 21–29, the Vulgate's 21–29 → 21–29. His 22 ends *de quo*, the start of the king's question in Greek 24 / Vulgate 23:
  a few words, so those go to 23.
- **29**: his 29 (*Rex … coactus est eis dedere Danielem: quem illi in specum leonum iniecerunt, vbi fuit sex dies*) holds Greek
  30–31 and the Vulgate's 29–30. Greek 31 (*Οἱ δὲ ἔβαλον αὐτὸν εἰς τὸν λάκκον*) and the Vulgate's 30 (*Qui miserunt eum in lacum
  leonum*) fall inside it after its start: → 29.
- Greek 32–40 → 30–38, the Vulgate's 31–39 → 30–38.
- **39**: Greek 41 (*Καὶ ἀναβοήσας φωνῇ μεγάλῃ, εἶπε, μέγας εἶ …*) and the Vulgate's 40 (*Et exclamavit voce magna rex, dicens:
  Magnus es …*) open with the cry, which is his 38's end (*clamorem magnum edidit*). That is a few words before the long
  acclamation, which is his 39 (*Magnus es, (inquit,) Domine Deus Danielis*), so → 39. Greek 42 (*Καὶ ἀνέσπασεν αὐτόν*) and the
  Vulgate's 41 (*Porro illos, qui perditionis ejus causa fuerant*) → 39 as well.
- **The Vulgate's 14:42** (*Tunc rex ait: Paveant omnes … qui liberavit Danielem de lacu leonum*) has no counterpart in Castellio:
  `-`. Theodotion and Brenton end with the devouring.

Rows: Vulgate `Dan.14.1-29 → Bel.1.1`, `Dan.14.30-40 → Bel.1.29` (30 → 29, 31–40 → 30–39), `Dan.14.41 → Bel.1.39`,
`Dan.14.42 -`. Brenton and the WEB `Bel.1.2-30 → Bel.1.1` (2 → 1, 3–30 → 2–29), `Bel.1.31-41 → Bel.1.29` (31 → 29, 32–41 →
30–39), `Bel.1.42 → Bel.1.39`.

## Crossings and unaligned verses

- **Crossings: none.** Every source runs monotonic against 1738's ids.
- **Left out (`-`)**: the Vulgate's Daniel 13:65 (Bel's opening, unreachable from Susanna) and its 14:42 (the king's decree,
  not in Castellio). Brenton and the WEB lose nothing.
- **1738 verses with no source text**: none. In all three sources every 1738 verse of both books gets at least one verse.

## Check

Scratch script: through `parallel.aligned(key, "Sus"|"Bel")` for vulgate, lxx and web, every resolved id is `Sus.1.N` / `Bel.1.N`
and exists in `text/orig/SUS.usfm` (1–64) / `BEL.usfm` (1–39). No `Dan.*` id is left. The ids come out monotonic and every 1738
verse is filled (Susanna 64 in each, Bel 39 in each). `aligned(key, "Dan")` still stops at chapter 12. The test suite passes
(246 tests).

## For the notes search

Castellio follows Theodotion's Greek. Places where he and the Vulgate part company, and where he lacks what a source has:

- **Bel 1**: the Vulgate puts Astyages' death at the end of Susanna (13:65). Castellio, like the Greek, opens Bel with it.
- **Bel 2**: *vini metretæ sex* = Greek *οἴνου μετρηταὶ ἕξ* (Vulgate *vini amphoræ sex*).
- **Bel 13**: *vno rege præsente* = Greek *ἐνώπιον τοῦ βασιλέως μόνου* (Vulgate *coram rege*).
- **Bel 23**: *num tu hunc quoque æreum esse dices?* = Greek *μὴ καὶ τοῦτον ἐρεῖς ὅτι χαλκοῦς ἐστιν;*, not in the Vulgate (14:23).
- **Bel 24**: Castellio lacks the Vulgate's *iste autem non est deus vivens* (14:24). The Greek lacks it too.
- **Bel 35**: *Daniel, Daniel* = Greek (Vulgate *Daniel serve Dei*).
- **Bel 39**: *nec est alius præter te* = Greek *καὶ οὐκ ἔστιν ἄλλος πλὴν σοῦ*, not in the Vulgate (14:40).
- **Bel, end**: the Vulgate's 14:42 (the king's decree, *Paveant omnes habitantes in universa terra Deum Danielis …*) is absent
  from Castellio and from the Greek.
- **Susanna 45**: *excitauit animum iuuenis cuiusdam pueri*: Castellio drops *holy* (Greek *τὸ πνεῦμα τὸ ἅγιον*, Vulgate
  *spiritum sanctum*), and his subject is the *Deus* of verse 44.
- **Susanna 15**: Castellio's *suo more* stands for *as yesterday and the day before* (Greek *καθὼς χθὲς καὶ τρίτης ἡμέρας*, Vulgate
  *sicut heri et nudiustertius*). A paraphrase, probably not worth a note.
- **Susanna 44**: *Deus* where both sources have *Κύριος* / *Dominus*. Minor.
