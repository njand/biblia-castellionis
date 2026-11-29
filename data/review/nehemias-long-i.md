# Nehemīās: a long *ī*

*2026-11-29, Nathan's "Let's go with Nehemīās, to get the word stress to match".* Replaces the names reader's
*Nehemiās* (`neh1-13-phase2/names.md`; Ezra's *Nehemiā*), which marked only what the Hebrew and Greek show.

**Evidence** (all seen 2026-11-29):
- `python -m pipeline latin macron Nehemias`, `Nehemia`: "no source knows this form".
- The Hebrew נְחֶמְיָה: sheva, segol, then a consonantal yod and the final qamets (-yāh): *Ne-he-* short, *-ās* long;
  no vowel at the *i*.
- The Greek (Brenton, `sources/parallel/lxx/Ezra.tsv`, 2 Esdras 11–23): Νεεμίας 16, Νεεμίου 6, Νεεμίᾳ 2, Νεεμίαν 6,
  Νεεμία 6. A first-declension masculine in -ίας (long α: *-ās*); ε short; the ι's quantity unwritten, and the accent
  cannot show it (every form has a long final, so an acute either way; Brenton's accents are editorial).
- Names built and accented the same way, long *ī* in the lexicon: *Ananīās* (Wiktionary; Ἀνανίας), *Zacharīās*
  (Macronizer; Ζαχαρίας; Wiktionary *Zachariās*), *Iōsīās* (Wiktionary), Gaffiot *Matthīās*; settled *Jēremīās,
  Zacharīās, Sedecīās, Ozīās, Jōsīās, Ananīās*.

**Why**: with the *ī* long, the Latin stress falls on it (*Nehemī́ās*), where the Greek accent stands (Νεεμίας); with it
short the stress moved back to *-he-*. The ablative *Nehemīā* and genitive *Nehemīæ* follow, here and at Ezra 2:2.
`text/orig/` keeps 1738's unmarked *Nehemias*.

The title (`\h`, `\toc1`, `\toc2`, `\mt1` of `text/NEH.usfm`) is set by hand, as `esdras-nehemias-titles.md`'s
(Apply lines reach verses only): *Nehemīās*.

**Decision:** accept all (Nathan, 2026-11-29, "Let's go with Nehemīās, to get the word stress to match")

1. Neh 1:1 (the note)
    **Apply:** `Neh.1.1` la: `‘Verba Nehemiæ Hachaliæ` → `‘Verba Nehemīæ Hachaliæ`
2. Neh 3:16
    **Apply:** `Neh.3.16` la: `refēcit Nehemiās Azbocī` → `refēcit Nehemīās Azbocī`
3. Neh 7:7
    **Apply:** `Neh.7.7` la: `Jēsūā, Nehemiā, Āzariā` → `Jēsūā, Nehemīā, Āzariā`
4. Neh 8:9
    **Apply:** `Neh.8.9` la: `Nehemiās, quī īdem` → `Nehemīās, quī īdem`
5. Neh 10:1
    **Apply:** `Neh.10.1` la: `signātōrēs, Nehemiās Atersātha` → `signātōrēs, Nehemīās Atersātha`
6. Neh 12:26
    **Apply:** `Neh.12.26` la: `et Nehemiæ prætōris` → `et Nehemīæ prætōris`
7. Neh 12:47
    **Apply:** `Neh.12.47` la: `et Nehemiæ tempore` → `et Nehemīæ tempore`
8. Ezra 2:2
    **Apply:** `Ezra.2.2` la: `Jēsūā, Nehemiā, Saraiā` → `Jēsūā, Nehemīā, Saraiā`
