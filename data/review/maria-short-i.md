# *Maria* or *Marīa*: the evidence, and a proposal

Written 2026-12-27, at Nathan's "Can you run a deeper review of the evidence for long or short i in Maria?" The edition
prints *Marīa* 69 times (Mary and Miriam; one is in the note at Exod 6:20). Applied 2026-12-27 (Nathan: "Apply all four").

**Recommendation: *Maria*, short.** It is what the poets before the middle of the 5th century always sang, what the Greek and the
Hebrew give, what the Renaissance humanists went back to, and what the *-ias* rule Nathan chose on 2026-12-19 ("Follow
the poets") gives for a name of this shape. The long *ī* is real Latin too, from Sedulius on, and is the usual medieval form.

## The poets

Source: the texts cached for `ias-verse-survey.md` (Corpus Corporum and the Latin Library), every verse line with *Maria*, *-ae*
or *-am*. A scanner written for this check tried each hexameter and pentameter with the *i* long and short, other words'
quantities coming from the macron database; a line counts only where one length alone fits. Lines it could not read in tiers A
and C, and three short ones in B, were scanned by hand. Every line, with its result, is in `maria-verse-survey.tsv`; the
same line in two editions counts once. The cached texts were chosen for the *-ias* names, so this is a large sample, not
every line there is.

| Poet | Date | Short | Long |
|---|---|---|---|
| Juvencus | c. 330 | 11 | 0 |
| Damasus (the attribution of these poems not checked) | d. 384 | 2 | 0 |
| Prudentius | c. 405 | 3 | 0 |
| Paulinus of Nola | d. 431 | 4 | 0 |
| **Sedulius** | c. 450 | 1 | 5 |
| Sidonius (of Miriam) | c. 480 | 1 | 0 |
| Avitus | d. 518 | 2 | 0 |
| Arator | c. 544 | 0 | 3 |
| Venantius Fortunatus | d. c. 600 | 0 | 11 |
| **To c. 600** | | **24** | **19** |
| Medieval, 601–1450 (with undated pieces) | | 7 | 70 |
| After 1450 | | 14 | 4 |

- **Before Sedulius: 20 short, none long.** Juvencus *Detulit ad Mariae dimissus uirginis aures*; Prudentius *nec mea post Mariam
  potis es perfringere iura*; Paulinus *ad Mariam molitur iter*.
- **Sedulius has both**: *Quis fuit ille nitor, Mariae cum Christus ab aluo* (short), *Angelus intactae cecinit properata
  Mariae* (long). His hymn *A solis ortus cardine* needs it long too (*Natum Maria uirgine*, iambic, not in the table).
- **From Arator on it is long**, and so through the Middle Ages (Alcuin, Hrabanus, Flodoard, Hildebert). This is the *Marīa* of
  the church's hymns and of the spoken stress *Marī́a*.
- **The humanists went back to the short *i***: Mantuan, Bonomo, Cervinus, and, in Castellio's own time, Melanchthon (*Frigida in
  hoc tumulo Mariae sunt ossa sepulta*), Gwalther of Zurich and Michel de l'Hospital (6 of 6). Long: Zovenzoni once,
  Fürstenberg three times.
- **Both were known to be possible.** Balde (d. 1668) jokes on it in one hexameter: *Quid refert: Mariam cantaveris, anne
  MARIAM?*, the first short, the second long.

**Limits.** Ennodius' one line (*Quid laude dignum Mariae*, iambic) is irregular and not counted. Medieval hymns in accentual or
lyric metres, the *Carmina Burana* and the like are left out. No verse of Castellio's own with the name was found.

## The languages behind it

- **Hebrew** *Miryām* (WLC מִרְיָם, Exod 15:20, Num 12:1): a shewa before the *y*, no long *i*. It is the shape of *Zəkaryāh*, not
  *ʾĒliyyāh*: `brief.md`'s rule gives the short *i* (*Zachariās*) there.
- **Greek** Μαρία, Μαριάμ: written with ι in the SBLGNT, the TR and Brenton's Septuagint. Wiktionary marks it short (Μᾰρῐ́ᾱ).
  No Greek verse was read: the one page tried for Nonnus was missing.

## The dictionaries

- **Lewis & Short** gives both lengths. **Gaffiot** marks the *a* short and leaves the *i* unmarked, so it does not decide.
- **Wiktionary** heads the entry *Marīa*, but says the early Christian poets have *Maria*, as in Greek, and that *Marīa* is common from
  the 6th century. The survey agrees, and puts the first long *i* a century earlier, in Sedulius.
- **The macron database** knows both, and the settled *Marīa* came from its frequency in the text, not from a decision on the evidence
  (none was found in `HUMAN.md` or `brief.md`).

## What it would cost

- The stress moves: *Mária*, not the church's *Marī́a*, which most readers know from *Avē Marīa*.
- *Maria* then looks like *maria* "seas" but for its capital. The ablative stays distinct, *Mariā*.
- The alternative is to keep *Marīa* as a name with its own established Latin form, as *Matthīās* and *Malāchīās* were kept by
  Nathan's call.

## The proposal

**Decision:** accept all (Nathan, 2026-12-27: "Apply all four")

1. **Exod** (3)
   **Apply:** `Exod.6.20` la: `Mōsem et Marīam` → `Mōsem et Mariam`
   **Apply:** `Exod.6.20` la: `Marīam eōrum sorōrem’` → `Mariam eōrum sorōrem’`
   **Apply:** `Exod.15.20` la: `Marīa` → `Maria`
2. **Num** (8)
   **Apply:** `Num.12.1` la: `Marīa` → `Maria`
   **Apply:** `Num.12.4` la: `Marīæ` → `Mariæ`
   **Apply:** `Num.12.5` la: `Marīam` → `Mariam`
   **Apply:** `Num.12.10` la: `Marīa` → `Maria`
   **Apply:** `Num.12.15` la: `Marīa per` → `Maria per`
   **Apply:** `Num.12.15` la: `Marīam` → `Mariam`
   **Apply:** `Num.20.1` la: `Marīa` → `Maria`
   **Apply:** `Num.26.59` la: `Marīam` → `Mariam`
3. **Deut** (1)
   **Apply:** `Deut.24.9` la: `Marīam` → `Mariam`
4. **1Chr** (2)
   **Apply:** `1Chr.4.17` la: `Marīam` → `Mariam`
   **Apply:** `1Chr.6.3` la: `Marīa` → `Maria`
5. **Mic** (1)
   **Apply:** `Mic.6.4` la: `Marīā` → `Mariā`
6. **Matt** (11)
   **Apply:** `Matt.1.16` la: `Marīæ` → `Mariæ`
   **Apply:** `Matt.1.18` la: `Marīa` → `Maria`
   **Apply:** `Matt.1.20` la: `Marīam` → `Mariam`
   **Apply:** `Matt.2.11` la: `Marīā` → `Mariā`
   **Apply:** `Matt.13.55` la: `Marīa` → `Maria`
   **Apply:** `Matt.27.56` la: `Marīa Magdalēna,` → `Maria Magdalēna,`
   **Apply:** `Matt.27.56` la: `Marīa Jācōbī` → `Maria Jācōbī`
   **Apply:** `Matt.27.61` la: `Marīa Magdalēna` → `Maria Magdalēna`
   **Apply:** `Matt.27.61` la: `Marīa, ē` → `Maria, ē`
   **Apply:** `Matt.28.1` la: `Marīa Magdalēna` → `Maria Magdalēna`
   **Apply:** `Matt.28.1` la: `Marīa spectātum` → `Maria spectātum`
7. **Mark** (8)
   **Apply:** `Mark.6.3` la: `Marīæ` → `Mariæ`
   **Apply:** `Mark.15.40` la: `Marīa Magdalēna` → `Maria Magdalēna`
   **Apply:** `Mark.15.40` la: `Marīa Jācōbī` → `Maria Jācōbī`
   **Apply:** `Mark.15.47` la: `Marīā Magdalēnā` → `Mariā Magdalēnā`
   **Apply:** `Mark.15.47` la: `Marīā Jōsis` → `Mariā Jōsis`
   **Apply:** `Mark.16.1` la: `Marīa Magdalēna` → `Maria Magdalēna`
   **Apply:** `Mark.16.1` la: `Marīa Jācōbī` → `Maria Jācōbī`
   **Apply:** `Mark.16.9` la: `Marīæ` → `Mariæ`
8. **Luke** (17)
   **Apply:** `Luke.1.27` la: `Marīa` → `Maria`
   **Apply:** `Luke.1.30` la: `Marīa` → `Maria`
   **Apply:** `Luke.1.34` la: `Marīa` → `Maria`
   **Apply:** `Luke.1.38` la: `Marīa` → `Maria`
   **Apply:** `Luke.1.39` la: `Marīa` → `Maria`
   **Apply:** `Luke.1.41` la: `Marīæ` → `Mariæ`
   **Apply:** `Luke.1.46` la: `Marīa` → `Maria`
   **Apply:** `Luke.1.56` la: `Marīa` → `Maria`
   **Apply:** `Luke.2.5` la: `Marīā` → `Mariā`
   **Apply:** `Luke.2.16` la: `Marīam` → `Mariam`
   **Apply:** `Luke.2.19` la: `Marīa` → `Maria`
   **Apply:** `Luke.2.34` la: `Marīam` → `Mariam`
   **Apply:** `Luke.8.2` la: `Marīā` → `Mariā`
   **Apply:** `Luke.10.39` la: `Marīa` → `Maria`
   **Apply:** `Luke.10.42` la: `Marīa` → `Maria`
   **Apply:** `Luke.24.10` la: `Marīa et` → `Maria et`
   **Apply:** `Luke.24.10` la: `Marīa Jācōbī` → `Maria Jācōbī`
9. **John** (15)
   **Apply:** `John.11.1` la: `Marīæ` → `Mariæ`
   **Apply:** `John.11.2` la: `Marīa` → `Maria`
   **Apply:** `John.11.19` la: `Marīam` → `Mariam`
   **Apply:** `John.11.20` la: `Marīa` → `Maria`
   **Apply:** `John.11.28` la: `Marīam` → `Mariam`
   **Apply:** `John.11.31` la: `Marīam` → `Mariam`
   **Apply:** `John.11.32` la: `Marīa` → `Maria`
   **Apply:** `John.11.45` la: `Marīam` → `Mariam`
   **Apply:** `John.12.3` la: `Marīa` → `Maria`
   **Apply:** `John.19.25` la: `Marīa Cleophæ` → `Maria Cleophæ`
   **Apply:** `John.19.25` la: `Marīa Magdalēna.` → `Maria Magdalēna.`
   **Apply:** `John.20.1` la: `Marīa` → `Maria`
   **Apply:** `John.20.11` la: `Marīa` → `Maria`
   **Apply:** `John.20.16` la: `Marīa` → `Maria`
   **Apply:** `John.20.18` la: `Marīa` → `Maria`
10. **Acts** (2)
   **Apply:** `Acts.1.14` la: `Marīā` → `Mariā`
   **Apply:** `Acts.12.12` la: `Marīæ` → `Mariæ`
11. **Rom** (1)
   **Apply:** `Rom.16.6` la: `Marīam` → `Mariam`

## On applying

Add to `brief.md`'s names rules: *Maria* (Mary, Miriam), short *i*. Change *Marīā* to *Mariā* in `data/decisions/Acts.forms.tsv` (1:14) and
`Mic.forms.tsv` (6:4), rebuild the gold and run the tests.
