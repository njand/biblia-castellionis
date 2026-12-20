# The *-ias* names in Latin verse: does the vowel before the *i* matter?

Begun 2026-12-19, at Nathan's "Run the survey". `ias-names.md` (2026-12-09) and `ias-stragglers.md` (2026-12-19)
made the *i* long in every Hebrew *-yāh* name with a consonant before it (*Ezechīās*, *Jēremīās*, *Sophonīās*). The
names with a vowel before it (*Ēsāiās*, *Banaiās*, *Semeiās*, *Saraiās*, *Maaseiās*…) were left short, because the
dictionaries agree on them. The open question: did Latin speakers really treat the two groups differently, or does the
split come only from the dictionaries?

## The criteria, fixed before any text was collected

Every scannable instance of an *-ias* name of Hebrew origin (in any case) is collected from the Christian Latin poets
and scanned. An instance counts only where the metre fixes the *i*'s quantity. Where the *i* could be either length
(*anceps*, at a line's end or before a caesura that the scansion leaves open), or where synizesis or a corrupt line
makes the reading uncertain, it is listed and not counted. Each instance is recorded with its line, edition and scansion.

- **The vowel group** (*Esaias/Isaias*, *Semeias*, *Banaias*, *Saraias*, *Maaseias*…) against **the consonant group**
  (*Elias*, *Zacharias*, *Hieremias*, *Ezechias*, *Iosias*, *Ozias*, *Tobias*, *Ananias*, *Azarias*, *Matthias*,
  *Messias*…), tallied separately, by poet and century.
- **The split has a basis** if the vowel group is short in at least 80% of its counted instances (and in at least five
  of them) while the consonant group is long in at least 80%. Then the edition keeps the split and writes that reason
  in `brief.md`.
- **The groups behave alike** if their long/short proportions are within 20 points of each other, or the vowel group
  has fewer than five counted instances. Then the verse gives no basis for the split, and the choice is a convention:
  either the stress rule for all (*Ēsāīās*) or the present split on the dictionaries alone. That is for Nathan to decide.
- **Anything else** (for instance, the consonant group itself mostly short) is reported as found, with no
  recommendation forced.

Late antique poets (4th–6th c.) are the main evidence. Medieval and Renaissance verse (Castellio's own century) is
tallied apart, as a check on how the names were said in his time.

## Sources

- **Texts.** The Latin Library (165 pages: Juvencus, Sedulius, Prudentius, Paulinus of Nola, Arator, Avitus,
  Dracontius, Venantius and later poets) and Corpus Corporum (`mlat.uzh.ch`: its full-text search for every spelling of
  each stem, then the 118 texts it found, read whole, verse lines only, the `<l>` lines; its "verses only" filter lets
  prose through, so the poets and works were picked by hand). Cached in `sources/verse-survey/` (git-ignored).
- **Scansion.** A hexameter/pentameter scanner (in the session's scratchpad, not in the pipeline) tries the name's *i*
  as long, short, and consonantal (synizesis, *Zach-a-rjas*), with every other word's quantities taken from
  `pipeline latin macron` (1,354 of 1,472 words found; the rest left free). A line counts as **long** or **not long**
  only when every scansion it finds agrees; otherwise it is **either** and is not counted. "Not long" lumps short *i*
  with synizesis, since neither is a long *ī*. Scanned by hand to check it: Paulinus *Zacharias Syria…*, *Isaiae
  vatis…*, Juvencus *Ut dictum Esaiae…*, *Esaias uates…* (all not long), *cum pius Ezechias fidei* (not long),
  *Helias, quondam quem turbine* (long), Venantius *quem Hieremias voce tonante refert* (long: the hemiepes needs
  *rē-mī*), Peter Riga *Sanctus Esaias pandit* (long, with *Ĕ*). Rhythmic verse (Commodianus, hymns in accentual
  metres) is left out: it shows stress, not quantity.
- **Duplicates.** The same line in two editions (CSEL and PL, or two spellings) is counted once.
- **Hebrew.** The WLC's points for each name: *-iyyāh(û)* (hireq and a doubled yod) against shewa, or a full vowel,
  before *-yāh(û)*. **Greek.** The spellings of Westcott–Hort (via Bible Hub): Ἠλείας, Ὀζείας, Ἰωσείας with ει
  (a long ι), against Ἑζεκίας, Ζαχαρίας, Ἠσαΐας, Ἰερεμίας, Ἀνανίας, Βαραχίας, Ἰεχονίας, Μαθθίας, Οὐρίας, Ἀβιά with ι.
- Castellio's own Latin verse (the *Jonas*, the Sibylline books) was not found online in a searchable text, and
  1738's accents do not mark these names, so there is no evidence here of how Castellio said them.

## Instances

Every instance, with its scansion, poet, date and Corpus Corporum text and line, is in `ias-verse-survey.tsv` (283
lines after duplicates were merged). Tier A is to c. 600, B 601–1450, C after 1450.

**Tier A, by name** (L long, N not long, E either):

| Name | Hebrew before *-yāh* | L | N | E | Poets |
|---|---|---|---|---|---|
| *Elias/Helias* | *-iyyāh* | 12 | 0 | 2 | Juvencus, Sedulius, Sidonius, Avitus, Ennodius, Venantius |
| *Abia* | *-iyyāh* | 1 | 0 | 0 | Juvencus |
| *Ezechias* | *-iyyāh* | 0 | 7 | 0 | Paulinus, Prudentius, Dracontius |
| *Esaias/Isaias* | shewa (vowel group) | 0 | 11 | 0 | Juvencus, Paulinus, Prudentius, Arator, Venantius |
| *Zacharias* | shewa | 0 | 8 | 0 | Juvencus, Paulinus, Sidonius, Venantius |
| *Hieremias* | shewa | 1 | 1 | 2 | Venantius (L); Arator (N); Prudentius, Venantius (E) |
| *Ananias* | shewa | 0 | 1 | 2 | Orientius (N); Arator (E) |

**Tier B** (601–1450), by name: *Tobias* 54 L, 2 N (47 of the long from Matthew of Vendôme's *Tobias*); *Helias*
14/3; *Iosias* 10/2; *Urias* 9/2; *Abias* 7/0 (Hildebert); *Messias* 9/0; *Ezechias* 2/13; *Zacharias* 1/13 (seven
poets short, Hildebert once long); *Esaias/Isaias* 2/11 (Peter Riga and Rangerius long); *Ochozias* 0/4 (Hildebert,
synizesis); *Ananias* 0/1; *Hieremias* 0/1; *Malachias* 0/2; *Banaias* 0/1; *Matthias* 4/2; *Abdias* 3/0;
*Sophonias* 1/0; *Azarias* 1/0.

**Tier C** (after 1450): *Matthias* 11/0 (four poets); *Helias* 2/0; *Tobias* 2/1; *Urias* 1/0; *Messias* 1/0;
*Esaias* 0/2 and *Hieremias* 0/1 (Cervinus); *Zacharias* 0/1.

## Result

**Under the criteria: "anything else".** The vowel group is short, as the dictionaries say (Tier A 0 L / 11 N; B 2/12).
But the consonant group is not mostly long: in Tier A it is 14 long against 17 not long (45%), and it splits by name.
*Elias* and *Abia* are always long, *Ezechias*, *Zacharias* and *Ananias* never. The 12-09 rule (every consonant + *-ias*
name long) is therefore not what the poets did, and neither is a single rule for all the names.

**What the split follows** (seen after the counting, so a pattern to test, not a pre-registered finding): the Hebrew.
The names whose *i* the poets lengthen have *-iyyāh* (*Ēlīyyāh*, *ʾĂḇīyyāh*; in Tier B *Yōšīyyāhû*, *ʾŪrīyyāh*,
*Ṭōḇīyyāh*); the names they keep short have shewa (*Zəḵaryāh*, *Yəšaʿyāhû*, *Yirməyāhû*, *Ḥănanyāh*, *ʾĂḥazyāh*).
Counting the two Hebrew classes over the whole survey:

| Tier | *-iyyāh* L / N | shewa or vowel L / N |
|---|---|---|
| A | 13 / 7 (all 7 *Ezechias*) | 1 / 21 |
| B | 96 / 22 (13 *Ezechias*) | 8 / 31 |
| C | 5 / 1 | 0 / 4 |

Leaving *Ezechias* aside, the *-iyyāh* names are long in 13 of 13 early instances and 94 of 103 medieval ones; the
shewa names are short in 21 of 22 and 31 of 39. The Greek agrees where it shows quantity: WH writes ει (long ι) in
*Elias*, *Ozias* and *Iosias*, all *-iyyāh*. *Ezechias* (*Ḥizqīyyāh*) is the one consistent exception: short in three
early poets and four medieval ones, with plain ι in the Greek. The medieval long *Abdias*, *Sophonias*, *Azarias* and
*Matthias* (shewa) are few, late and mostly from the 11th–12th centuries, when stress had begun to lengthen the
accented *i*; Renaissance *Matthias* is long throughout.

**Limits.** The pattern was found, not predicted. Many names (*Sedecias*, *Helcias*, *Adonias*, *Nerias*, *Amasias*,
*Nehemias*, *Sophonias* early) have no counted early instance, so for them the rule would be extrapolated from the
Hebrew. Matthew of Vendôme weighs heavily on *Tobias*. The scanner takes other words' quantities from the dictionaries
and may misjudge a rare word; every Tier A line was looked at in the table above, but only the eight named under
Sources were scanned by hand in full.

## Options (for Nathan)

1. **Follow the poets** (my recommendation, on the evidence above). Long *ī* where the Hebrew has *-iyyāh*: *Ēlīās*,
   *Jōsīās*, *Ozīās*, *Ūrīās*, *Ābīās*, *Tōbīās*, *Sedecīās*, *Helcīās*, *Adōnīās*, *Nerīās*…; short where it has
   shewa or a vowel: *Zachariās*, *Jēremiās*, *Ēsāiās*, *Āzariās*, *Sophoniās*, *Abdiās*, *Nehemiās*, *Ananiās*,
   *Ochoziās*, *Amasiās*, *Barachiās*, *Jechoniās*, *Godoliās*, *Semeiās*…; *Ezechiās* short, the attested exception.
   One rule, with a reason that can be printed in the front matter's note on signs. It undoes much of 12-09 and of
   today's stragglers, including five book titles (*Jēremīās*, *Zacharīās*, *Abdīās*, *Sophonīās*, *Malachīās*;
   *Malachias* is Hebrew *Malʾāḵī*, not a *-yāh* name, and its two medieval lines are short). Each name would first
   be classed by its WLC pointing, in a proposal, before anything is applied.
2. **Keep the stress rule** (12-09 as it stands): every consonant + *-ias* name long, the *-aiās/-eiās* names short.
   It matches how the names are stressed in church Latin, but the macrons in this edition mark quantity, and the
   early poets contradict it for *Zacharias*, *Ezechias* and *Ananias* (and are split on *Hieremias*, 1 long, 1 not).
3. **Short everywhere except where verse shows a long *ī*** (*Elias*, *Abias*, *Iosias*, *Urias*, *Tobias*,
   *Messias*, *Matthias*). Closest to the evidence, but it leaves the unattested names to default rather than to a
   rule.

Nothing in `text/` has been changed by this survey.

**Decision:** option 1, follow the poets (Nathan, 2026-12-19: "Follow the poets"); the changes are proposed in `ias-poets.md`.
