# The *-ias* names the 2026-12-09 rule missed

Proposed 2026-12-19, from Nathan's question about why the *-ias* names are still handled unevenly. `ias-names.md` (applied 2026-12-09)
lengthened 74 names, and `brief.md`'s Macrons now has the rule: **in a Hebrew name ending in *-yāh*/*-yāhû* with a
consonant before the *i*, the *i* is long** (*-īās*, *-īæ*, *-īam*, *-īā*). A scan of every capitalised *-iās* word in
`text/*.usfm` found names the rule covers that are still short. They slipped through because the 12-09 sweep went by spelling,
so variant spellings of names it lengthened were missed (*Sephatiā* beside *Saphatīās*, *Samariās* in Ezra beside
*Samarīās* in 1 Chronicles), along with rare names in the books settled after it (3 Esdras, Baruch).

Each name below was checked against the Hebrew of its verse in the WLC (consonants as the WLC prints them; the KJV's
English name beside them), or against Brenton's Greek for 3 Esdras and Baruch. These are not new judgments: they apply
the approved rule. Section 2 has the five places where the rule's wording leaves a choice.

No settled spelling changes apart from the macron. `text/orig/` is untouched.

## 1. Hebrew *-yāh* names with a consonant before the *i* (30 names, 68 words)

**Decision:** accept all (Nathan, 2026-12-19: "Apply both sections")

1. *Romeliās* → *Romelīās* (13 words): Remaliah, WLC רמליהו (2 Kgs 15:25 and the rest); LXX Ρομελιου.
   **Apply:** `2Kgs.15.25` la: `Romeliæ` → `Romelīæ`
   **Apply:** `2Kgs.15.27` la: `Romeliæ` → `Romelīæ`
   **Apply:** `2Kgs.15.30` la: `Romeliæ` → `Romelīæ`
   **Apply:** `2Kgs.15.32` la: `Romeliæ` → `Romelīæ`
   **Apply:** `2Kgs.15.37` la: `Romeliæ` → `Romelīæ`
   **Apply:** `2Kgs.16.1` la: `Romeliæ` → `Romelīæ`
   **Apply:** `2Kgs.16.5` la: `Romeliæ` → `Romelīæ`
   **Apply:** `2Chr.28.6` la: `Romeliæ` → `Romelīæ`
   **Apply:** `Isa.7.1` la: `Romeliæ` → `Romelīæ`
   **Apply:** `Isa.7.4` la: `Romeliæ` → `Romelīæ`
   **Apply:** `Isa.7.5` la: `Romeliæ` → `Romelīæ`
   **Apply:** `Isa.7.9` la: `Romeliæ` → `Romelīæ`
   **Apply:** `Isa.8.6` la: `Romeliæ` → `Romelīæ`
2. *Neriās* → *Nerīās* (11 words): Neriah, Baruch's father, WLC נריה / נריהו (Jer 32:12, 36:14); Bar 1:1 LXX Νηριου.
   **Apply:** `Jer.32.12` la: `Neriæ` → `Nerīæ`
   **Apply:** `Jer.32.16` la: `Neriæ` → `Nerīæ`
   **Apply:** `Jer.36.4` la: `Neriæ` → `Nerīæ`
   **Apply:** `Jer.36.8` la: `Neriæ` → `Nerīæ`
   **Apply:** `Jer.36.14` la: `Neriæ` → `Nerīæ`
   **Apply:** `Jer.36.32` la: `Neriæ` → `Nerīæ`
   **Apply:** `Jer.43.3` la: `Neriæ` → `Nerīæ`
   **Apply:** `Jer.43.6` la: `Neriæ` → `Nerīæ`
   **Apply:** `Jer.45.1` la: `Neriæ` → `Nerīæ`
   **Apply:** `Jer.51.59` la: `Neriæ` → `Nerīæ`
   **Apply:** `Bar.1.1` la: `Neriæ` → `Nerīæ`
3. *Gamariās* → *Gamarīās* (5 words): Gemariah, WLC גמריה / גמריהו (Jer 29:3, 36:10).
   **Apply:** `Jer.29.3` la: `Gamariam` → `Gamarīam`
   **Apply:** `Jer.36.10` la: `Gamariæ` → `Gamarīæ`
   **Apply:** `Jer.36.11` la: `Gamariæ` → `Gamarīæ`
   **Apply:** `Jer.36.12` la: `Gamariam` → `Gamarīam`
   **Apply:** `Jer.36.25` la: `Gamariæ` → `Gamarīæ`
4. *Sephatiās* → *Sephatīās* (3 words): Shephatiah, WLC שפטיה (Ezra 2:4, 8:8; Neh 7:9). The same Hebrew name is already *Saphatīās* (1 Chr, 2 Sam, Jer, Neh 11:4).
   **Apply:** `Ezra.2.4` la: `Sephatiā` → `Sephatīā`
   **Apply:** `Ezra.8.8` la: `Sephatiā` → `Sephatīā`
   **Apply:** `Neh.7.9` la: `Sephatiā` → `Sephatīā`
5. *Jaaziās* → *Jaazīās* (3 words): Jaaziah, WLC יעזיהו (1 Chr 24:26–27), and Jahzeiah, WLC יחזיה (Ezra 10:15), which Castellio spells the same.
   **Apply:** `1Chr.24.26` la: `Jaaziæ` → `Jaazīæ`
   **Apply:** `1Chr.24.27` la: `Jaaziā` → `Jaazīā`
   **Apply:** `Ezra.10.15` la: `Jaaziā` → `Jaazīā`
6. *Jezrahiās* → *Jezrahīās* (3 words): Izrahiah, WLC יזרחיה (1 Chr 7:3), and Jezrahiah (Neh 12:42).
   **Apply:** `1Chr.7.3` la: `Jezrahia` → `Jezrahīa`
   **Apply:** `1Chr.7.3` la: `Jezrahiæ` → `Jezrahīæ`
   **Apply:** `Neh.12.42` la: `Jezrahiā` → `Jezrahīā`
7. *Jecholia* → *Jecholīa* (2 words): Jecoliah, the queen mother, WLC יכליהו (2 Kgs 15:2), יכיליה (2 Chr 26:3).
   **Apply:** `2Kgs.15.2` la: `Jecholiā` → `Jecholīā`
   **Apply:** `2Chr.26.3` la: `Jecholiā` → `Jecholīā`
8. *Phacehiās* → *Phacehīās* (2 words): Pekahiah, WLC פקחיה (2 Kgs 15:22, 26); LXX Φακεσιας.
   **Apply:** `2Kgs.15.22` la: `Phacehia` → `Phacehīa`
   **Apply:** `2Kgs.15.26` la: `Phacehiæ` → `Phacehīæ`
9. *Hachaliās* → *Hachalīās* (2 words): Hachaliah, Nehemiah's father, WLC חכליה (Neh 1:1, 10:2 = KJV 10:1).
   **Apply:** `Neh.1.1` la: `Hachaliæ` → `Hachalīæ`
   **Apply:** `Neh.10.1` la: `Hachaliæ` → `Hachalīæ`
10. *Sebia* → *Sebīa* (2 words): Zibiah, Joash's mother, WLC צביה (2 Kgs 12:2 = KJV 12:1, 2 Chr 24:1).
   **Apply:** `2Kgs.12.1` la: `Sebia` → `Sebīa`
   **Apply:** `2Chr.24.1` la: `Sebiā` → `Sebīā`
11. *Jabniās* → *Jabnīās* (2 words): Ibneiah and Ibnijah, WLC יבניה (1 Chr 9:8).
   **Apply:** `1Chr.9.8` la: `Jabnia` → `Jabnīa`
   **Apply:** `1Chr.9.8` la: `Jabniæ` → `Jabnīæ`
12. *Samariās* → *Samarīās* (2 words): Shemariah, WLC שמריה (Ezra 10:32, 41). Item 47 of `ias-names.md` lengthened the same Latin name in 1 Chr 12:5 and 2 Chr 11:19 but missed these two.
   **Apply:** `Ezra.10.32` la: `Samariās` → `Samarīās`
   **Apply:** `Ezra.10.41` la: `Samariās` → `Samarīās`
13. *Jedīdiās* → *Jedīdīās* (1 word): Jedidiah, Solomon's other name, WLC ידידיה (2 Sam 12:25).
   **Apply:** `2Sam.12.25` la: `Jedīdiam` → `Jedīdīam`
14. *Tebaliās* → *Tebalīās* (1 word): Tebaliah, WLC טבליהו (1 Chr 26:11).
   **Apply:** `1Chr.26.11` la: `Tebaliam` → `Tebalīam`
15. *Anthōthiās* → *Anthōthīās* (1 word): Antothijah, WLC ענתתיה (1 Chr 8:24).
   **Apply:** `1Chr.8.24` la: `Anthōthiās` → `Anthōthīās`
16. *Malchiās* → *Malchīās* (1 word): Malchiah, WLC מלכיה (1 Chr 6:25 in the Hebrew = KJV 6:40). Castellio spells the same Hebrew name *Melchīās* elsewhere (already long) and *Melciās* at 1 Chr 24:9 (item 17).
   **Apply:** `1Chr.6.40` la: `Malchiæ` → `Malchīæ`
17. *Melciās* → *Melcīās* (1 word): Malchijah, WLC מלכיה (1 Chr 24:9); LXX Μελχια.
   **Apply:** `1Chr.24.9` la: `Melciæ` → `Melcīæ`
18. *Phalaliās* → *Phalalīās* (1 word): Pelaliah, WLC פלליה (Neh 11:12).
   **Apply:** `Neh.11.12` la: `Phalaliæ` → `Phalalīæ`
19. *Raamiās* → *Raamīās* (1 word): Raamiah, WLC רעמיה (Neh 7:7).
   **Apply:** `Neh.7.7` la: `Raamiā` → `Raamīā`
20. *Habsaniās* → *Habsanīās* (1 word): Habaziniah, WLC חבצניה (Jer 35:3).
   **Apply:** `Jer.35.3` la: `Habsaniæ` → `Habsanīæ`
21. *Jegedeliās* → *Jegedelīās* (1 word): Igdaliah, WLC יגדליהו (Jer 35:4).
   **Apply:** `Jer.35.4` la: `Jegedeliæ` → `Jegedelīæ`
22. *Hasabaniās* → *Hasabanīās* (1 word): Hashabniah, WLC חשבניה (Neh 3:10). Castellio's *Hasabniās* (Neh 9:5) is already *Hasabnīās*.
   **Apply:** `Neh.3.10` la: `Hasabaniæ` → `Hasabanīæ`
23. *Azaniās* → *Azanīās* (1 word): Azaniah, WLC אזניה (Neh 10:10 = KJV 10:9).
   **Apply:** `Neh.10.9` la: `Azaniæ` → `Azanīæ`
24. *Uziās* → *Uzīās* (1 word): Uzziah, WLC עזיה (Neh 11:4). Castellio's usual Latin for Uzziah is *Ozīās*, already long.
   **Apply:** `Neh.11.4` la: `Uziam` → `Uzīam`
25. *Mōadiās* → *Mōadīās* (1 word): Moadiah, WLC מועדיה (Neh 12:17). The same priestly house is *Maadīās* at Neh 12:5, already long.
   **Apply:** `Neh.12.17` la: `Mōadiæ` → `Mōadīæ`
26. *Bithia* → *Bithīa* (1 word): Bithiah, Pharaoh's daughter, WLC בתיה (1 Chr 4:18).
   **Apply:** `1Chr.4.18` la: `Bithiā` → `Bithīā`
27. *Sāchiās* → *Sāchīās* (1 word): Shachia, WLC שכיה (1 Chr 8:10).
   **Apply:** `1Chr.8.10` la: `Sāchiam` → `Sāchīam`
28. *Gotholiās* → *Gotholīās* (1 word): 3 Esdras 8:31, Ezra 8:7's Athaliah (WLC עתליה), which Castellio's Ezra spells *Athalīās*, already long.
   **Apply:** `1Esd.8.31` la: `Gotholiæ` → `Gotholīæ`
29. *Jōsaphiās* → *Jōsaphīās* (1 word): 3 Esdras 8:34, Ezra 8:10's Josiphiah (WLC יוספיה).
   **Apply:** `1Esd.8.34` la: `Jōsaphiæ` → `Jōsaphīæ`
30. *Asadiās* → *Asadīās* (1 word): Baruch 1:1, LXX Ασαδιου, the Hasadiah of 1 Chr 3:20 (WLC חסדיה), already *Hasadīās* there.
   **Apply:** `Bar.1.1` la: `Asadiæ` → `Asadīæ`

## 2. Names where the rule's wording decides (5 names, 8 words)

The rule in `brief.md` goes by the Latin spelling: a consonant before *-iās*. These five meet that, but in each the
Hebrew is not a plain *-yāh* after a consonant, or the same name is spelled otherwise elsewhere. Each is its own item.

**Decision:** accept all (Nathan, 2026-12-19: "Apply both sections")

31. *Ōdaviās* → *Ōdavīās* (2 words): Ezra 2:40 is Hodaviah, WLC הודויה, under the rule. Neh 7:43, the same list, is Hodevah in the Hebrew (WLC להודוה, KJV *Hodevah*), with no *-yāh*. Castellio gives both the one Latin name, so one quantity is proposed for both. The 1 Chr *Hōdavīās* is already long.
   **Apply:** `Ezra.2.40` la: `Ōdaviæ` → `Ōdavīæ`
   **Apply:** `Neh.7.43` la: `Ōdaviæ` → `Ōdavīæ`
32. *Aniās* → *Anīās* (1 word): Anaiah, WLC עניה (Neh 8:4). In the Hebrew a vowel comes before the yod (as in *Banaiās*), but Castellio's Latin has a consonant before the *i*, so the rule as written in `brief.md` takes it. The same man at Neh 10:22 is *Anaiās*, which the rule leaves short.
   **Apply:** `Neh.8.4` la: `Aniā` → `Anīā`
33. *Maasiās* → *Maasīās* (1 word): Baruch 1:1, LXX Μαασαιου, Maaseiah. As item 32: Castellio's Latin has a consonant before the *i*, but elsewhere he spells the name *Maaseiās*, which stays short.
   **Apply:** `Bar.1.1` la: `Maasiæ` → `Maasīæ`
34. *Reēliās* → *Reēlīās* (1 word): 3 Esdras 5:8, LXX Ρεελιου, Ezra 2:2's Reelaiah (רְעֵלָיָה). As item 32: a consonant before the *i* in the Latin, but a vowel in the Hebrew.
   **Apply:** `1Esd.5.8` la: `Reēliā` → `Reēlīā`
35. *Matthiās* → *Matthīās* (3 words): Acts 1:23, 26, the apostle, Greek Ματθίας. Its Hebrew is not in the Bible, though *Mattithyāh* is the usual etymology. Wiktionary has *Matthiās* with a bare *i*; Spanish *Matías*, Italian *Mattìa* put the stress on the *i*. 3 Esdras 9:33's *Matthiās* is Ezra 10:33's Mattattah (מתתה, no *-yāh*), LXX Ματταθιας, but it is the same Latin name. Castellio's *Mattathīās* and *Mathathīās* are already long.
   **Apply:** `1Esd.9.33` la: `Matthiās` → `Matthīās`
   **Apply:** `Acts.1.23` la: `Matthiam` → `Matthīam`
   **Apply:** `Acts.1.26` la: `Matthiam` → `Matthīam`

## 3. The decision rows to change with them

These `data/decisions/*.forms.tsv` rows hold the short forms. On acceptance, each row's `form` changes to the long
form, with a note citing this file, so a later `propose` does not bring back the short *i*. The first two belong to
`ias-names.md` item 47: the text was lengthened then, but these rows were not.

- `1Chr.forms.tsv` 1Chr.12.5 *Samariās* → *Samarīās*; `2Chr.forms.tsv` 2Chr.11.19 *Samariam* → *Samarīam* (already applied in the text)
- `1Chr.forms.tsv` 1Chr.8.10 *Sāchiam*, 1Chr.8.24 *Anthōthiās*, 1Chr.24.27 *Jaaziā* (items 27, 15, 5)
- `2Chr.forms.tsv` 2Chr.24.1 *Sebiā*, 2Chr.26.3 *Jecholiā* (items 10, 7)
- `2Kgs.forms.tsv` 2Kgs.15.2 *Jecholiā* (item 7)
- `2Sam.forms.tsv` 2Sam.12.25 *Jedīdiam* (item 13)
- `Ezra.forms.tsv` Ezra.2.4 *Sephatiā*, Ezra.10.15 *Jaaziā*, Ezra.10.32 and 10.41 *Samariās* (items 4, 5, 12)
- `Neh.forms.tsv` Neh.7.7 *Raamiā*, Neh.7.9 *Sephatiā*, Neh.12.42 *Jezrahiā* (items 19, 4, 6), Neh.8.4 *Aniā* (item 32, only if accepted)

## Not proposed

- **Not *-yāh* names:** *Thīriam* (1 Chr 4:16, Tiria, תירא), *Resiam* (1 Chr 7:39, Rizia, רציא), *Zibiam* (1 Chr 8:9,
  Zibia, צביא), all *-yāʾ*; *Judia* (1 Chr 4:18), Hebrew היהדיה, "the Jewess", a gentilic, not a theophoric name.
- **3 Esdras names with no known *-yāh*:** 5:31 *Aziā* (LXX Ὀζίου, Ezra 2:49's Uzza, עזא); 5:34 *Agiā*, *Masiā* (LXX
  Ἁγιά, Μισαίας, no Hebrew counterpart found); 5:26 *Saviā* (LXX Σουδίου; perhaps Ezra 2:40's Hodaviah, not shown);
  8:2 *Eziam*, *Saviam* (LXX Ὀζίου; Ezra 7:4's line has Uzzi, עזי, and the names do not line up one to one).
- **4 Esdras names with no Hebrew or Greek:** *Sadaniæ* (1:1), and the scribes *Dabria*, *Selemia* (14:24). Their
  case is a separate question: after *adhibitīs*, an ablative absolute, they would be *-ā*, but the text has no
  macron.
- ***Oniās*** (21 words, 1–2 Maccabees, Sirach 50:1), Greek Ὀνίας: no Hebrew form of the name appears in any text
  seen here, so the rule's *-yāh* condition can't be checked. Left as a separate question.
- The *-aiās*/*-eiās* names (*Ēsāiās*, *Banaiās*, *Semeiās*…), which `ias-names.md` left short as an open question.
