# 3 Esdras 1–9: fixes to the draft (phase 2)

*2026-12-10.* Fixes to `text/draft/1ES.usfm` before the verse readers start. Applied with `python -m pipeline review apply
data/review/1esd1-9-draft-fixes.md --write`. The printed text (`text/orig/1ES.usfm`) keeps everything as 1738 prints it.
The draft already has 4:34 *recurrat* (the read line said so when the draft was built; the printed text keeps *eodem r currat*),
and no *G.*/*L.*/*H.* marks or asterisks inside verses (the *G. L.* line before 1:1 is in the read lines only).

## 1. 5:14 *Ad Adonicane*, a misprint for *Ab*

**Decision:** accept (Claude, 2026-12-10, under "Approved for now": a misprint, corrected in the edited text as Tobit's §3–4)

The list reads *A Sada …*, *A Bagoi …*, and 1750 prints *Ab Adonicane* (reader 04, row 723). The Greek has the same list
(Brenton 5:14 *Υἱοὶ Ἀδωνικὰν*).

    **Apply:** `1Esd.5.14` la: `Ad Adonicane` → `Ab Adonicane`

## 2. 1:10 *Semeias*, 2:15 *deportata* (verse reader r1)

**Decision:** accept (Claude, 2026-12-10, under "Approved for now")

1:10: 1738 prints *Semeias*; the draft's *Semejas* came from the i/j rule applied between vowels, but the settled 2 Chronicles
35:9 (the same man, Castellio's own Latin) has *Semeiās*. 2:15: 1738 divides *de-/portata* at a line end with no hyphen (as
Tobit's *cu/jusdam*); one word.

    **Apply:** `1Esd.1.10` la: `Semejas` → `Semeias`
    **Apply:** `1Esd.2.15` la: `de portata` → `deportata`

## 3. 4:1 *siluit* (verse reader r2)

**Decision:** accept (Claude, 2026-12-10, under "Approved for now")

1738 prints *siluit*, the perfect of *sileo*; the draft's *silvit* came from the u/v rule applied to a vowel (as §2's *Semejas*).

    **Apply:** `1Esd.4.1` la: `silvit` → `siluit`

## 4. Verse reader r3's fixes, and two long ſ misreadings (5:5, 5:8, 5:47, 6:11, 6:16, 6:29, 8:2, 8:39)

**Decision:** accept (Claude, 2026-12-10, under "Approved for now"; 6:11, 6:16 and 8:39 checked on the reading sheets)

- 5:5 *Sarajae*, 5:8 *Reesaja*, 8:2 *Sarajam*: 1738 prints the i (*Saraiæ*, *Reesaia*, *Saraiam*); the draft's j is the i/j rule
  between vowels, as §2. The settled Ezra 7:1 and Nehemiah have *Saraiam*, *Saraiæ*.
- 5:47 *po stulant*: 1738 divides *po/stulant* at a line end with no hyphen; one word.
- 6:29 *adivventur*: 1738 prints *adiuuentur*; the u/v rule misapplied. *adjuventur*.
- 6:11 and 8:39 *fumus*: the page has a long ſ (*ſu-/mus*, sheets 069 row 963 and 090 row 1267, the f of *fluuium* two lines
  above having its crossbar and this letter none): *sumus*, misread as *fumus* in phase 1. Corrected in the read lines and proposed
  for the printed text in `1esd-orig-fixes.md`.
- 6:16 *captivam*: the page has *capti-/uum* (sheet 070 row 984, enlarged: the second letter a broken u, not an a), as 1750
  prints; misread *uam* in phase 1. *captivum*. Corrected in the read lines and `1esd-orig-fixes.md`.

    **Apply:** `1Esd.5.5` la: `Sarajae` → `Saraiae`
    **Apply:** `1Esd.5.8` la: `Reesaja` → `Reesaia`
    **Apply:** `1Esd.8.2` la: `Sarajam` → `Saraiam`
    **Apply:** `1Esd.5.47` la: `po stulant` → `postulant`
    **Apply:** `1Esd.6.29` la: `adivventur` → `adjuventur`
    **Apply:** `1Esd.6.11` la: `fumus` → `sumus`
    **Apply:** `1Esd.8.39` la: `fumus` → `sumus`
    **Apply:** `1Esd.6.16` la: `captivam` → `captivum`

## 5. Verse reader r4's fixes (chapters 8–9)

**Decision:** accept (Claude, 2026-12-10, under "Approved for now")

The i/j rule applied between vowels in eleven names where 1738 prints i (as §2 and §4); and 8:30 *Ionathae*, whose initial
consonantal I the rule missed (*Jonathae*, as the settled books' *Jōnāthān*).

    **Apply:** `1Esd.8.2` la: `Zarajam` → `Zaraiam`
    **Apply:** `1Esd.8.32` la: `Zarajas` → `Zaraias`
    **Apply:** `1Esd.8.41` la: `Semejae` → `Semeiae`
    **Apply:** `1Esd.8.45` la: `Osajam` → `Osaiam`
    **Apply:** `1Esd.9.26` la: `Banajas` → `Banaias`
    **Apply:** `1Esd.9.33` la: `Bannaja` → `Bannaia`
    **Apply:** `1Esd.9.35` la: `Banajas` → `Banaias`
    **Apply:** `1Esd.9.35` la: `Zabadajas` → `Zabadaias`
    **Apply:** `1Esd.9.48` la: `Sabbataja` → `Sabbataia`
    **Apply:** `1Esd.9.48` la: `Autaja` → `Autaia`
    **Apply:** `1Esd.9.48` la: `Maeanaja` → `Maeanaia`
    **Apply:** `1Esd.8.30` la: `Ionathae` → `Jonathae`

## 6. The proofreader's fixes (p1, 2026-12-11)

**Decision:** accept (Claude, 2026-12-11, under "Approved for now")

The u/v rule applied to a vowel in two names (as §4's *adivventur*): 1738 prints *Ieuel* (8:37) and *Iuel* (9:34, 9:35), the
Greek Γεουήλ, Ἰουήλ. Besides (not draft fixes): 8:36 *Astatho*, which the stem rule *astat → adstat* respelt, kept by a row in
`data/rules/exceptions.tsv`; *Cœlesyria* (1738's ligature, seven times), whose œ `macronize.ligatures` had left apart as a co-
compound's, now joined (coel- excepted beside coep-, coet-).

    **Apply:** `1Esd.8.37` la: `Jevel` → `Jeuel`
    **Apply:** `1Esd.9.34` la: `Ivel` → `Juel`
    **Apply:** `1Esd.9.35` la: `Ivel` → `Juel`
