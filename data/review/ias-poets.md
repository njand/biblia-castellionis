# The *-ias* names as the poets scanned them

Proposed 2026-12-19, on Nathan's "Follow the poets" (option 1 of `ias-verse-survey.md`). That survey found that the
early Christian poets lengthen the *i* of a Hebrew *-yāh* name where the Hebrew has *-iyyāh* (hireq and a doubled yod:
*Ēlīās*, *Ābīa*; in medieval verse *Jōsīās*, *Ūrīās*, *Tōbīās*), and keep it short where the Hebrew has a shewa or a
full vowel before *-yāh* (*Zachariās*, *Ēsāiās*, *Jēremiās*, *Ananiās*, *Ochoziās*), with *Ezechiās* short against
its *-iyyāh*. This file applies that to every name in `text/`. It undoes most of `ias-names.md` (2026-12-09) and of
`ias-stragglers.md` (this morning) for the shewa names.

## The rule proposed (for `brief.md`, replacing the *-ias* bullet)

- **Names in *-ias*** from Hebrew *-yāh*/*-yāhû*: the *i* is long where the Hebrew has *-iyyāh(û)* (*Ēlīās*,
  *Jōsīās*, *Ozīās*, *Sedecīās*, *Tōbīās*), short where it has a shewa or a full vowel before *-yāh* (*Zachariās*,
  *Jēremiās*, *Abdiās*, *Ēsāiās*, *Semeiās*), as the Christian Latin poets scan them (`data/review/ias-verse-survey.md`).
  *Ezechiās* is short: the poets scan it so from Paulinus on. A name in the Apocrypha or the New Testament follows the
  Hebrew name it renders; a name with no *-yāh* (*Malāchiās*, *Attariās*) follows decision 52 (Nathan, 2026-12-19,
  `data/review/ias-poets.md`).

## How each name was classed

Each name's verses were read in the WLC (aligned to the KJV's numbering by `parallel.aligned`), and the *-yāh* word that
matches the Latin name was read for the vowel before the *yāh*. Names in 1 Esdras and Baruch, which have no Hebrew,
follow the name of Ezra, Nehemiah or Chronicles they render (named in each item). The Apply lines change only the *i*:
the long *ā* of the ending and every other mark stay.

**Stays long** (*-iyyāh* in the WLC): *Ēlīās* (*ʾĒlîyyāhû*), *Jōsīās*, *Ozīās* and *Uzīās* (*ʿUzzîyyāhû*),
*Sedecīās*, *Helcīās*, *Adōnīās*, *Nerīās*, *Ūrīās*, *Ābīās*, *Ahīās* and *Achīās* (*ʾĂḥîyyāh*), *Tōbīās*,
*Anthōthīās*, *Bocc*īās (*Buqqîyyāhû*), *Hōdīās*, *Haggīās*, *Jehīās*, *Jerīās*, *Malchīās*/*Melchīās*/*Malcīās*/
*Melcīās* (*Malkîyyāh*), *Jesīās* in 1 Chronicles and *Issīās* (*Yiššîyyāh*), *Jezīās* (*Yizzîyyāh*), *Jaazīās* in
1 Chr 24, *Jabnīæ* in 1 Chr 9:8; in 1 Esdras *Eddīās* (Jeziah) and *Aedīās* (Eliah). Also the names that are not
*-yāh* names and are long by decision 52 or a settled call: *Messīās*, *Marīa*, *Samarīa* the city, *Jamnīa*,
*Antiochīa*, *Seleucīa*, *Attalīa*, *Philadelphīa* (Greek ει), *Berīa*, *Barīa*, *Bārīās*, *Japhīa*, *Jezlīa*,
*Nasīa*, *Cīa*, *Zīa*, *Gīa*, *Aphīa*, *Magpīas*, *Līa*.

**Not proposed** (no certain Hebrew counterpart): 1 Esd 9:26 *Asibīās*, 9:34 *Pædīās*, 9:44 *Nabarīā*; they stay
as they are. The short names already short stay short (*Ēsāiās*, *Banaiās*, *Semeiās*, *Saraiās*, *Maaseiās*…).

**Not reachable by Apply lines**, to change by hand with the items they follow (the book titles, item 1, 2, 9, 10,
11 and 114; the front matter with 9 and 114):
- `text/JER.usfm` `\h`, `\toc1`, `\toc2`, `\mt1` *Jēremīās* → *Jēremiās*
- `text/ZEC.usfm` the same four, *Zacharīās* → *Zachariās*
- `text/NEH.usfm` the same four, *Nehemīās* → *Nehemiās*
- `text/OBA.usfm` the same four, *Abdīās* → *Abdiās*
- `text/ZEP.usfm` the same four, *Sophonīās* → *Sophoniās*
- `text/MAL.usfm` the same four, *Malāchīās* → *Malāchiās* (only if item 114 is accepted)
- `text/FRT.usfm` line 22: *post Nehemīam* → *Nehemiam*, *post Malāchīam* → *Malāchiam* (114), and *Nehemīās*
  → *Nehemiās*

**`data/decisions/*.forms.tsv`**: every row whose word an accepted Apply line changes is changed to match, with
"; the *i* made short as the poets scan it (`brief.md`; ias-poets.md, Nathan 2026-12-19)" added to its note.


## 1. The shewa names

Names whose Hebrew has a shewa before *-yāh*. The early poets scan *Zacharias* and *Ananias* short every time and *Hieremias* once each way; no early poet uses the others.

**Decision:** accept all (Nathan, 2026-12-19: "Apply 1–5, keep 6 long")

1. *Jēremīās* → *Jēremiās* (155 words): Jeremiah, WLC *Yirməyāhû* (Jer 1:1). Verse: Arator short; Venantius once long, once either.
   **Apply:** `2Kgs.23.31` la: `Jēremīæ` → `Jēremiæ`
   **Apply:** `2Kgs.24.18` la: `Jēremīæ` → `Jēremiæ`
   **Apply:** `1Chr.5.24` la: `Jēremīās` → `Jēremiās`
   **Apply:** `1Chr.12.4` la: `Jēremīās` → `Jēremiās`
   **Apply:** `1Chr.12.10` la: `Jēremīās` → `Jēremiās`
   **Apply:** `1Chr.12.13` la: `Jēremīās` → `Jēremiās`
   **Apply:** `2Chr.35.25` la: `Jēremīās` → `Jēremiās`
   **Apply:** `2Chr.36.12` la: `Jēremīæ` → `Jēremiæ`
   **Apply:** `2Chr.36.21` la: `Jēremīæ` → `Jēremiæ`
   **Apply:** `2Chr.36.22` la: `Jēremīæ` → `Jēremiæ`
   **Apply:** `Ezra.1.1` la: `Jēremīæ` → `Jēremiæ`
   **Apply:** `Neh.10.2` la: `Jēremīās` → `Jēremiās`
   **Apply:** `Neh.12.1` la: `Jēremīās` → `Jēremiās`
   **Apply:** `Neh.12.12` la: `Jēremīæ` → `Jēremiæ`
   **Apply:** `Neh.12.34` la: `Jēremīā` → `Jēremiā`
   **Apply:** `Ps.67.0` la: `Jēremīæ et` → `Jēremiæ et`
   **Apply:** `Ps.67.0` la: `Jēremīæ` → `Jēremiæ`
   **Apply:** `Ps.137.0` la: `Jēremīam` → `Jēremiam`
   **Apply:** `Jer.1.1` la: `Jēremīæ` → `Jēremiæ`
   **Apply:** `Jer.1.11` la: `Jēremīā` → `Jēremiā`
   **Apply:** `Jer.7.1` la: `Jēremīam` → `Jēremiam`
   **Apply:** `Jer.10.11` la: `Jēremīam` → `Jēremiam`
   **Apply:** `Jer.11.1` la: `Jēremīam` → `Jēremiam`
   **Apply:** `Jer.14.1` la: `Jēremīam` → `Jēremiam`
   **Apply:** `Jer.18.1` la: `Jēremīam` → `Jēremiam`
   **Apply:** `Jer.18.18` la: `Jēremīam` → `Jēremiam`
   **Apply:** `Jer.19.14` la: `Jēremīās` → `Jēremiās`
   **Apply:** `Jer.20.1` la: `Jēremīam` → `Jēremiam`
   **Apply:** `Jer.20.2` la: `Jēremīam` → `Jēremiam`
   **Apply:** `Jer.20.3` la: `Jēremīās` → `Jēremiās`
   **Apply:** `Jer.21.1` la: `Jēremīam` → `Jēremiam`
   **Apply:** `Jer.21.3` la: `Jēremīās` → `Jēremiās`
   **Apply:** `Jer.24.3` la: `Jēremīā` → `Jēremiā`
   **Apply:** `Jer.25.1` la: `Jēremīam` → `Jēremiam`
   **Apply:** `Jer.25.2` la: `Jēremīās` → `Jēremiās`
   **Apply:** `Jer.25.13` la: `Jēremīās` → `Jēremiās`
   **Apply:** `Jer.26.7` la: `Jēremīam` → `Jēremiam`
   **Apply:** `Jer.26.8` la: `Jēremīās` → `Jēremiās`
   **Apply:** `Jer.26.9` la: `Jēremīam` → `Jēremiam`
   **Apply:** `Jer.26.12` la: `Jēremīās` → `Jēremiās`
   **Apply:** `Jer.26.20` la: `Jēremīæ` → `Jēremiæ`
   **Apply:** `Jer.26.24` la: `Jēremīæ` → `Jēremiæ`
   **Apply:** `Jer.27.1` la: `Jēremīam` → `Jēremiam`
   **Apply:** `Jer.28.5` la: `Jēremīās` → `Jēremiās`
   **Apply:** `Jer.28.10` la: `Jēremīæ` → `Jēremiæ`
   **Apply:** `Jer.28.11` la: `Jēremīās` → `Jēremiās`
   **Apply:** `Jer.28.15` la: `Jēremīās` → `Jēremiās`
   **Apply:** `Jer.29.1` la: `Jēremīās` → `Jēremiās`
   **Apply:** `Jer.29.27` la: `Jēremīam` → `Jēremiam`
   **Apply:** `Jer.29.29` la: `Jēremīā` → `Jēremiā`
   **Apply:** `Jer.29.30` la: `Jēremīā` → `Jēremiā`
   **Apply:** `Jer.30.1` la: `Jēremīam` → `Jēremiam`
   **Apply:** `Jer.32.1` la: `Jēremīam` → `Jēremiam`
   **Apply:** `Jer.32.2` la: `Jēremīā` → `Jēremiā`
   **Apply:** `Jer.32.6` la: `Jēremīās` → `Jēremiās`
   **Apply:** `Jer.32.26` la: `Jēremīam` → `Jēremiam`
   **Apply:** `Jer.33.1` la: `Jēremīā` → `Jēremiā`
   **Apply:** `Jer.33.19` la: `Jēremīā` → `Jēremiā`
   **Apply:** `Jer.33.23` la: `Jēremīam` → `Jēremiam`
   **Apply:** `Jer.34.1` la: `Jēremīam` → `Jēremiam`
   **Apply:** `Jer.34.6` la: `Jēremīās` → `Jēremiās`
   **Apply:** `Jer.34.8` la: `Jēremīam` → `Jēremiam`
   **Apply:** `Jer.34.12` la: `Jēremīam` → `Jēremiam`
   **Apply:** `Jer.35.1` la: `Jēremīam` → `Jēremiam`
   **Apply:** `Jer.35.3` la: `Jēremīæ` → `Jēremiæ`
   **Apply:** `Jer.35.12` la: `Jēremīam` → `Jēremiam`
   **Apply:** `Jer.35.18` la: `Jēremīās` → `Jēremiās`
   **Apply:** `Jer.36.1` la: `Jēremīā` → `Jēremiā`
   **Apply:** `Jer.36.4` la: `Jēremīās` → `Jēremiās`
   **Apply:** `Jer.36.4` la: `Jēremīæ` → `Jēremiæ`
   **Apply:** `Jer.36.5` la: `Jēremīās` → `Jēremiās`
   **Apply:** `Jer.36.8` la: `Jēremīās` → `Jēremiās`
   **Apply:** `Jer.36.10` la: `Jēremīæ` → `Jēremiæ`
   **Apply:** `Jer.36.19` la: `Jēremīās` → `Jēremiās`
   **Apply:** `Jer.36.26` la: `Jēremīam` → `Jēremiam`
   **Apply:** `Jer.36.27` la: `Jēremīam` → `Jēremiam`
   **Apply:** `Jer.36.27` la: `Jēremīæ` → `Jēremiæ`
   **Apply:** `Jer.36.32` la: `Jēremīās` → `Jēremiās`
   **Apply:** `Jer.36.32` la: `Jēremīæ` → `Jēremiæ`
   **Apply:** `Jer.37.2` la: `Jēremīam` → `Jēremiam`
   **Apply:** `Jer.37.3` la: `Jēremīam` → `Jēremiam`
   **Apply:** `Jer.37.4` la: `Jēremīās` → `Jēremiās`
   **Apply:** `Jer.37.6` la: `Jēremīā` → `Jēremiā`
   **Apply:** `Jer.37.12` la: `Jēremīās` → `Jēremiās`
   **Apply:** `Jer.37.13` la: `Jēremīam` → `Jēremiam`
   **Apply:** `Jer.37.14` la: `Jēremīæ` → `Jēremiæ`
   **Apply:** `Jer.37.15` la: `Jēremīam` → `Jēremiam`
   **Apply:** `Jer.37.16` la: `Jēremīās` → `Jēremiās`
   **Apply:** `Jer.37.17` la: `Jēremīās` → `Jēremiās`
   **Apply:** `Jer.37.21` la: `Jēremīam` → `Jēremiam`
   **Apply:** `Jer.37.21` la: `Jēremīās` → `Jēremiās`
   **Apply:** `Jer.38.1` la: `Jēremīam` → `Jēremiam`
   **Apply:** `Jer.38.6` la: `Jēremīam` → `Jēremiam`
   **Apply:** `Jer.38.6` la: `Jēremīās` → `Jēremiās`
   **Apply:** `Jer.38.7` la: `Jēremīam` → `Jēremiam`
   **Apply:** `Jer.38.9` la: `Jēremīæ` → `Jēremiæ`
   **Apply:** `Jer.38.10` la: `Jēremīam` → `Jēremiam`
   **Apply:** `Jer.38.11` la: `Jēremīam` → `Jēremiam`
   **Apply:** `Jer.38.12` la: `Jēremīās` → `Jēremiās`
   **Apply:** `Jer.38.13` la: `Jēremīās` → `Jēremiās`
   **Apply:** `Jer.38.14` la: `Jēremīam` → `Jēremiam`
   **Apply:** `Jer.38.15` la: `Jēremīās` → `Jēremiās`
   **Apply:** `Jer.38.16` la: `Jēremīæ` → `Jēremiæ`
   **Apply:** `Jer.38.17` la: `Jēremīās` → `Jēremiās`
   **Apply:** `Jer.38.20` la: `Jēremīās` → `Jēremiās`
   **Apply:** `Jer.38.27` la: `Jēremīam` → `Jēremiam`
   **Apply:** `Jer.38.28` la: `Jēremīās` → `Jēremiās`
   **Apply:** `Jer.39.11` la: `Jēremīā` → `Jēremiā`
   **Apply:** `Jer.39.13` la: `Jēremīam` → `Jēremiam`
   **Apply:** `Jer.39.15` la: `Jēremīam` → `Jēremiam`
   **Apply:** `Jer.40.1` la: `Jēremīam` → `Jēremiam`
   **Apply:** `Jer.40.5` la: `Jēremīās` → `Jēremiās`
   **Apply:** `Jer.40.6` la: `Jēremīās` → `Jēremiās`
   **Apply:** `Jer.42.1` la: `Jēremīam` → `Jēremiam`
   **Apply:** `Jer.42.4` la: `Jēremīās` → `Jēremiās`
   **Apply:** `Jer.42.5` la: `Jēremīam` → `Jēremiam`
   **Apply:** `Jer.42.7` la: `Jēremīās` → `Jēremiās`
   **Apply:** `Jer.43.1` la: `Jēremīās` → `Jēremiās`
   **Apply:** `Jer.43.2` la: `Jēremīæ` → `Jēremiæ`
   **Apply:** `Jer.43.6` la: `Jēremīam` → `Jēremiam`
   **Apply:** `Jer.43.8` la: `Jēremīam` → `Jēremiam`
   **Apply:** `Jer.44.1` la: `Jēremīam` → `Jēremiam`
   **Apply:** `Jer.44.15` la: `Jēremīæ` → `Jēremiæ`
   **Apply:** `Jer.44.20` la: `Jēremīās` → `Jēremiās`
   **Apply:** `Jer.44.24` la: `Jēremīās` → `Jēremiās`
   **Apply:** `Jer.45.1` la: `Jēremīās` → `Jēremiās`
   **Apply:** `Jer.45.1` la: `Jēremīæ` → `Jēremiæ`
   **Apply:** `Jer.46.1` la: `Jēremīam` → `Jēremiam`
   **Apply:** `Jer.46.13` la: `Jēremīam` → `Jēremiam`
   **Apply:** `Jer.47.1` la: `Jēremīam` → `Jēremiam`
   **Apply:** `Jer.49.34` la: `Jēremīam` → `Jēremiam`
   **Apply:** `Jer.50.1` la: `Jēremīam` → `Jēremiam`
   **Apply:** `Jer.51.59` la: `Jēremīā` → `Jēremiā`
   **Apply:** `Jer.51.60` la: `Jēremīās` → `Jēremiās`
   **Apply:** `Jer.51.64` la: `Jēremīæ` → `Jēremiæ`
   **Apply:** `Jer.52.1` la: `Jēremīæ` → `Jēremiæ`
   **Apply:** `Lam.1.0` la: `Jēremīās` → `Jēremiās`
   **Apply:** `Dan.9.2` la: `Jēremīæ` → `Jēremiæ`
   **Apply:** `1Esd.1.29` la: `Jēremīæ` → `Jēremiæ`
   **Apply:** `1Esd.1.32` la: `Jēremīās` → `Jēremiās`
   **Apply:** `1Esd.1.47` la: `Jēremīæ` → `Jēremiæ`
   **Apply:** `1Esd.1.57` la: `Jēremīæ` → `Jēremiæ`
   **Apply:** `1Esd.2.1` la: `Jēremīæ` → `Jēremiæ`
   **Apply:** `1Esd.9.34` la: `Jēremīās` → `Jēremiās`
   **Apply:** `2Esd.2.18` la: `Jēremīam` → `Jēremiam`
   **Apply:** `Tob.2.10` la: `Jēremīās` → `Jēremiās`
   **Apply:** `Sir.49.7` la: `Jēremīā` → `Jēremiā`
   **Apply:** `2Macc.2.1` la: `Jēremīam` → `Jēremiam`
   **Apply:** `2Macc.2.4` la: `Jēremīās` → `Jēremiās`
   **Apply:** `2Macc.2.7` la: `Jēremīās` → `Jēremiās`
   **Apply:** `2Macc.15.14` la: `Jēremīās` → `Jēremiās`
   **Apply:** `2Macc.15.15` la: `Jēremīam` → `Jēremiam`
   **Apply:** `Matt.2.17` la: `Jēremīā` → `Jēremiā`
   **Apply:** `Matt.16.14` la: `Jēremīam` → `Jēremiam`
   **Apply:** `Matt.27.9` la: `Jēremīā` → `Jēremiā`
2. *Zacharīās* → *Zachariās* (75 words): Zechariah, *Zəḵaryāh(û)* (Zech 1:1, 2 Chr 24:20). Verse: short in all 8 early lines (Juvencus, Paulinus, Sidonius, Venantius) and 13 of 14 medieval.
   **Apply:** `2Kgs.14.29` la: `Zacharīās` → `Zachariās`
   **Apply:** `2Kgs.15.8` la: `Zacharīās` → `Zachariās`
   **Apply:** `2Kgs.15.11` la: `Zacharīæ` → `Zachariæ`
   **Apply:** `2Kgs.18.2` la: `Zacharīæ` → `Zachariæ`
   **Apply:** `1Chr.5.7` la: `Zacharīās` → `Zachariās`
   **Apply:** `1Chr.9.21` la: `Zacharīās` → `Zachariās`
   **Apply:** `1Chr.9.37` la: `Zacharīās` → `Zachariās`
   **Apply:** `1Chr.15.18` la: `Zacharīam` → `Zachariam`
   **Apply:** `1Chr.15.20` la: `Zacharīās` → `Zachariās`
   **Apply:** `1Chr.15.24` la: `Zacharīās` → `Zachariās`
   **Apply:** `1Chr.16.5` la: `Zacharīās` → `Zachariās`
   **Apply:** `1Chr.24.25` la: `Zacharīās` → `Zachariās`
   **Apply:** `1Chr.26.2` la: `Zacharīās` → `Zachariās`
   **Apply:** `1Chr.26.11` la: `Zacharīam` → `Zachariam`
   **Apply:** `1Chr.26.14` la: `Zacharīæ` → `Zachariæ`
   **Apply:** `1Chr.27.21` la: `Zacharīæ` → `Zachariæ`
   **Apply:** `2Chr.17.7` la: `Zacharīam` → `Zachariam`
   **Apply:** `2Chr.20.14` la: `Zacharīæ` → `Zachariæ`
   **Apply:** `2Chr.21.2` la: `Zacharīam` → `Zachariam`
   **Apply:** `2Chr.24.20` la: `Zacharīās,` → `Zachariās,`
   **Apply:** `2Chr.24.20` la: `Zacharīās` → `Zachariās`
   **Apply:** `2Chr.26.5` la: `Zacharīæ` → `Zachariæ`
   **Apply:** `2Chr.29.1` la: `Zacharīæ` → `Zachariæ`
   **Apply:** `2Chr.29.13` la: `Zacharīās` → `Zachariās`
   **Apply:** `2Chr.35.8` la: `Zacharīās` → `Zachariās`
   **Apply:** `Ezra.5.1` la: `Zacharīā` → `Zachariā`
   **Apply:** `Ezra.6.14` la: `Zacharīā` → `Zachariā`
   **Apply:** `Ezra.8.3` la: `Zacharīās` → `Zachariās`
   **Apply:** `Ezra.8.11` la: `Zacharīās` → `Zachariās`
   **Apply:** `Ezra.8.16` la: `Zacharīam` → `Zachariam`
   **Apply:** `Ezra.10.26` la: `Zacharīās` → `Zachariās`
   **Apply:** `Neh.8.4` la: `Zacharīā` → `Zachariā`
   **Apply:** `Neh.11.4` la: `Zacharīam` → `Zachariam`
   **Apply:** `Neh.11.5` la: `Zacharīæ` → `Zachariæ`
   **Apply:** `Neh.11.12` la: `Zacharīæ` → `Zachariæ`
   **Apply:** `Neh.12.16` la: `Zacharīās` → `Zachariās`
   **Apply:** `Neh.12.35` la: `Zacharīā` → `Zachariā`
   **Apply:** `Neh.12.41` la: `Zacharīās` → `Zachariās`
   **Apply:** `Ps.138.0` la: `Zacharīæ\f` → `Zachariæ\f`
   **Apply:** `Ps.138.0` la: `Zacharīæ` → `Zachariæ`
   **Apply:** `Ps.139.0` la: `Zacharīæ, cum essent dispersī\f` → `Zachariæ, cum essent dispersī\f`
   **Apply:** `Ps.139.0` la: `Zacharīæ` → `Zachariæ`
   **Apply:** `Ps.146.0` la: `Zacharīæ\f` → `Zachariæ\f`
   **Apply:** `Ps.146.0` la: `Zacharīæ` → `Zachariæ`
   **Apply:** `Ps.148.0` la: `Zacharīæ\f` → `Zachariæ\f`
   **Apply:** `Ps.148.0` la: `Zacharīæ` → `Zachariæ`
   **Apply:** `Isa.8.2` la: `Zacharīā` → `Zachariā`
   **Apply:** `Zech.1.1` la: `Zacharīā` → `Zachariā`
   **Apply:** `Zech.1.7` la: `Zacharīam` → `Zachariam`
   **Apply:** `Zech.7.1` la: `Zacharīam` → `Zachariam`
   **Apply:** `Zech.7.8` la: `Zacharīam` → `Zachariam`
   **Apply:** `1Esd.1.9` la: `Zacharīās` → `Zachariās`
   **Apply:** `1Esd.1.15` la: `Zacharīā` → `Zachariā`
   **Apply:** `1Esd.5.8` la: `Zacharīā` → `Zachariā`
   **Apply:** `1Esd.6.1` la: `Zacharīās` → `Zachariās`
   **Apply:** `1Esd.7.3` la: `Zacharīā` → `Zachariā`
   **Apply:** `1Esd.8.27` la: `Zacharīās` → `Zachariās`
   **Apply:** `1Esd.8.28` la: `Zacharīæ` → `Zachariæ`
   **Apply:** `1Esd.8.35` la: `Zacharīās` → `Zachariās`
   **Apply:** `1Esd.8.41` la: `Zacharīæ` → `Zachariæ`
   **Apply:** `1Esd.9.27` la: `Zacharīās` → `Zachariās`
   **Apply:** `2Esd.1.40` la: `Zacharīæ` → `Zachariæ`
   **Apply:** `1Macc.5.18` la: `Zacharīæ` → `Zachariæ`
   **Apply:** `1Macc.5.56` la: `Zacharīæ` → `Zachariæ`
   **Apply:** `Matt.23.35` la: `Zacharīæ` → `Zachariæ`
   **Apply:** `Luke.1.5` la: `Zacharīās` → `Zachariās`
   **Apply:** `Luke.1.12` la: `Zacharīās` → `Zachariās`
   **Apply:** `Luke.1.13` la: `Zacharīā` → `Zachariā`
   **Apply:** `Luke.1.18` la: `Zacharīās` → `Zachariās`
   **Apply:** `Luke.1.21` la: `Zacharīam` → `Zachariam`
   **Apply:** `Luke.1.40` la: `Zacharīæ` → `Zachariæ`
   **Apply:** `Luke.1.59` la: `Zacharīam` → `Zachariam`
   **Apply:** `Luke.1.67` la: `Zacharīās` → `Zachariās`
   **Apply:** `Luke.3.2` la: `Zacharīæ` → `Zachariæ`
   **Apply:** `Luke.11.51` la: `Zacharīæ` → `Zachariæ`
3. *Āzarīās* → *Āzariās* (71 words): Azariah, *ʿĂzaryāh(û)* (2 Chr 15:1, Dan 1:6).
   **Apply:** `1Kgs.4.2` la: `Āzarīās` → `Āzariās`
   **Apply:** `1Kgs.4.5` la: `Āzarīās` → `Āzariās`
   **Apply:** `2Kgs.14.21` la: `Āzarīam` → `Āzariam`
   **Apply:** `2Kgs.15.1` la: `Āzarīās` → `Āzariās`
   **Apply:** `2Kgs.15.6` la: `Āzarīæ` → `Āzariæ`
   **Apply:** `2Kgs.15.7` la: `Āzarīā` → `Āzariā`
   **Apply:** `2Kgs.15.8` la: `Āzarīæ` → `Āzariæ`
   **Apply:** `2Kgs.15.13` la: `Āzarīæ` → `Āzariæ`
   **Apply:** `2Kgs.15.17` la: `Āzarīæ` → `Āzariæ`
   **Apply:** `2Kgs.15.23` la: `Āzarīæ` → `Āzariæ`
   **Apply:** `2Kgs.15.27` la: `Āzarīæ` → `Āzariæ`
   **Apply:** `2Kgs.15.30` la: `Āzarīās` → `Āzariās`
   **Apply:** `2Kgs.15.30` la: `Āzarīæ` → `Āzariæ`
   **Apply:** `1Chr.2.8` la: `Āzarīās` → `Āzariās`
   **Apply:** `1Chr.2.38` la: `Āzarīam` → `Āzariam`
   **Apply:** `1Chr.2.39` la: `Āzarīās` → `Āzariās`
   **Apply:** `1Chr.3.12` la: `Āzarīam` → `Āzariam`
   **Apply:** `1Chr.3.12` la: `Āzarīās` → `Āzariās`
   **Apply:** `1Chr.6.9` la: `Āzarīam` → `Āzariam`
   **Apply:** `1Chr.6.9` la: `Āzarīās` → `Āzariās`
   **Apply:** `1Chr.6.10` la: `Āzarīam` → `Āzariam`
   **Apply:** `1Chr.6.11` la: `Āzarīās` → `Āzariās`
   **Apply:** `1Chr.6.13` la: `Āzarīam` → `Āzariam`
   **Apply:** `1Chr.6.14` la: `Āzarīās` → `Āzariās`
   **Apply:** `1Chr.6.36` la: `Āzarīæ` → `Āzariæ`
   **Apply:** `1Chr.9.11` la: `Āzarīās` → `Āzariās`
   **Apply:** `2Chr.15.1` la: `Āzarīās` → `Āzariās`
   **Apply:** `2Chr.15.8` la: `Āzarīæ` → `Āzariæ`
   **Apply:** `2Chr.21.2` la: `Āzarīam, Jehīēlem,` → `Āzariam, Jehīēlem,`
   **Apply:** `2Chr.21.2` la: `Āzarīam` → `Āzariam`
   **Apply:** `2Chr.23.1` la: `Āzarīam Jerōhāmī` → `Āzariam Jerōhāmī`
   **Apply:** `2Chr.23.1` la: `Āzarīam` → `Āzariam`
   **Apply:** `2Chr.26.1` la: `Āzarīās` → `Āzariās`
   **Apply:** `2Chr.26.17` la: `Āzarīās` → `Āzariās`
   **Apply:** `2Chr.26.20` la: `Āzarīās` → `Āzariās`
   **Apply:** `2Chr.28.12` la: `Āzarīās` → `Āzariās`
   **Apply:** `2Chr.29.12` la: `Āzarīæ` → `Āzariæ`
   **Apply:** `2Chr.29.12` la: `Āzarīās` → `Āzariās`
   **Apply:** `2Chr.31.10` la: `Āzarīās` → `Āzariās`
   **Apply:** `2Chr.31.13` la: `Āzarīās,` → `Āzariās,`
   **Apply:** `2Chr.31.13` la: `Āzarīās` → `Āzariās`
   **Apply:** `Ezra.7.1` la: `Āzarīam` → `Āzariam`
   **Apply:** `Ezra.7.3` la: `Āzarīam` → `Āzariam`
   **Apply:** `Neh.3.23` la: `Āzarīās` → `Āzariās`
   **Apply:** `Neh.3.24` la: `Āzarīæ` → `Āzariæ`
   **Apply:** `Neh.7.7` la: `Āzarīā` → `Āzariā`
   **Apply:** `Neh.8.7` la: `Āzarīās` → `Āzariās`
   **Apply:** `Neh.10.2` la: `Āzarīās` → `Āzariās`
   **Apply:** `Neh.12.33` la: `Āzarīā` → `Āzariā`
   **Apply:** `Jer.43.2` la: `Āzarīās` → `Āzariās`
   **Apply:** `Dan.1.6` la: `Āzarīās` → `Āzariās`
   **Apply:** `Dan.1.7` la: `Āzarīam` → `Āzariam`
   **Apply:** `Dan.1.11` la: `Āzarīæ` → `Āzariæ`
   **Apply:** `Dan.1.19` la: `Āzarīā` → `Āzariā`
   **Apply:** `Dan.2.17` la: `Āzarīæ` → `Āzariæ`
   **Apply:** `Dan.3.23` la: `Āzarīæ` → `Āzariæ`
   **Apply:** `Dan.3.23` la: `Āzarīās` → `Āzariās`
   **Apply:** `Dan.3.23` la: `Āzarīā et` → `Āzariā et`
   **Apply:** `Dan.3.23` la: `Āzarīā` → `Āzariā`
   **Apply:** `1Esd.8.2` la: `Āzarīam` → `Āzariam`
   **Apply:** `1Esd.9.43` la: `Āzarīā` → `Āzariā`
   **Apply:** `1Esd.9.48` la: `Āzarīā` → `Āzariā`
   **Apply:** `Tob.5.21` la: `Āzarīās` → `Āzariās`
   **Apply:** `Tob.6.7` la: `Āzarīā` → `Āzariā`
   **Apply:** `Tob.9.2` la: `Āzarīā` → `Āzariā`
   **Apply:** `Tob.12.5` la: `Āzarīā` → `Āzariā`
   **Apply:** `1Macc.2.59` la: `Āzarīās` → `Āzariās`
   **Apply:** `1Macc.5.18` la: `Āzarīam` → `Āzariam`
   **Apply:** `1Macc.5.56` la: `Āzarīās` → `Āzariās`
   **Apply:** `1Macc.5.60` la: `Āzarīās` → `Āzariās`
   **Apply:** `Matt.1.8` la: `Āzarīās` → `Āzariās`
4. *Ananīās* → *Ananiās* (48 words): Hananiah, *Ḥănanyāh(û)* (Jer 28:1, Dan 1:6); Acts' Ananias the same name. Verse: Orientius short, Arator either.
   **Apply:** `1Chr.3.19` la: `Ananīās` → `Ananiās`
   **Apply:** `1Chr.3.21` la: `Ananīæ` → `Ananiæ`
   **Apply:** `1Chr.8.24` la: `Ananīās` → `Ananiās`
   **Apply:** `1Chr.25.4` la: `Ananīās` → `Ananiās`
   **Apply:** `1Chr.25.23` la: `Ananīæ` → `Ananiæ`
   **Apply:** `2Chr.26.11` la: `Ananīā` → `Ananiā`
   **Apply:** `Neh.3.8` la: `Ananīās` → `Ananiās`
   **Apply:** `Neh.3.23` la: `Ananīæ` → `Ananiæ`
   **Apply:** `Neh.3.30` la: `Ananīās` → `Ananiās`
   **Apply:** `Neh.7.2` la: `Ananīæ` → `Ananiæ`
   **Apply:** `Neh.10.23` la: `Ananīās` → `Ananiās`
   **Apply:** `Neh.11.32` la: `Ananīam` → `Ananiam`
   **Apply:** `Neh.12.12` la: `Ananīās` → `Ananiās`
   **Apply:** `Neh.12.41` la: `Ananīās` → `Ananiās`
   **Apply:** `Jer.28.1` la: `Ananīās` → `Ananiās`
   **Apply:** `Jer.28.5` la: `Ananīæ` → `Ananiæ`
   **Apply:** `Jer.28.10` la: `Ananīās` → `Ananiās`
   **Apply:** `Jer.28.12` la: `Ananīā` → `Ananiā`
   **Apply:** `Jer.28.13` la: `Ananīæ` → `Ananiæ`
   **Apply:** `Jer.28.15` la: `Ananīā vāte` → `Ananiā vāte`
   **Apply:** `Jer.28.15` la: `Ananīā` → `Ananiā`
   **Apply:** `Jer.28.17` la: `Ananīās` → `Ananiās`
   **Apply:** `Jer.36.12` la: `Ananīæ` → `Ananiæ`
   **Apply:** `Jer.37.13` la: `Ananīæ` → `Ananiæ`
   **Apply:** `Dan.1.6` la: `Ananīās` → `Ananiās`
   **Apply:** `Dan.1.7` la: `Ananīam` → `Ananiam`
   **Apply:** `Dan.1.11` la: `Ananīæ` → `Ananiæ`
   **Apply:** `Dan.1.19` la: `Ananīā` → `Ananiā`
   **Apply:** `Dan.2.17` la: `Ananīæ` → `Ananiæ`
   **Apply:** `Dan.3.23` la: `Ananīā` → `Ananiā`
   **Apply:** `1Esd.5.17` la: `Ananīā` → `Ananiā`
   **Apply:** `1Esd.9.21` la: `Ananīās` → `Ananiās`
   **Apply:** `1Esd.9.29` la: `Ananīās` → `Ananiās`
   **Apply:** `1Esd.9.43` la: `Ananīā` → `Ananiā`
   **Apply:** `1Esd.9.48` la: `Ananīā` → `Ananiā`
   **Apply:** `Jdt.8.1` la: `Ananīam` → `Ananiam`
   **Apply:** `1Macc.2.59` la: `Ananīās` → `Ananiās`
   **Apply:** `Acts.5.1` la: `Ananīās` → `Ananiās`
   **Apply:** `Acts.5.3` la: `Ananīā` → `Ananiā`
   **Apply:** `Acts.5.5` la: `Ananīās` → `Ananiās`
   **Apply:** `Acts.9.10` la: `Ananīās` → `Ananiās`
   **Apply:** `Acts.9.10` la: `Ananīā` → `Ananiā`
   **Apply:** `Acts.9.12` la: `Ananīam` → `Ananiam`
   **Apply:** `Acts.9.13` la: `Ananīās` → `Ananiās`
   **Apply:** `Acts.9.17` la: `Ananīās` → `Ananiās`
   **Apply:** `Acts.22.12` la: `Ananīās` → `Ananiās`
   **Apply:** `Acts.23.2` la: `Ananīās` → `Ananiās`
   **Apply:** `Acts.24.1` la: `Ananīās` → `Ananiās`
5. *Hananīās* → *Hananiās* (1 word): Hananiah, *Ḥănanyāh* (Ezra 10:28).
   **Apply:** `Ezra.10.28` la: `Hananīās` → `Hananiās`
6. *Amasīās* → *Amasiās* (37 words): Amaziah, *ʾĂmaṣyāh(û)* (2 Kgs 14:1).
   **Apply:** `2Kgs.12.21` la: `Amasīās` → `Amasiās`
   **Apply:** `2Kgs.13.12` la: `Amasīā` → `Amasiā`
   **Apply:** `2Kgs.14.1` la: `Amasīās` → `Amasiās`
   **Apply:** `2Kgs.14.11` la: `Amasīās` → `Amasiās`
   **Apply:** `2Kgs.14.11` la: `Amasīā` → `Amasiā`
   **Apply:** `2Kgs.14.13` la: `Amasīam` → `Amasiam`
   **Apply:** `2Kgs.14.15` la: `Amasīā` → `Amasiā`
   **Apply:** `2Kgs.14.17` la: `Amasīās` → `Amasiās`
   **Apply:** `2Kgs.14.18` la: `Amasīæ` → `Amasiæ`
   **Apply:** `2Kgs.14.23` la: `Amasīæ` → `Amasiæ`
   **Apply:** `2Kgs.15.1` la: `Amasīæ` → `Amasiæ`
   **Apply:** `2Kgs.15.3` la: `Amasīās` → `Amasiās`
   **Apply:** `1Chr.3.12` la: `Amasīam` → `Amasiam`
   **Apply:** `1Chr.3.12` la: `Amasīās` → `Amasiās`
   **Apply:** `1Chr.4.34` la: `Amasīæ` → `Amasiæ`
   **Apply:** `1Chr.6.45` la: `Amasīæ` → `Amasiæ`
   **Apply:** `2Chr.17.16` la: `Amasīās` → `Amasiās`
   **Apply:** `2Chr.24.27` la: `Amasīās` → `Amasiās`
   **Apply:** `2Chr.25.5` la: `Amasīās` → `Amasiās`
   **Apply:** `2Chr.25.9` la: `Amasīās` → `Amasiās`
   **Apply:** `2Chr.25.10` la: `Amasīās` → `Amasiās`
   **Apply:** `2Chr.25.11` la: `Amasīās` → `Amasiās`
   **Apply:** `2Chr.25.13` la: `Amasīās` → `Amasiās`
   **Apply:** `2Chr.25.14` la: `Amasīās` → `Amasiās`
   **Apply:** `2Chr.25.16` la: `Amasīās` → `Amasiās`
   **Apply:** `2Chr.25.17` la: `Amasīās` → `Amasiās`
   **Apply:** `2Chr.25.20` la: `Amasīās` → `Amasiās`
   **Apply:** `2Chr.25.21` la: `Amasīā` → `Amasiā`
   **Apply:** `2Chr.25.23` la: `Amasīam` → `Amasiam`
   **Apply:** `2Chr.25.25` la: `Amasīās` → `Amasiās`
   **Apply:** `2Chr.25.26` la: `Amasīæ` → `Amasiæ`
   **Apply:** `2Chr.25.27` la: `Amasīās` → `Amasiās`
   **Apply:** `2Chr.26.1` la: `Amasīæ` → `Amasiæ`
   **Apply:** `2Chr.26.4` la: `Amasīam` → `Amasiam`
   **Apply:** `Amos.7.10` la: `Amasīās` → `Amasiās`
   **Apply:** `Amos.7.12` la: `Amasīās` → `Amasiās`
   **Apply:** `Amos.7.14` la: `Amasīæ` → `Amasiæ`
7. *Ochozīās* → *Ochoziās* (36 words): Ahaziah, *ʾĂḥazyāh(û)* (2 Kgs 1:2). Verse: Hildebert, four lines, not long.
   **Apply:** `1Kgs.22.40` la: `Ochozīās` → `Ochoziās`
   **Apply:** `1Kgs.22.49` la: `Ochozīās` → `Ochoziās`
   **Apply:** `1Kgs.22.51` la: `Ochozīās` → `Ochoziās`
   **Apply:** `2Kgs.1.2` la: `Ochozīās` → `Ochoziās`
   **Apply:** `2Kgs.1.17` la: `Ochozīās` → `Ochoziās`
   **Apply:** `2Kgs.1.18` la: `Ochozīæ` → `Ochoziæ`
   **Apply:** `2Kgs.8.24` la: `Ochozīās` → `Ochoziās`
   **Apply:** `2Kgs.8.29` la: `Ochozīās` → `Ochoziās`
   **Apply:** `2Kgs.9.16` la: `Ochozīās` → `Ochoziās`
   **Apply:** `2Kgs.9.21` la: `Ochozīās` → `Ochoziās`
   **Apply:** `2Kgs.9.23` la: `Ochozīa` → `Ochozia`
   **Apply:** `2Kgs.9.27` la: `Ochozīās` → `Ochoziās`
   **Apply:** `2Kgs.9.29` la: `Ochozīās` → `Ochoziās`
   **Apply:** `2Kgs.10.13` la: `Ochozīæ Jūdææ` → `Ochoziæ Jūdææ`
   **Apply:** `2Kgs.10.13` la: `Ochozīæ` → `Ochoziæ`
   **Apply:** `2Kgs.11.1` la: `Ochozīæ` → `Ochoziæ`
   **Apply:** `2Kgs.11.2` la: `Ochozīæ soror,` → `Ochoziæ soror,`
   **Apply:** `2Kgs.11.2` la: `Ochozīæ` → `Ochoziæ`
   **Apply:** `2Kgs.12.18` la: `Ochozīā` → `Ochoziā`
   **Apply:** `2Kgs.13.1` la: `Ochozīæ` → `Ochoziæ`
   **Apply:** `1Chr.3.11` la: `Ochozīam` → `Ochoziam`
   **Apply:** `1Chr.3.11` la: `Ochozīās` → `Ochoziās`
   **Apply:** `2Chr.20.35` la: `Ochozīā` → `Ochoziā`
   **Apply:** `2Chr.20.37` la: `Ochozīā` → `Ochoziā`
   **Apply:** `2Chr.21.17` la: `Ochozīās` → `Ochoziās`
   **Apply:** `2Chr.22.1` la: `Ochozīās ejus` → `Ochoziās ejus`
   **Apply:** `2Chr.22.1` la: `Ochozīās` → `Ochoziās`
   **Apply:** `2Chr.22.6` la: `Ochozīās` → `Ochoziās`
   **Apply:** `2Chr.22.7` la: `Ochozīæ` → `Ochoziæ`
   **Apply:** `2Chr.22.8` la: `Ochozīæ fīliōs,` → `Ochoziæ fīliōs,`
   **Apply:** `2Chr.22.8` la: `Ochozīæ` → `Ochoziæ`
   **Apply:** `2Chr.22.9` la: `Ochozīam` → `Ochoziam`
   **Apply:** `2Chr.22.9` la: `Ochozīæ` → `Ochoziæ`
   **Apply:** `2Chr.22.10` la: `Ochozīæ` → `Ochoziæ`
   **Apply:** `2Chr.22.11` la: `Ochozīæ fīlium,` → `Ochoziæ fīlium,`
   **Apply:** `2Chr.22.11` la: `Ochozīæ` → `Ochoziæ`
8. *Godolīās* → *Godoliās* (29 words): Gedaliah, *Gəḏalyāh(û)* (Jer 40:5).
   **Apply:** `2Kgs.25.22` la: `Godolīam` → `Godoliam`
   **Apply:** `2Kgs.25.23` la: `Godolīam` → `Godoliam`
   **Apply:** `2Kgs.25.24` la: `Godolīās` → `Godoliās`
   **Apply:** `1Chr.25.3` la: `Godolīās` → `Godoliās`
   **Apply:** `1Chr.25.9` la: `Godolīæ` → `Godoliæ`
   **Apply:** `Ezra.10.18` la: `Godolīās` → `Godoliās`
   **Apply:** `Jer.38.1` la: `Godolīās` → `Godoliās`
   **Apply:** `Jer.39.14` la: `Godolīæ` → `Godoliæ`
   **Apply:** `Jer.40.5` la: `Godolīam` → `Godoliam`
   **Apply:** `Jer.40.6` la: `Godolīam` → `Godoliam`
   **Apply:** `Jer.40.7` la: `Godolīam` → `Godoliam`
   **Apply:** `Jer.40.8` la: `Godolīam` → `Godoliam`
   **Apply:** `Jer.40.9` la: `Godolīās` → `Godoliās`
   **Apply:** `Jer.40.11` la: `Godolīam` → `Godoliam`
   **Apply:** `Jer.40.12` la: `Godolīam` → `Godoliam`
   **Apply:** `Jer.40.13` la: `Godolīam` → `Godoliam`
   **Apply:** `Jer.40.14` la: `Godolīā` → `Godoliā`
   **Apply:** `Jer.40.16` la: `Godolīās` → `Godoliās`
   **Apply:** `Jer.41.1` la: `Godolīam` → `Godoliam`
   **Apply:** `Jer.41.2` la: `Godolīam` → `Godoliam`
   **Apply:** `Jer.41.3` la: `Godolīā` → `Godoliā`
   **Apply:** `Jer.41.4` la: `Godolīam` → `Godoliam`
   **Apply:** `Jer.41.6` la: `Godolīam` → `Godoliam`
   **Apply:** `Jer.41.9` la: `Godolīam` → `Godoliam`
   **Apply:** `Jer.41.10` la: `Godolīam` → `Godoliam`
   **Apply:** `Jer.41.16` la: `Godolīam` → `Godoliam`
   **Apply:** `Jer.41.18` la: `Godolīam` → `Godoliam`
   **Apply:** `Jer.43.6` la: `Godolīæ` → `Godoliæ`
   **Apply:** `Zeph.1.1` la: `Godolīæ` → `Godoliæ`
9. *Nehemīās* → *Nehemiās* (20 words): Nehemiah, *Nəḥemyāh* (Neh 1:1).
   **Apply:** `Ezra.2.2` la: `Nehemīā` → `Nehemiā`
   **Apply:** `Neh.1.1` la: `Nehemīæ` → `Nehemiæ`
   **Apply:** `Neh.3.16` la: `Nehemīās` → `Nehemiās`
   **Apply:** `Neh.7.7` la: `Nehemīā` → `Nehemiā`
   **Apply:** `Neh.8.9` la: `Nehemīās` → `Nehemiās`
   **Apply:** `Neh.10.1` la: `Nehemīās` → `Nehemiās`
   **Apply:** `Neh.12.26` la: `Nehemīæ` → `Nehemiæ`
   **Apply:** `Neh.12.47` la: `Nehemīæ` → `Nehemiæ`
   **Apply:** `1Esd.5.8` la: `Nehemīā` → `Nehemiā`
   **Apply:** `1Esd.5.39` la: `Nehemīās` → `Nehemiās`
   **Apply:** `1Esd.9.50` la: `Nehemīās` → `Nehemiās`
   **Apply:** `Sir.49.16` la: `Nehemīās` → `Nehemiās`
   **Apply:** `2Macc.1.18` la: `Nehemīās` → `Nehemiās`
   **Apply:** `2Macc.1.20` la: `Nehemīās` → `Nehemiās`
   **Apply:** `2Macc.1.21` la: `Nehemīās` → `Nehemiās`
   **Apply:** `2Macc.1.23` la: `Nehemīā` → `Nehemiā`
   **Apply:** `2Macc.1.31` la: `Nehemīās` → `Nehemiās`
   **Apply:** `2Macc.1.33` la: `Nehemīās` → `Nehemiās`
   **Apply:** `2Macc.1.36` la: `Nehemīās` → `Nehemiās`
   **Apply:** `2Macc.2.13` la: `Nehemīæ` → `Nehemiæ`
10. *Sophonīās* → *Sophoniās* (12 words): Zephaniah, *Ṣəp̄anyāh(û)* (Zeph 1:1, Jer 21:1). One medieval line long (Peter Riga).
   **Apply:** `2Kgs.25.18` la: `Sophonīam` → `Sophoniam`
   **Apply:** `1Chr.6.36` la: `Sophonīæ` → `Sophoniæ`
   **Apply:** `Jer.21.1` la: `Sophonīam` → `Sophoniam`
   **Apply:** `Jer.29.25` la: `Sophonīam` → `Sophoniam`
   **Apply:** `Jer.29.29` la: `Sophonīās` → `Sophoniās`
   **Apply:** `Jer.37.3` la: `Sophonīam` → `Sophoniam`
   **Apply:** `Jer.52.24` la: `Sophonīam` → `Sophoniam`
   **Apply:** `Zeph.1.1` la: `Sophonīam` → `Sophoniam`
   **Apply:** `Zech.6.10` la: `Sophonīæ` → `Sophoniæ`
   **Apply:** `Zech.6.14` la: `Sophonīæ fīlius\f` → `Sophoniæ fīlius\f`
   **Apply:** `Zech.6.14` la: `Sophonīæ` → `Sophoniæ`
   **Apply:** `2Esd.1.40` la: `Sophonīæ` → `Sophoniæ`
11. *Abdīās* → *Abdiās* (14 words): Obadiah, *ʿŌḇaḏyāh(û)* (Obad 1, 1 Kgs 18:3). Three medieval lines long (Flodoard, Hildebert, Peter Riga), none early.
   **Apply:** `1Kgs.18.3` la: `Abdīam` → `Abdiam`
   **Apply:** `1Kgs.18.3` la: `Abdīās` → `Abdiās`
   **Apply:** `1Kgs.18.6` la: `Abdīās` → `Abdiās`
   **Apply:** `1Kgs.18.7` la: `Abdīās` → `Abdiās`
   **Apply:** `1Kgs.18.16` la: `Abdīās` → `Abdiās`
   **Apply:** `1Chr.3.21` la: `Abdīās` → `Abdiās`
   **Apply:** `1Chr.27.19` la: `Abdīæ` → `Abdiæ`
   **Apply:** `2Chr.17.7` la: `Abdīam` → `Abdiam`
   **Apply:** `2Chr.34.12` la: `Abdīās` → `Abdiās`
   **Apply:** `Ezra.8.9` la: `Abdīās` → `Abdiās`
   **Apply:** `Neh.10.5` la: `Abdīās` → `Abdiās`
   **Apply:** `Neh.12.25` la: `Abdīās` → `Abdiās`
   **Apply:** `Obad.1.1` la: `Abdīæ` → `Abdiæ`
   **Apply:** `2Esd.1.39` la: `Abdīæ` → `Abdiæ`
12. *Ōbadīās* → *Ōbadiās* (5 words): Obadiah, *ʿŌḇaḏyāh* (1 Chr 9:16).
   **Apply:** `1Chr.7.3` la: `Ōbadīās` → `Ōbadiās`
   **Apply:** `1Chr.8.38` la: `Ōbadīās` → `Ōbadiās`
   **Apply:** `1Chr.9.16` la: `Ōbadīās` → `Ōbadiās`
   **Apply:** `1Chr.9.44` la: `Ōbadīās` → `Ōbadiās`
   **Apply:** `1Chr.12.9` la: `Ōbadīās` → `Ōbadiās`
13. *Barachīās* → *Barachiās* (15 words): Berechiah, *Bereḵyāh(û)* (Zech 1:1, 1 Chr 6:39).
   **Apply:** `1Chr.3.20` la: `Barachīās` → `Barachiās`
   **Apply:** `1Chr.6.39` la: `Barachīæ` → `Barachiæ`
   **Apply:** `1Chr.9.16` la: `Barachīās` → `Barachiās`
   **Apply:** `1Chr.15.17` la: `Barachīæ` → `Barachiæ`
   **Apply:** `1Chr.15.23` la: `Barachīās` → `Barachiās`
   **Apply:** `2Chr.24.20` la: `Barachīæ` → `Barachiæ`
   **Apply:** `2Chr.28.12` la: `Barachīās` → `Barachiās`
   **Apply:** `Ezra.5.1` la: `Barachīæ` → `Barachiæ`
   **Apply:** `Neh.3.4` la: `Barachīæ` → `Barachiæ`
   **Apply:** `Neh.3.30` la: `Barachīæ` → `Barachiæ`
   **Apply:** `Neh.6.18` la: `Barachīæ` → `Barachiæ`
   **Apply:** `Isa.8.2` la: `Barachīæ` → `Barachiæ`
   **Apply:** `Zech.1.1` la: `Barachīæ` → `Barachiæ`
   **Apply:** `Zech.1.7` la: `Barachīæ` → `Barachiæ`
   **Apply:** `Matt.23.35` la: `Barachīæ` → `Barachiæ`
14. *Jechonīās* → *Jechoniās* (17 words): Jeconiah, *Yəḵonyāh* (Jer 24:1, Esth 2:6).
   **Apply:** `1Chr.3.16` la: `Jechonīās\f` → `Jechoniās\f`
   **Apply:** `1Chr.3.16` la: `Jechonīās` → `Jechoniās`
   **Apply:** `1Chr.3.17` la: `Jechonīæ` → `Jechoniæ`
   **Apply:** `Esth.2.6` la: `Jechonīā` → `Jechoniā`
   **Apply:** `Esth.10.3` la: `Jechonīā` → `Jechoniā`
   **Apply:** `Jer.24.1` la: `Jechonīam` → `Jechoniam`
   **Apply:** `Jer.27.20` la: `Jechonīam` → `Jechoniam`
   **Apply:** `Jer.28.4` la: `Jechonīam` → `Jechoniam`
   **Apply:** `Jer.29.2` la: `Jechonīās` → `Jechoniās`
   **Apply:** `Jer.37.1` la: `Jechonīā` → `Jechoniā`
   **Apply:** `1Esd.1.10` la: `Jechonīās` → `Jechoniās`
   **Apply:** `1Esd.8.95` la: `Jechonīās` → `Jechoniās`
   **Apply:** `Bar.1.3` la: `Jechonīā` → `Jechoniā`
   **Apply:** `Bar.1.9` la: `Jechonīam` → `Jechoniam`
   **Apply:** `Matt.1.11` la: `Jechonīam` → `Jechoniam`
   **Apply:** `Matt.1.11` la: `Jechonīās` → `Jechoniās`
   **Apply:** `Matt.1.12` la: `Jechonīās` → `Jechoniās`
15. *Chonīās* → *Choniās* (2 words): Coniah, *Konyāhû* (Jer 22:24, 28).
   **Apply:** `Jer.22.24` la: `Chonīās` → `Choniās`
   **Apply:** `Jer.22.28` la: `Chonīās` → `Choniās`
16. *Chonenīās* → *Choneniās* (6 words): Conaniah, *Kənanyāh(û)* (1 Chr 15:22, 2 Chr 31:12).
   **Apply:** `1Chr.15.22` la: `Chonenīās` → `Choneniās`
   **Apply:** `1Chr.15.27` la: `Chonenīās` → `Choneniās`
   **Apply:** `1Chr.26.29` la: `Chonenīās` → `Choneniās`
   **Apply:** `2Chr.31.12` la: `Chonenīā` → `Choneniā`
   **Apply:** `2Chr.31.13` la: `Chonenīæ` → `Choneniæ`
   **Apply:** `2Chr.35.9` la: `Chonenīās` → `Choneniās`
17. *Athalīās* → *Athaliās* (15 words): Athaliah, *ʿĂṯalyāh(û)* (2 Kgs 11:1, Ezra 8:7).
   **Apply:** `2Kgs.8.26` la: `Athalīam` → `Athaliam`
   **Apply:** `2Kgs.11.1` la: `Athalīa` → `Athalia`
   **Apply:** `2Kgs.11.3` la: `Athalīæ` → `Athaliæ`
   **Apply:** `2Kgs.11.3` la: `Athalīā` → `Athaliā`
   **Apply:** `2Kgs.11.13` la: `Athalīa` → `Athalia`
   **Apply:** `2Kgs.11.20` la: `Athalīā` → `Athaliā`
   **Apply:** `1Chr.8.26` la: `Athalīās` → `Athaliās`
   **Apply:** `2Chr.22.2` la: `Athalīam` → `Athaliam`
   **Apply:** `2Chr.22.10` la: `Athalīa` → `Athalia`
   **Apply:** `2Chr.22.11` la: `Athalīæ` → `Athaliæ`
   **Apply:** `2Chr.22.12` la: `Athalīā` → `Athaliā`
   **Apply:** `2Chr.23.12` la: `Athalīa` → `Athalia`
   **Apply:** `2Chr.23.21` la: `Athalīā` → `Athaliā`
   **Apply:** `2Chr.24.7` la: `Athalīæ` → `Athaliæ`
   **Apply:** `Ezra.8.7` la: `Athalīæ` → `Athaliæ`
18. *Amarīās* → *Amariās* (17 words): Amariah, *ʾĂmaryāh(û)* (1 Chr 6:7, Zeph 1:1).
   **Apply:** `1Chr.6.7` la: `Amarīam` → `Amariam`
   **Apply:** `1Chr.6.7` la: `Amarīās` → `Amariās`
   **Apply:** `1Chr.6.11` la: `Amarīam` → `Amariam`
   **Apply:** `1Chr.6.11` la: `Amarīās` → `Amariās`
   **Apply:** `1Chr.6.52` la: `Amarīās` → `Amariās`
   **Apply:** `1Chr.23.19` la: `Amarīās` → `Amariās`
   **Apply:** `1Chr.24.23` la: `Amarīās` → `Amariās`
   **Apply:** `2Chr.19.11` la: `Amarīās` → `Amariās`
   **Apply:** `2Chr.31.15` la: `Amarīās` → `Amariās`
   **Apply:** `Ezra.7.3` la: `Amarīam` → `Amariam`
   **Apply:** `Ezra.10.42` la: `Amarīās` → `Amariās`
   **Apply:** `Neh.10.3` la: `Amarīās` → `Amariās`
   **Apply:** `Neh.11.4` la: `Amarīam` → `Amariam`
   **Apply:** `Neh.12.2` la: `Amarīās` → `Amariās`
   **Apply:** `Neh.12.13` la: `Amarīæ` → `Amariæ`
   **Apply:** `Zeph.1.1` la: `Amarīæ` → `Amariæ`
   **Apply:** `1Esd.8.2` la: `Amarīam` → `Amariam`
19. *Romelīās* → *Romeliās* (13 words): Remaliah, *Rəmalyāhû* (2 Kgs 15:25).
   **Apply:** `2Kgs.15.25` la: `Romelīæ` → `Romeliæ`
   **Apply:** `2Kgs.15.27` la: `Romelīæ` → `Romeliæ`
   **Apply:** `2Kgs.15.30` la: `Romelīæ` → `Romeliæ`
   **Apply:** `2Kgs.15.32` la: `Romelīæ` → `Romeliæ`
   **Apply:** `2Kgs.15.37` la: `Romelīæ` → `Romeliæ`
   **Apply:** `2Kgs.16.1` la: `Romelīæ` → `Romeliæ`
   **Apply:** `2Kgs.16.5` la: `Romelīæ` → `Romeliæ`
   **Apply:** `2Chr.28.6` la: `Romelīæ` → `Romeliæ`
   **Apply:** `Isa.7.1` la: `Romelīæ` → `Romeliæ`
   **Apply:** `Isa.7.4` la: `Romelīæ` → `Romeliæ`
   **Apply:** `Isa.7.5` la: `Romelīæ` → `Romeliæ`
   **Apply:** `Isa.7.9` la: `Romelīæ` → `Romeliæ`
   **Apply:** `Isa.8.6` la: `Romelīæ` → `Romeliæ`
20. *Hasabīās* → *Hasabiās* (15 words): Hashabiah, *Ḥăšaḇyāh(û)* (1 Chr 6:45, Neh 3:17).
   **Apply:** `1Chr.6.45` la: `Hasabīæ` → `Hasabiæ`
   **Apply:** `1Chr.9.14` la: `Hasabīæ` → `Hasabiæ`
   **Apply:** `1Chr.25.3` la: `Hasabīās` → `Hasabiās`
   **Apply:** `1Chr.25.19` la: `Hasabīæ` → `Hasabiæ`
   **Apply:** `1Chr.26.30` la: `Hasabīās` → `Hasabiās`
   **Apply:** `1Chr.27.17` la: `Hasabīās` → `Hasabiās`
   **Apply:** `2Chr.35.9` la: `Hasabīās` → `Hasabiās`
   **Apply:** `Ezra.8.19` la: `Hasabīam` → `Hasabiam`
   **Apply:** `Ezra.8.24` la: `Hasabīam` → `Hasabiam`
   **Apply:** `Neh.3.17` la: `Hasabīās` → `Hasabiās`
   **Apply:** `Neh.10.11` la: `Hasabīās` → `Hasabiās`
   **Apply:** `Neh.11.15` la: `Hasabīæ` → `Hasabiæ`
   **Apply:** `Neh.11.22` la: `Hasabīæ` → `Hasabiæ`
   **Apply:** `Neh.12.21` la: `Hasabīās` → `Hasabiās`
   **Apply:** `Neh.12.24` la: `Hasabīās` → `Hasabiās`
21. *Hasabanīās* → *Hasabaniās* (1 word): Hashabneiah, *Ḥăšaḇnəyāh* (Neh 9:5).
   **Apply:** `Neh.3.10` la: `Hasabanīæ` → `Hasabaniæ`
22. *Hasabnīās* → *Hasabniās* (1 word): Hashabneiah, *Ḥăšaḇnəyāh* (Neh 10:25).
   **Apply:** `Neh.9.5` la: `Hasabnīās` → `Hasabniās`
23. *Hasadīās* → *Hasadiās* (1 word): Hasadiah, *Ḥăsaḏyāh* (1 Chr 3:20).
   **Apply:** `1Chr.3.20` la: `Hasadīās` → `Hasadiās`
24. *Saphatīās* → *Saphatiās* (11 words): Shephatiah, *Šəp̄aṭyāh(û)* (2 Sam 3:4, Jer 38:1).
   **Apply:** `2Sam.3.4` la: `Saphatīās` → `Saphatiās`
   **Apply:** `1Chr.3.3` la: `Saphatīās` → `Saphatiās`
   **Apply:** `1Chr.9.8` la: `Saphatīæ` → `Saphatiæ`
   **Apply:** `1Chr.12.5` la: `Saphatīās` → `Saphatiās`
   **Apply:** `1Chr.27.16` la: `Saphatīās` → `Saphatiās`
   **Apply:** `2Chr.21.2` la: `Saphatīam` → `Saphatiam`
   **Apply:** `Ezra.2.57` la: `Saphatīā` → `Saphatiā`
   **Apply:** `Neh.7.59` la: `Saphatīā` → `Saphatiā`
   **Apply:** `Neh.11.4` la: `Saphatīam` → `Saphatiam`
   **Apply:** `Jer.38.1` la: `Saphatīās` → `Saphatiās`
   **Apply:** `1Esd.8.32` la: `Saphatīā` → `Saphatiā`
25. *Sephatīās* → *Sephatiās* (3 words): Shephatiah, *Šəp̄aṭyāh* (Ezra 2:4).
   **Apply:** `Ezra.2.4` la: `Sephatīā` → `Sephatiā`
   **Apply:** `Ezra.8.8` la: `Sephatīā` → `Sephatiā`
   **Apply:** `Neh.7.9` la: `Sephatīā` → `Sephatiā`
26. *Sechenīās* → *Secheniās* (14 words): Shecaniah, *Šəḵanyāh(û)* (Ezra 8:3, 1 Chr 3:21).
   **Apply:** `1Chr.3.21` la: `Sechenīās` → `Secheniās`
   **Apply:** `1Chr.3.22` la: `Sechenīæ` → `Secheniæ`
   **Apply:** `1Chr.15.24` la: `Sechenīās` → `Secheniās`
   **Apply:** `1Chr.24.11` la: `Sechenīæ` → `Secheniæ`
   **Apply:** `2Chr.31.15` la: `Sechenīās` → `Secheniās`
   **Apply:** `Ezra.8.3` la: `Sechenīā` → `Secheniā`
   **Apply:** `Ezra.8.5` la: `Sechenīās` → `Secheniās`
   **Apply:** `Ezra.10.2` la: `Sechenīās` → `Secheniās`
   **Apply:** `Neh.3.29` la: `Sechenīæ` → `Secheniæ`
   **Apply:** `Neh.6.18` la: `Sechenīæ` → `Secheniæ`
   **Apply:** `Neh.10.10` la: `Sechenīās` → `Secheniās`
   **Apply:** `Neh.12.3` la: `Sechenīās` → `Secheniās`
   **Apply:** `Neh.12.14` la: `Sechenīæ` → `Secheniæ`
   **Apply:** `1Esd.8.29` la: `Sechenīās` → `Secheniās`
27. *Sabanīās* → *Sabaniās* (2 words): Shebaniah, *Šəḇanyāh* (Neh 9:4).
   **Apply:** `Neh.10.4` la: `Sabanīās` → `Sabaniās`
   **Apply:** `Neh.10.12` la: `Sabanīās` → `Sabaniās`
28. *Sebanīās* → *Sebaniās* (2 words): Shebaniah, *Šəḇanyāh* (Neh 10:4, 12).
   **Apply:** `Neh.9.4` la: `Sebanīās` → `Sebaniās`
   **Apply:** `Neh.9.5` la: `Sebanīās` → `Sebaniās`
29. *Sērēbīās* → *Sērēbiās* (9 words): Sherebiah, *Šērēḇyāh* (Ezra 8:18, Neh 8:7).
   **Apply:** `Ezra.8.18` la: `Sērēbīam` → `Sērēbiam`
   **Apply:** `Ezra.8.24` la: `Sērēbīam` → `Sērēbiam`
   **Apply:** `Neh.8.7` la: `Sērēbīās` → `Sērēbiās`
   **Apply:** `Neh.9.4` la: `Sērēbīās` → `Sērēbiās`
   **Apply:** `Neh.9.5` la: `Sērēbīās` → `Sērēbiās`
   **Apply:** `Neh.10.12` la: `Sērēbīās` → `Sērēbiās`
   **Apply:** `Neh.12.8` la: `Sērēbīās` → `Sērēbiās`
   **Apply:** `Neh.12.24` la: `Sērēbīās` → `Sērēbiās`
   **Apply:** `1Esd.8.53` la: `Sērēbīam` → `Sērēbiam`
30. *Mathanīās* → *Mathaniās* (13 words): Mattaniah, *Mattanyāh(û)* (1 Chr 9:15, Neh 11:17).
   **Apply:** `1Chr.9.15` la: `Mathanīās` → `Mathaniās`
   **Apply:** `1Chr.25.4` la: `Mathanīās` → `Mathaniās`
   **Apply:** `1Chr.25.16` la: `Mathanīæ` → `Mathaniæ`
   **Apply:** `2Chr.20.14` la: `Mathanīæ` → `Mathaniæ`
   **Apply:** `2Chr.29.13` la: `Mathanīās` → `Mathaniās`
   **Apply:** `Neh.11.17` la: `Mathanīās` → `Mathaniās`
   **Apply:** `Neh.11.22` la: `Mathanīæ` → `Mathaniæ`
   **Apply:** `Neh.12.8` la: `Mathanīās` → `Mathaniās`
   **Apply:** `Neh.12.25` la: `Mathanīās` → `Mathaniās`
   **Apply:** `Neh.12.35` la: `Mathanīam` → `Mathaniam`
   **Apply:** `Neh.13.13` la: `Mathanīæ` → `Mathaniæ`
   **Apply:** `1Esd.9.27` la: `Mathanīās` → `Mathaniās`
   **Apply:** `1Esd.9.31` la: `Mathanīās` → `Mathaniās`
31. *Mattanīās* → *Mattaniās* (6 words): Mattaniah, *Mattanyāh* (2 Kgs 24:17).
   **Apply:** `2Kgs.24.17` la: `Mattanīam` → `Mattaniam`
   **Apply:** `Ezra.10.26` la: `Mattanīās` → `Mattaniās`
   **Apply:** `Ezra.10.27` la: `Mattanīās` → `Mattaniās`
   **Apply:** `Ezra.10.30` la: `Mattanīās` → `Mattaniās`
   **Apply:** `Ezra.10.33` la: `Mattanīās` → `Mattaniās`
   **Apply:** `Ezra.10.37` la: `Mattanīās` → `Mattaniās`
32. *Mathathīās* → *Mathathiās* (8 words): Mattithiah, *Mattiṯyāh(û)* (1 Chr 9:31, Neh 8:4).
   **Apply:** `1Chr.9.31` la: `Mathathīās` → `Mathathiās`
   **Apply:** `1Chr.15.18` la: `Mathathīam` → `Mathathiam`
   **Apply:** `1Chr.15.21` la: `Mathathīās` → `Mathathiās`
   **Apply:** `1Chr.16.5` la: `Mathathīās` → `Mathathiās`
   **Apply:** `1Chr.25.3` la: `Mathathīās` → `Mathathiās`
   **Apply:** `1Chr.25.21` la: `Mathathīæ` → `Mathathiæ`
   **Apply:** `Ezra.10.43` la: `Mathathīās` → `Mathathiās`
   **Apply:** `Neh.8.4` la: `Mathathīā` → `Mathathiā`
33. *Nathanīās* → *Nathaniās* (16 words): Nethaniah, *Nəṯanyāh(û)* (Jer 40:8).
   **Apply:** `2Kgs.25.23` la: `Nathanīæ` → `Nathaniæ`
   **Apply:** `2Kgs.25.25` la: `Nathanīæ` → `Nathaniæ`
   **Apply:** `1Chr.25.2` la: `Nathanīās` → `Nathaniās`
   **Apply:** `1Chr.25.12` la: `Nathanīæ` → `Nathaniæ`
   **Apply:** `2Chr.17.8` la: `Nathanīam` → `Nathaniam`
   **Apply:** `Jer.36.14` la: `Nathanīæ` → `Nathaniæ`
   **Apply:** `Jer.40.8` la: `Nathanīæ` → `Nathaniæ`
   **Apply:** `Jer.40.14` la: `Nathanīæ` → `Nathaniæ`
   **Apply:** `Jer.40.15` la: `Nathanīæ` → `Nathaniæ`
   **Apply:** `Jer.41.1` la: `Nathanīæ` → `Nathaniæ`
   **Apply:** `Jer.41.2` la: `Nathanīæ` → `Nathaniæ`
   **Apply:** `Jer.41.6` la: `Nathanīæ` → `Nathaniæ`
   **Apply:** `Jer.41.9` la: `Nathanīæ` → `Nathaniæ`
   **Apply:** `Jer.41.10` la: `Nathanīæ` → `Nathaniæ`
   **Apply:** `Jer.41.11` la: `Nathanīæ` → `Nathaniæ`
   **Apply:** `1Esd.9.34` la: `Nathanīās` → `Nathaniās`
34. *Zabadīās* → *Zabadiās* (8 words): Zebadiah, *Zəḇaḏyāh(û)* (1 Chr 8:15, 2 Chr 17:8).
   **Apply:** `1Chr.8.15` la: `Zabadīās` → `Zabadiās`
   **Apply:** `1Chr.8.17` la: `Zabadīās` → `Zabadiās`
   **Apply:** `1Chr.12.7` la: `Zabadīās` → `Zabadiās`
   **Apply:** `1Chr.27.7` la: `Zabadīā` → `Zabadiā`
   **Apply:** `2Chr.17.8` la: `Zabadīam` → `Zabadiam`
   **Apply:** `2Chr.19.11` la: `Zabadīās` → `Zabadiās`
   **Apply:** `Ezra.8.8` la: `Zabadīās` → `Zabadiās`
   **Apply:** `Ezra.10.20` la: `Zabadīās` → `Zabadiās`
35. *Sabadīās* → *Sabadiās* (1 word): Zebadiah, *Zəḇaḏyāhû* (1 Chr 26:2).
   **Apply:** `1Chr.26.2` la: `Sabadīās` → `Sabadiās`
36. *Gamarīās* → *Gamariās* (5 words): Gemariah, *Gəmaryāh(û)* (Jer 36:10).
   **Apply:** `Jer.29.3` la: `Gamarīam` → `Gamariam`
   **Apply:** `Jer.36.10` la: `Gamarīæ` → `Gamariæ`
   **Apply:** `Jer.36.11` la: `Gamarīæ` → `Gamariæ`
   **Apply:** `Jer.36.12` la: `Gamarīam` → `Gamariam`
   **Apply:** `Jer.36.25` la: `Gamarīæ` → `Gamariæ`
37. *Selemīās* → *Selemiās* (10 words): Shelemiah, *Šelemyāh(û)* (Jer 36:14, Ezra 10:39).
   **Apply:** `Ezra.10.39` la: `Selemīās` → `Selemiās`
   **Apply:** `Ezra.10.41` la: `Selemīās` → `Selemiās`
   **Apply:** `Neh.3.30` la: `Selemīæ` → `Selemiæ`
   **Apply:** `Neh.13.13` la: `Selemīæ` → `Selemiæ`
   **Apply:** `Jer.36.14` la: `Selemīæ` → `Selemiæ`
   **Apply:** `Jer.36.26` la: `Selemīæ` → `Selemiæ`
   **Apply:** `Jer.37.3` la: `Selemīæ` → `Selemiæ`
   **Apply:** `Jer.37.13` la: `Selemīæ` → `Selemiæ`
   **Apply:** `Jer.38.1` la: `Selemīæ` → `Selemiæ`
   **Apply:** `1Esd.9.34` la: `Selemīās` → `Selemiās`
38. *Meselemīās* → *Meselemiās* (5 words): Meshelemiah, *Məšelemyāh(û)* (1 Chr 9:21, 26:1).
   **Apply:** `1Chr.9.21` la: `Meselemīæ` → `Meselemiæ`
   **Apply:** `1Chr.26.1` la: `Meselemīās` → `Meselemiās`
   **Apply:** `1Chr.26.2` la: `Meselemīæ` → `Meselemiæ`
   **Apply:** `1Chr.26.9` la: `Meselemīās` → `Meselemiās`
   **Apply:** `1Chr.26.14` la: `Meselemīæ` → `Meselemiæ`
39. *Rohobīās* → *Rohobiās* (4 words): Rehabiah, *Rəḥaḇyāh(û)* (1 Chr 23:17).
   **Apply:** `1Chr.23.17` la: `Rohobīās` → `Rohobiās`
   **Apply:** `1Chr.23.17` la: `Rohobīæ` → `Rohobiæ`
   **Apply:** `1Chr.24.21` la: `Rohobīæ` → `Rohobiæ`
   **Apply:** `1Chr.26.25` la: `Rohobīās` → `Rohobiās`
40. *Jecamīās* → *Jecamiās* (2 words): Jekamiah, *Yəqamyāh* (1 Chr 2:41, 3:18).
   **Apply:** `1Chr.2.41` la: `Jecamīam` → `Jecamiam`
   **Apply:** `1Chr.2.41` la: `Jecamīās` → `Jecamiās`
41. *Jercemīās* → *Jercemiās* (1 word): Jekamiah, *Yəqamyāh* (1 Chr 3:18).
   **Apply:** `1Chr.3.18` la: `Jercemīās` → `Jercemiās`
42. *Nadabīās* → *Nadabiās* (1 word): Nedabiah, *Nəḏaḇyāh* (1 Chr 3:18).
   **Apply:** `1Chr.3.18` la: `Nadabīās` → `Nadabiās`
43. *Naarīās* → *Naariās* (3 words): Neariah, *Nəʿaryāh* (1 Chr 3:22, 4:42).
   **Apply:** `1Chr.3.22` la: `Naarīās` → `Naariās`
   **Apply:** `1Chr.3.23` la: `Naarīæ` → `Naariæ`
   **Apply:** `1Chr.4.42` la: `Naarīā` → `Naariā`
44. *Saarīās* → *Saariās* (2 words): Sheariah, *Šəʿaryāh* (1 Chr 8:38, 9:44).
   **Apply:** `1Chr.8.38` la: `Saarīās` → `Saariās`
   **Apply:** `1Chr.9.44` la: `Saarīās` → `Saariās`
45. *Saharīās* → *Sahariās* (1 word): Shehariah, *Šəḥaryāh* (1 Chr 8:26).
   **Apply:** `1Chr.8.26` la: `Saharīās` → `Sahariās`
46. *Samachīās* → *Samachiās* (1 word): Semachiah, *Səmaḵyāhû* (1 Chr 26:7).
   **Apply:** `1Chr.26.7` la: `Samachīās` → `Samachiās`
47. *Jesmachīās* → *Jesmachiās* (1 word): Ismachiah, *Yismaḵyāhû* (2 Chr 31:13).
   **Apply:** `2Chr.31.13` la: `Jesmachīās` → `Jesmachiās`
48. *Azazīās* → *Azaziās* (2 words): Azaziah, *ʿĂzazyāhû* (1 Chr 15:21, 2 Chr 31:13).
   **Apply:** `1Chr.15.21` la: `Azazīās` → `Azaziās`
   **Apply:** `1Chr.27.20` la: `Azazīæ` → `Azaziæ`
49. *Azanīās* → *Azaniās* (1 word): Azaniah, *ʾĂzanyāh* (Neh 10:9).
   **Apply:** `Neh.10.9` la: `Azanīæ` → `Azaniæ`
50. *Jazanīās* → *Jazaniās* (1 word): Jaazaniah, *Yaʾăzanyāhû* (2 Kgs 25:23).
   **Apply:** `2Kgs.25.23` la: `Jazanīās` → `Jazaniās`
51. *Jezonīās* → *Jezoniās* (5 words): Jaazaniah, *Yaʾăzanyāh(û)* (Jer 35:3, Ezek 8:11).
   **Apply:** `Jer.35.3` la: `Jezonīam` → `Jezoniam`
   **Apply:** `Jer.40.8` la: `Jezonīās` → `Jezoniās`
   **Apply:** `Jer.42.1` la: `Jezonīās` → `Jezoniās`
   **Apply:** `Ezek.8.11` la: `Jezonīās` → `Jezoniās`
   **Apply:** `Ezek.11.1` la: `Jezonīam` → `Jezoniam`
52. *Habsanīās* → *Habsaniās* (1 word): Habaziniah, *Ḥăḇaṣṣinyāh* (Jer 35:3).
   **Apply:** `Jer.35.3` la: `Habsanīæ` → `Habsaniæ`
53. *Jegedelīās* → *Jegedeliās* (1 word): Igdaliah, *Yiḡdalyāhû* (Jer 35:4).
   **Apply:** `Jer.35.4` la: `Jegedelīæ` → `Jegedeliæ`
54. *Jezrahīās* → *Jezrahiās* (3 words): Izrahiah, *Yizraḥyāh* (1 Chr 7:3, Neh 12:42).
   **Apply:** `1Chr.7.3` la: `Jezrahīa` → `Jezrahia`
   **Apply:** `1Chr.7.3` la: `Jezrahīæ` → `Jezrahiæ`
   **Apply:** `Neh.12.42` la: `Jezrahīā` → `Jezrahiā`
55. *Jaaresīās* → *Jaaresiās* (1 word): Jaresiah, *Yaʿărešyāh* (1 Chr 8:27).
   **Apply:** `1Chr.8.27` la: `Jaaresīās` → `Jaaresiās`
56. *Jadīās* → *Jadiās* (1 word): Jehdeiah, *Yeḥdəyāhû* (1 Chr 24:20).
   **Apply:** `1Chr.27.30` la: `Jadīās` → `Jadiās`
57. *Jedīdīās* → *Jedīdiās* (1 word): Jedidiah, *Yəḏîḏyāh* (2 Sam 12:25).
   **Apply:** `2Sam.12.25` la: `Jedīdīam` → `Jedīdiam`
58. *Jecholīās* → *Jecholiās* (2 words): Jecoliah, *Yəḵolyāhû* (2 Kgs 15:2; 2 Chr 26:3 the same name).
   **Apply:** `2Kgs.15.2` la: `Jecholīā` → `Jecholiā`
   **Apply:** `2Chr.26.3` la: `Jecholīā` → `Jecholiā`
59. *Jōsavīās* → *Jōsaviās* (1 word): Joshaviah, *Yôšawyāh* (1 Chr 11:46).
   **Apply:** `1Chr.11.46` la: `Jōsavīās` → `Jōsaviās`
60. *Hōdavīās* → *Hōdaviās* (2 words): Hodaviah, *Hôḏawyāh* (1 Chr 5:24, 9:7).
   **Apply:** `1Chr.5.24` la: `Hōdavīās` → `Hōdaviās`
   **Apply:** `1Chr.9.7` la: `Hōdavīæ` → `Hōdaviæ`
61. *Ōdavīās* → *Ōdaviās* (2 words): Hodaviah, *Hôḏawyāh* (Ezra 2:40; Neh 7:43 *Hôḏəwāh*).
   **Apply:** `Ezra.2.40` la: `Ōdavīæ` → `Ōdaviæ`
   **Apply:** `Neh.7.43` la: `Ōdavīæ` → `Ōdaviæ`
62. *Hachalīās* → *Hachaliās* (2 words): Hachaliah, *Ḥăḵalyāh* (Neh 1:1, 10:1).
   **Apply:** `Neh.1.1` la: `Hachalīæ` → `Hachaliæ`
   **Apply:** `Neh.10.1` la: `Hachalīæ` → `Hachaliæ`
63. *Maadīās* → *Maadiās* (1 word): Maadiah, *Maʿaḏyāh* (Neh 12:5).
   **Apply:** `Neh.12.5` la: `Maadīās` → `Maadiās`
64. *Mōadīās* → *Mōadiās* (1 word): Moadiah, *Môʿaḏyāh* (Neh 12:17).
   **Apply:** `Neh.12.17` la: `Mōadīæ` → `Mōadiæ`
65. *Nōadīās* → *Nōadiās* (2 words): Noadiah, *Nôʿaḏyāh* (Ezra 8:33, Neh 6:14).
   **Apply:** `Ezra.8.33` la: `Nōadīās` → `Nōadiās`
   **Apply:** `Neh.6.14` la: `Nōadīæ` → `Nōadiæ`
66. *Maazīās* → *Maaziās* (2 words): Maaziah, *Maʿazyāh(û)* (1 Chr 24:18, Neh 10:8).
   **Apply:** `1Chr.24.18` la: `Maazīæ` → `Maaziæ`
   **Apply:** `Neh.10.8` la: `Maazīās` → `Maaziās`
67. *Malatīās* → *Malatiās* (1 word): Melatiah, *Məlaṭyāh* (Neh 3:7).
   **Apply:** `Neh.3.7` la: `Malatīās` → `Malatiās`
68. *Phalalīās* → *Phalaliās* (1 word): Pelaliah, *Pəlalyāh* (Neh 11:12).
   **Apply:** `Neh.11.12` la: `Phalalīæ` → `Phalaliæ`
69. *Phalatīās* → *Phalatiās* (1 word): Pelatiah, *Pəlaṭyāh* (Neh 10:22).
   **Apply:** `Neh.10.22` la: `Phalatīās` → `Phalatiās`
70. *Phaltīās* → *Phaltiās* (2 words): Pelatiah, *Pəlaṭyāh* (1 Chr 3:21, 4:42).
   **Apply:** `1Chr.3.21` la: `Phaltīās` → `Phaltiās`
   **Apply:** `1Chr.4.42` la: `Phaltīā` → `Phaltiā`
71. *Pheltīās* → *Pheltiās* (2 words): Pelatiah, *Pəlaṭyāhû* (Ezek 11:1, 13).
   **Apply:** `Ezek.11.1` la: `Pheltīam` → `Pheltiam`
   **Apply:** `Ezek.11.13` la: `Pheltīās` → `Pheltiās`
72. *Phathahīās* → *Phathahiās* (3 words): Pethahiah, *Pəṯaḥyāh* (Ezra 10:23, Neh 9:5).
   **Apply:** `Ezra.10.23` la: `Phathahīās` → `Phathahiās`
   **Apply:** `Neh.9.5` la: `Phathahīās` → `Phathahiās`
   **Apply:** `Neh.11.24` la: `Phathahīās` → `Phathahiās`
73. *Phacehīās* → *Phacehiās* (2 words): Pekahiah, *Pəqaḥyāh* (2 Kgs 15:22).
   **Apply:** `2Kgs.15.22` la: `Phacehīa` → `Phacehia`
   **Apply:** `2Kgs.15.26` la: `Phacehīæ` → `Phacehiæ`
74. *Raamīās* → *Raamiās* (1 word): Raamiah, *Raʿamyāh* (Neh 7:7).
   **Apply:** `Neh.7.7` la: `Raamīā` → `Raamiā`
75. *Ramīās* → *Ramiās* (1 word): Ramiah, *Ramyāh* (Ezra 10:25).
   **Apply:** `Ezra.10.25` la: `Ramīās` → `Ramiās`
76. *Vanīās* → *Vaniās* (1 word): Vaniah, *Wanyāh* (Ezra 10:36).
   **Apply:** `Ezra.10.36` la: `Vanīās` → `Vaniās`
77. *Bēdīās* → *Bēdiās* (1 word): Bedeiah, *Ḇēḏəyāh* (Ezra 10:35).
   **Apply:** `Ezra.10.35` la: `Bēdīās` → `Bēdiās`
78. *Bacbucīās* → *Bacbuciās* (3 words): Bakbukiah, *Baqbuqyāh* (Neh 11:17, 12:9, 25).
   **Apply:** `Neh.11.17` la: `Bacbucīās` → `Bacbuciās`
   **Apply:** `Neh.12.9` la: `Bacbucīās` → `Bacbuciās`
   **Apply:** `Neh.12.25` la: `Bacbucīās` → `Bacbuciās`
79. *Tebalīās* → *Tebaliās* (1 word): Tebaliah, *Ṭəḇalyāhû* (1 Chr 26:11).
   **Apply:** `1Chr.26.11` la: `Tebalīam` → `Tebaliam`
80. *Sāchīās* → *Sāchiās* (1 word): Sachia, *Śāḵəyāh* (1 Chr 8:10).
   **Apply:** `1Chr.8.10` la: `Sāchīam` → `Sāchiam`
81. *Sebīā* → *Sebiā* (2 words): Zibiah, *Ṣiḇyāh* (2 Kgs 12:1, 2 Chr 24:1).
   **Apply:** `2Kgs.12.1` la: `Sebīa` → `Sebia`
   **Apply:** `2Chr.24.1` la: `Sebīā` → `Sebiā`
82. *Bithīā* → *Bithiā* (1 word): Bithiah, *Biṯyāh* (1 Chr 4:18).
   **Apply:** `1Chr.4.18` la: `Bithīā` → `Bithiā`

## 2. A full vowel before *-yāh*

The same as *Ēsāiās*, *Banaiās* and *Semeiās*, which already have a short *i*: these few were made long by mistake or under the old rule.

**Decision:** accept all (Nathan, 2026-12-19: "Apply 1–5, keep 6 long")

83. *Anīā* → *Aniā* (1 word): Anaiah, *ʿĂnāyāh* (Neh 8:4), a full vowel before *-yāh*, as in *Ēsāiās*.
   **Apply:** `Neh.8.4` la: `Anīā` → `Aniā`
84. *Phaadīās* → *Phaadiās* (1 word): Pedaiah, *Pəḏāyāh* (Neh 3:25), a full vowel before *-yāh*.
   **Apply:** `Neh.3.25` la: `Phaadīās` → `Phaadiās`
85. *Maasīæ* → *Maasiæ* (1 word): Bar 1:1, Maaseiah, Greek Μαασαιου; the name is *Maaseiās* (*Maʿăśēyāh*, a full vowel) in Jeremiah.
   **Apply:** `Bar.1.1` la: `Maasīæ` → `Maasiæ`
86. *Massīās* → *Massiās* (1 word): 1 Esd 9:22, Maaseiah of Ezra 10:22 (*Maʿăśēyāh*).
   **Apply:** `1Esd.9.22` la: `Massīās` → `Massiās`
87. *Moossīās* → *Moossiās* (1 word): 1 Esd 9:31, probably Maaseiah of Ezra 10:30 (*Maʿăśēyāh*): the lists' order differs here, but the Greek *Μοοσίας* fits no other name in the verse.
   **Apply:** `1Esd.9.31` la: `Moossīās` → `Moossiās`
88. *Reēlīā* → *Reēliā* (1 word): 1 Esd 5:8, Reelaiah of Ezra 2:2 (*Rəʿēlāyāh*).
   **Apply:** `1Esd.5.8` la: `Reēlīā` → `Reēliā`
89. *Obdīā* → *Obdiā* (1 word): 1 Esd 5:38, Habaiah of Ezra 2:61 (*Ḥŏḇayyāh*, a full vowel before the *yāh*).
   **Apply:** `1Esd.5.38` la: `Obdīā` → `Obdiā`

## 3. *Ezechiās*

*-iyyāh* in the Hebrew, but short in the poets; this restores your call of 2026-11-23.

**Decision:** accept all (Nathan, 2026-12-19: "Apply 1–5, keep 6 long")

90. *Ezechīās* → *Ezechiās* (125 words): Hezekiah, *Ḥizqiyyāh(û)* (2 Kgs 18:1): the *-iyyāh* that would make it long, but short in every early line (Paulinus five times, Prudentius, Dracontius) and 13 of 15 medieval ones; Greek Ἑζεκίας with plain ι. Your call of 2026-11-23 (`spelling-2026-11-23.md`).
   **Apply:** `2Kgs.16.20` la: `Ezechīās` → `Ezechiās`
   **Apply:** `2Kgs.18.1` la: `Ezechīās` → `Ezechiās`
   **Apply:** `2Kgs.18.9` la: `Ezechīæ` → `Ezechiæ`
   **Apply:** `2Kgs.18.10` la: `Ezechīæ` → `Ezechiæ`
   **Apply:** `2Kgs.18.13` la: `Ezechīæ` → `Ezechiæ`
   **Apply:** `2Kgs.18.14` la: `Ezechīās` → `Ezechiās`
   **Apply:** `2Kgs.18.15` la: `Ezechīās` → `Ezechiās`
   **Apply:** `2Kgs.18.17` la: `Ezechīam` → `Ezechiam`
   **Apply:** `2Kgs.18.19` la: `Ezechīæ` → `Ezechiæ`
   **Apply:** `2Kgs.18.22` la: `Ezechīās` → `Ezechiās`
   **Apply:** `2Kgs.18.29` la: `Ezechīās` → `Ezechiās`
   **Apply:** `2Kgs.18.31` la: `Ezechīæ` → `Ezechiæ`
   **Apply:** `2Kgs.18.32` la: `Ezechīam` → `Ezechiam`
   **Apply:** `2Kgs.18.37` la: `Ezechīam` → `Ezechiam`
   **Apply:** `2Kgs.19.1` la: `Ezechīās` → `Ezechiās`
   **Apply:** `2Kgs.19.2` la: `Ezechīās` → `Ezechiās`
   **Apply:** `2Kgs.19.9` la: `Ezechīam` → `Ezechiam`
   **Apply:** `2Kgs.19.9` la: `Ezechīæ` → `Ezechiæ`
   **Apply:** `2Kgs.19.14` la: `Ezechīās` → `Ezechiās`
   **Apply:** `2Kgs.19.20` la: `Ezechīæ` → `Ezechiæ`
   **Apply:** `2Kgs.19.29` la: `Ezechīā` → `Ezechiā`
   **Apply:** `2Kgs.20.1` la: `Ezechīās` → `Ezechiās`
   **Apply:** `2Kgs.20.5` la: `Ezechīæ` → `Ezechiæ`
   **Apply:** `2Kgs.20.8` la: `Ezechīæ` → `Ezechiæ`
   **Apply:** `2Kgs.20.10` la: `Ezechīās` → `Ezechiās`
   **Apply:** `2Kgs.20.12` la: `Ezechīæ` → `Ezechiæ`
   **Apply:** `2Kgs.20.13` la: `Ezechīās ostendit` → `Ezechiās ostendit`
   **Apply:** `2Kgs.20.13` la: `Ezechīās` → `Ezechiās`
   **Apply:** `2Kgs.20.14` la: `Ezechīam` → `Ezechiam`
   **Apply:** `2Kgs.20.14` la: `Ezechīās` → `Ezechiās`
   **Apply:** `2Kgs.20.16` la: `Ezechīam` → `Ezechiam`
   **Apply:** `2Kgs.20.19` la: `Ezechīās` → `Ezechiās`
   **Apply:** `2Kgs.20.20` la: `Ezechīæ` → `Ezechiæ`
   **Apply:** `2Kgs.20.21` la: `Ezechīās` → `Ezechiās`
   **Apply:** `2Kgs.21.3` la: `Ezechīās` → `Ezechiās`
   **Apply:** `1Chr.3.13` la: `Ezechīam` → `Ezechiam`
   **Apply:** `1Chr.3.13` la: `Ezechīās` → `Ezechiās`
   **Apply:** `1Chr.3.23` la: `Ezechīās` → `Ezechiās`
   **Apply:** `1Chr.4.41` la: `Ezechīæ` → `Ezechiæ`
   **Apply:** `2Chr.28.12` la: `Ezechīās` → `Ezechiās`
   **Apply:** `2Chr.28.27` la: `Ezechīās` → `Ezechiās`
   **Apply:** `2Chr.29.18` la: `Ezechīam` → `Ezechiam`
   **Apply:** `2Chr.29.20` la: `Ezechīās` → `Ezechiās`
   **Apply:** `2Chr.29.27` la: `Ezechīās` → `Ezechiās`
   **Apply:** `2Chr.29.30` la: `Ezechīās` → `Ezechiās`
   **Apply:** `2Chr.29.31` la: `Ezechīās` → `Ezechiās`
   **Apply:** `2Chr.29.36` la: `Ezechīās` → `Ezechiās`
   **Apply:** `2Chr.30.1` la: `Ezechīās` → `Ezechiās`
   **Apply:** `2Chr.30.18` la: `Ezechīā` → `Ezechiā`
   **Apply:** `2Chr.30.20` la: `Ezechīæ` → `Ezechiæ`
   **Apply:** `2Chr.30.22` la: `Ezechīās` → `Ezechiās`
   **Apply:** `2Chr.30.24` la: `Ezechīās` → `Ezechiās`
   **Apply:** `2Chr.31.2` la: `Ezechīās` → `Ezechiās`
   **Apply:** `2Chr.31.8` la: `Ezechīās` → `Ezechiās`
   **Apply:** `2Chr.31.9` la: `Ezechīæ` → `Ezechiæ`
   **Apply:** `2Chr.31.11` la: `Ezechīās` → `Ezechiās`
   **Apply:** `2Chr.31.13` la: `Ezechīā` → `Ezechiā`
   **Apply:** `2Chr.31.20` la: `Ezechīās` → `Ezechiās`
   **Apply:** `2Chr.32.2` la: `Ezechīās` → `Ezechiās`
   **Apply:** `2Chr.32.8` la: `Ezechīæ` → `Ezechiæ`
   **Apply:** `2Chr.32.9` la: `Ezechīam` → `Ezechiam`
   **Apply:** `2Chr.32.11` la: `Ezechīās` → `Ezechiās`
   **Apply:** `2Chr.32.12` la: `Ezechīās` → `Ezechiās`
   **Apply:** `2Chr.32.15` la: `Ezechīā` → `Ezechiā`
   **Apply:** `2Chr.32.16` la: `Ezechīam` → `Ezechiam`
   **Apply:** `2Chr.32.17` la: `Ezechīæ` → `Ezechiæ`
   **Apply:** `2Chr.32.20` la: `Ezechīās` → `Ezechiās`
   **Apply:** `2Chr.32.22` la: `Ezechīam` → `Ezechiam`
   **Apply:** `2Chr.32.23` la: `Ezechīæ` → `Ezechiæ`
   **Apply:** `2Chr.32.24` la: `Ezechīās` → `Ezechiās`
   **Apply:** `2Chr.32.26` la: `Ezechīā\f` → `Ezechiā\f`
   **Apply:** `2Chr.32.26` la: `Ezechīās` → `Ezechiās`
   **Apply:** `2Chr.32.27` la: `Ezechīās` → `Ezechiās`
   **Apply:** `2Chr.32.30` la: `Ezechīās` → `Ezechiās`
   **Apply:** `2Chr.32.32` la: `Ezechīæ` → `Ezechiæ`
   **Apply:** `2Chr.32.33` la: `Ezechīā` → `Ezechiā`
   **Apply:** `2Chr.33.3` la: `Ezechīā` → `Ezechiā`
   **Apply:** `Ezra.2.16` la: `Ezechīā` → `Ezechiā`
   **Apply:** `Neh.7.21` la: `Ezechīā` → `Ezechiā`
   **Apply:** `Neh.10.17` la: `Ezechīās` → `Ezechiās`
   **Apply:** `Prov.25.1` la: `Ezechīæ` → `Ezechiæ`
   **Apply:** `Isa.1.1` la: `Ezechīæ` → `Ezechiæ`
   **Apply:** `Isa.36.1` la: `Ezechīæ` → `Ezechiæ`
   **Apply:** `Isa.36.2` la: `Ezechīam` → `Ezechiam`
   **Apply:** `Isa.36.4` la: `Ezechīæ` → `Ezechiæ`
   **Apply:** `Isa.36.7` la: `Ezechīās` → `Ezechiās`
   **Apply:** `Isa.36.14` la: `Ezechīās` → `Ezechiās`
   **Apply:** `Isa.36.16` la: `Ezechīæ` → `Ezechiæ`
   **Apply:** `Isa.36.18` la: `Ezechīās` → `Ezechiās`
   **Apply:** `Isa.36.22` la: `Ezechīam` → `Ezechiam`
   **Apply:** `Isa.37.1` la: `Ezechīās` → `Ezechiās`
   **Apply:** `Isa.37.3` la: `Ezechīās` → `Ezechiās`
   **Apply:** `Isa.37.9` la: `Ezechīam` → `Ezechiam`
   **Apply:** `Isa.37.10` la: `Ezechīæ` → `Ezechiæ`
   **Apply:** `Isa.37.14` la: `Ezechīās` → `Ezechiās`
   **Apply:** `Isa.37.21` la: `Ezechīæ` → `Ezechiæ`
   **Apply:** `Isa.37.30` la: `Ezechīā` → `Ezechiā`
   **Apply:** `Isa.38.1` la: `Ezechīās` → `Ezechiās`
   **Apply:** `Isa.38.2` la: `Ezechīās` → `Ezechiās`
   **Apply:** `Isa.38.3` la: `Ezechīās` → `Ezechiās`
   **Apply:** `Isa.38.5` la: `Ezechīæ` → `Ezechiæ`
   **Apply:** `Isa.38.9` la: `Ezechīæ` → `Ezechiæ`
   **Apply:** `Isa.38.22` la: `Ezechīās` → `Ezechiās`
   **Apply:** `Isa.39.1` la: `Ezechīæ` → `Ezechiæ`
   **Apply:** `Isa.39.2` la: `Ezechīās ostendit` → `Ezechiās ostendit`
   **Apply:** `Isa.39.2` la: `Ezechīās` → `Ezechiās`
   **Apply:** `Isa.39.3` la: `Ezechīam` → `Ezechiam`
   **Apply:** `Isa.39.3` la: `Ezechīās` → `Ezechiās`
   **Apply:** `Isa.39.5` la: `Ezechīæ` → `Ezechiæ`
   **Apply:** `Isa.39.8` la: `Ezechīās` → `Ezechiās`
   **Apply:** `Jer.15.4` la: `Ezechīæ` → `Ezechiæ`
   **Apply:** `Jer.26.18` la: `Ezechīæ` → `Ezechiæ`
   **Apply:** `Jer.26.19` la: `Ezechīās` → `Ezechiās`
   **Apply:** `Hos.1.1` la: `Ezechīæ` → `Ezechiæ`
   **Apply:** `Mic.1.1` la: `Ezechīæ` → `Ezechiæ`
   **Apply:** `Zeph.1.1` la: `Ezechīæ` → `Ezechiæ`
   **Apply:** `1Esd.9.14` la: `Ezechīās` → `Ezechiās`
   **Apply:** `1Esd.9.43` la: `Ezechīā` → `Ezechiā`
   **Apply:** `2Esd.7.40` la: `Ezechīās` → `Ezechiās`
   **Apply:** `Sir.48.17` la: `Ezechīās` → `Ezechiās`
   **Apply:** `Sir.48.24` la: `Ezechīās` → `Ezechiās`
   **Apply:** `Sir.49.5` la: `Ezechīam` → `Ezechiam`
   **Apply:** `2Macc.15.22` la: `Ezechīā` → `Ezechiā`
   **Apply:** `Matt.1.9` la: `Ezechīam` → `Ezechiam`
   **Apply:** `Matt.1.10` la: `Ezechīās` → `Ezechiās`
91. *Atērezecīā* → *Atērezeciā* (1 word): 1 Esd 5:15, "Ater of Hezekiah" (Ezra 2:16), with *Ezechiās*.
   **Apply:** `1Esd.5.15` la: `Atērezecīā` → `Atērezeciā`

## 4. One Latin spelling, two Hebrew names

Only the verses named change.

**Decision:** accept all (Nathan, 2026-12-19: "Apply 1–5, keep 6 long")

92. *Jaazīā* → *Jaaziā* (1 word): Ezra 10:15 is Jahzeiah, *Yaḥzəyāh*, shewa. 1 Chr 24:26–27 is Jaaziah, *Yaʿăzîyyāhû*, and stays long.
   **Apply:** `Ezra.10.15` la: `Jaazīā` → `Jaaziā`
93. *Jabnīa* → *Jabnia* (1 word, the first in 1 Chr 9:8): Ibneiah, *Yiḇnəyāh*, shewa. The verse's *Jabnīæ* is Ibnijah, *Yiḇnîyyāh*, and stays long.
   **Apply:** `1Chr.9.8` la: `Jabnīa` → `Jabnia`
94. *Samarīās* (the man) → *Samariās* (4 words): Shemariah, *Šəmaryāh(û)* (1 Chr 12:5, 2 Chr 11:19, Ezra 10:32, 41). *Samarīa* the city (Σαμάρεια, ει) stays long.
   **Apply:** `1Chr.12.5` la: `Samarīās` → `Samariās`
   **Apply:** `2Chr.11.19` la: `Samarīam` → `Samariam`
   **Apply:** `Ezra.10.32` la: `Samarīās` → `Samariās`
   **Apply:** `Ezra.10.41` la: `Samarīās` → `Samariās`
95. *Jesīās* → *Jesiās* (1 word): 1 Esd 8:31, Jeshaiah son of Athaliah (Ezra 8:7, *Yəšaʿyāh*). The five in 1 Chronicles are Isshiah, *Yiššîyyāh*, and stay long.
   **Apply:** `1Esd.8.31` la: `Jesīās` → `Jesiās`
96. *Baalīās* → *Baaliās* (1 word): Bealiah, *Bəʿalyāh* (1 Chr 12:5). Judges 6:25's adjective is already short.
   **Apply:** `1Chr.12.5` la: `Baalīās` → `Baaliās`

## 5. 1 Esdras and Baruch

No Hebrew; each follows the name it renders in Ezra, Nehemiah or Chronicles (each found by its place in the parallel list there, read in the KJV beside the WEB's 1 Esdras), or decision 52 where it renders no *-yāh* name.

**Decision:** accept all (Nathan, 2026-12-19: "Apply 1–5, keep 6 long")

97. *Asadīæ* → *Asadiæ* (1 word): Bar 1:1, Hasadiah, *Ḥăsaḏyāh* (as 1 Chr 3:20).
   **Apply:** `Bar.1.1` la: `Asadīæ` → `Asadiæ`
98. *Sabīās* → *Sabiās* (1 word): 1 Esd 1:10, Hashabiah of 2 Chr 35:9 (*Ḥăšaḇyāhû*).
   **Apply:** `1Esd.1.10` la: `Sabīās` → `Sabiās`
99. *Gotholīæ* → *Gotholiæ* (1 word): 1 Esd 8:31, Athaliah of Ezra 8:7 (*ʿĂṯalyāh*).
   **Apply:** `1Esd.8.31` la: `Gotholīæ` → `Gotholiæ`
100. *Badīās* → *Badiās* (1 word): 1 Esd 8:33, Obadiah of Ezra 8:9 (*ʿŌḇaḏyāh*).
   **Apply:** `1Esd.8.33` la: `Badīās` → `Badiās`
101. *Jōsaphīæ* → *Jōsaphiæ* (1 word): 1 Esd 8:34, Josiphiah of Ezra 8:10 (*Yôsip̄yāh*).
   **Apply:** `1Esd.8.34` la: `Jōsaphīæ` → `Jōsaphiæ`
102. *Isebēbīam* → *Isebēbiam* (1 word): 1 Esd 8:44, Sherebiah of Ezra 8:18 (*Šērēḇyāh*).
   **Apply:** `1Esd.8.44` la: `Isebēbīam` → `Isebēbiam`
103. *Asebīam* → *Asebiam* (1 word): 1 Esd 8:45, Hashabiah of Ezra 8:19 (*Ḥăšaḇyāh*).
   **Apply:** `1Esd.8.45` la: `Asebīam` → `Asebiam`
104. *Asabīam* → *Asabiam* (1 word): 1 Esd 8:53, Hashabiah of Ezra 8:24.
   **Apply:** `1Esd.8.53` la: `Asabīam` → `Asabiam`
105. *Othonīās* → *Othoniās* (1 word): 1 Esd 9:28, Mattaniah of Ezra 10:27 (*Mattanyāh*).
   **Apply:** `1Esd.9.28` la: `Othonīās` → `Othoniās`
106. *Mazitīās* → *Mazitiās* (1 word): 1 Esd 9:35, Mattithiah of Ezra 10:43 (*Mattiṯyāh*).
   **Apply:** `1Esd.9.35` la: `Mazitīās` → `Mazitiās`
107. *Matthathīā* → *Matthathiā* (1 word): 1 Esd 9:43, Mattithiah of Neh 8:4 (*Mattiṯyāh*), already *Mathathiā* there.
   **Apply:** `1Esd.9.43` la: `Matthathīā` → `Matthathiā`
108. *Sarabīā* → *Sarabiā* (1 word): 1 Esd 9:48, Sherebiah of Neh 8:7 (*Šērēḇyāh*).
   **Apply:** `1Esd.9.48` la: `Sarabīā` → `Sarabiā`
109. *Attarīās* → *Attariās* (1 word): 1 Esd 5:39, Greek Ἀτθαρίας for the title *Tiršāṯā* (Ezra 2:63): not a *-yāh* name, so decision 52 decides, and the Greek's plain ι leaves it short.
   **Apply:** `1Esd.5.39` la: `Attarīās` → `Attariās`
110. *Abeliacnīās* → *Abeliacniās* (1 word): 1 Esd 8:28, Greek Ἐλιαωνίας for *Elyəhôʿênay* (Ezra 8:4): not a *-yāh* name; short as *Attariās*.
   **Apply:** `1Esd.8.28` la: `Abeliacnīās` → `Abeliacniās`

## 6. Judgement calls

The rule decides these only by extension; each can be kept long on its own. My recommendation is to accept all five, for one rule without exceptions beyond *Ezechiās*. *Matthias* is the strongest case for keeping long: medieval and Renaissance poets lengthen it, though no early one uses it.

**Decision:** keep (Nathan, 2026-12-19: "Apply 1–5, keep 6 long"): the five stay long

111. *Matthīās* → *Matthiās* (3 words): Matthias (Acts 1:23, 26; 1 Esd 9:33, where it renders Mattattah of Ezra 10:33). Greek Μαθθίας/Ματθίας, from *Mattiṯyāh*, shewa. Verse: no early line; medieval 4 long, 2 not; Renaissance 11 long (Marulus, Pannonius, Verantius, Furstenberg).
   **Apply:** `1Esd.9.33` la: `Matthīās` → `Matthiās`
   **Apply:** `Acts.1.23` la: `Matthīam` → `Matthiam`
   **Apply:** `Acts.1.26` la: `Matthīam` → `Matthiam`
112. *Mattathīās* → *Mattathiās* (13 words): Mattathias (1 Macc 2–16, Luke 3:25–26). Greek Ματταθίας, from *Mattiṯyāhû* (as *Mathathiās* in Chronicles and Nehemiah). No verse found.
   **Apply:** `1Macc.2.1` la: `Mattathīās` → `Mattathiās`
   **Apply:** `1Macc.2.6` la: `Mattathīās` → `Mattathiās`
   **Apply:** `1Macc.2.16` la: `Mattathīam` → `Mattathiam`
   **Apply:** `1Macc.2.19` la: `Mattathīās` → `Mattathiās`
   **Apply:** `1Macc.2.24` la: `Mattathīās` → `Mattathiās`
   **Apply:** `1Macc.2.39` la: `Mattathīās` → `Mattathiās`
   **Apply:** `1Macc.2.45` la: `Mattathīās` → `Mattathiās`
   **Apply:** `1Macc.2.49` la: `Mattathīās` → `Mattathiās`
   **Apply:** `1Macc.11.71` la: `Mattathīā` → `Mattathiā`
   **Apply:** `1Macc.14.29` la: `Mattathīæ` → `Mattathiæ`
   **Apply:** `1Macc.16.14` la: `Mattathīā` → `Mattathiā`
   **Apply:** `Luke.3.25` la: `Mattathīæ` → `Mattathiæ`
   **Apply:** `Luke.3.26` la: `Mattathīæ` → `Mattathiæ`
113. *Matthathīam* → *Matthathiam* (1 word): 2 Macc 14:19, the same name.
   **Apply:** `2Macc.14.19` la: `Matthathīam` → `Matthathiam`
114. *Malāchīās* → *Malāchiās* (3 words): Malachi, Hebrew *Malʾāḵî* (not a *-yāh* name; the Greek and Latin add *-as*). Verse: Theodulf and Paulus Alvarus short, one either; no early line.
   **Apply:** `Mal.1.1` la: `Malāchīam` → `Malāchiam`
   **Apply:** `2Esd.1.1` la: `Malāchīam` → `Malāchiam`
   **Apply:** `2Esd.1.40` la: `Malāchīæ` → `Malāchiæ`
115. *Bethzacharīa* → *Bethzacharia* (2 words): 1 Macc 6:32–33, Beth-zechariah, the place named with *Zachariās*; Greek Βαιθζαχαρια.
   **Apply:** `1Macc.6.32` la: `Bethzacharīam` → `Bethzachariam`
   **Apply:** `1Macc.6.33` la: `Bethzacharīam` → `Bethzachariam`
