# Job: one form per person, place and people (names reader, 2026-11-30)

Both passes in one: the names reader's (Nehemiah's method, `../neh1-13-phase2/names.md`) and decision 88's
(`../names-2chr-neh-2026-11-28.md`: one spelling per person and place across the Bible, rules S/B/H/V/M/J/P, unified
only where the Hebrew is the same and the person or place the same).

**Method.** Every capitalized word of `text/draft/JOB.preview.usfm` (the draft with r1–r10's rows merged in
`data/decisions/Job.forms.tsv` and `Job.layout.tsv`) not opening a sentence, and every sentence-opening one (411
capitalized keys in all, read by eye), with the lower-case words that are names or name-adjectives (*satan, ramia, ophireo, æthiopicus*), each
checked against: the settled form (`data/gold/`, every settled book, by unmarked key, script in the scratch folder
`…/scratchpad/job-names/gold.py`), Gaffiot and Wiktionary (`pipeline latin macron`), the Hebrew (WLC vowels; qamets,
tsere, holem, shureq, hireq-yod long, decision 52), 1738 as printed (`text/orig/JOB.usfm`, the read lines), and 1573
(the cached hOCR, `sources/mdz-1573/354–377.hocr`, searched for every name). Job has no other book's preview to
compare (no other in `text/draft/`). Rules carried over: the settled form or mark wins (S); Hebrew-only marks (2 Kings'
call 4, kept by Nathan 2026-11-23; Ezra's and Nehemiah's call 2); the gentilic *-īta* long, as every settled one
(*Isrāēlīta, Ammonīta, Bēthlehemīta, Lēvīta*: 0 settled gentilics in short *-ita*); a name in apposition to an
ablative takes *-ā* (the settled *in terrā Tōbā*, *in urbe Sodomā*).

**Output**: `names-forms.tsv`, **40 rows**, only where the decided form differs from the preview; each note says what it
replaces (all 40). Every row's form, unmarked, spells one word of its verse in `text/draft/JOB.usfm` (checked by
script), except **25:1 *Sūhīta***, which assumes draft fix 1 below: **apply the fix before merging that row.** The
42:14 row (*Jemīam*) is written on the draft's present word; if the waiting draft fix §5.9 (*Jeminam*) is accepted, it
becomes *Jemīnam*. 13 rows carry a Hebrew-only mark (*Sōphar* 4, *Naamāthīta* 4, *Barachēlis* 2, *Leviāthānem,
Jemīam, Querenappūcam*), the others a settled stem, mark or ending. No row changes a capital (a
forms row cannot; the capitals are the layout rows').

The printed text (`text/orig/JOB.usfm`) keeps 1738's spellings and lower case whatever is decided here.

## Proposed draft fix (decision 88, rule P)

The old words occur once in their verse of `text/draft/JOB.usfm` (checked by script).

**Decision:** (for Nathan)

1. **25:1** *Suitha* → *Suhita*: Bildad the Shuhite (הַשֻּׁחִי, the same Hebrew name as 2:11, 8:1, 42:9 הַשּׁוּחִי, a vowel
   letter aside; one man). 1738 prints *Suhita* at 2:11, 8:1, 18:1 and 42:9 and *Suitha* only here (leaf 634, read on
   the page: the voted OCR *Suitha* too; Wikisource *Suitha*, from 1738); **1573 prints *Suhita* here** (hOCR, canvas
   366: *hæc Baldadus Suhita respondit huiusmodi verbis*), as at 2:11 (canvas 356), 8:1 (359), 18:1 (363) and 42:9
   (374). The *h* and *i* changed places in 1738 (or its source): a slip, as Nehemiah's *Zadbīēle*. Recommended.
    **Apply:** `Job.25.1` la: `Baldadus Suitha respondit` → `Baldadus Suhita respondit`

   The 25:1 layout row (`Job.layout.tsv`, r6) has *Suitha* in its text: the merge must carry the fix into it, as it did
   for the other draft fixes.

**Not proposed (decision 88: not the same person, or the identity a judgment):**
- *Elīphas, Elīpham* (Eliphaz the Temanite, אֱלִיפַז) beside the settled *Elīphazus, -um, -ī* (Gen 36:4–15, 1 Chr
  1:35–36): the same Hebrew name of another man (Esau's son); Castellio's *-s* kept, the settled mark taken.
- *Hūsā* (the land of Uz, עוּץ) beside the settled *Usum, Usus* (Aram's son, Gen 10:23, 1 Chr 1:17) and *Ūzum, Ūzus*
  (Dishan's son, Gen 36:28, 1 Chr 1:42): the same Hebrew name of two men; which (if either) the land is named after is
  not said. Castellio's *Husa* (1573 the same, canvas 355) kept; *Hū-* as *Ūzus*. For later books: Jer 25:20 and Lam
  4:21's *land of Uz* would follow *Hūs-*.
- *Thēmānīta* beside the settled *ex terrā thēmāniā* (Gen 36:34, the same Hebrew הַתֵּימָנִי) and *Thēmāniōrum* (1 Chr
  1:45): the same stem, but Castellio's other adjective (*-īta* for *-ius*), not a spelling; the stem and its marks are
  the settled ones.
- *Sūhīta* beside the settled *Suam, Sua* (Abraham's son Shuah, שׁוּחַ, Gen 25:2, 1 Chr 1:32) and *Būzīta* beside the
  settled *Busum* (Nahor's son Buz, בּוּז, Gen 22:21): the gentilics are traditionally from these men, but the text does
  not say so (call 3).
- *Naamāthīta* beside the settled *Naama* (the town of Judah, Josh 15:41): Zophar's Naamah is not known to be it.
- *rāmiā* (Elihu's family of Ram, רָם) beside the settled *Rāmus* (Hezron's son, Ruth 4:19, 1 Chr 2:9): another Ram;
  the settled mark taken.

## Every name

| Name | Verses (preview) | Hebrew · 1573 | Decided | Why |
|---|---|---|---|---|
| Job | *Jōbus, -um, -ī, -ō, -e* (53) | אִיּוֹב · *Iobus* | **confirmed** | Gaffiot *Jōbus, ī*; the settled *Jōbī* (Jas 5:11) |
| Uz | *Husa* 1:1 | עוּץ · *Husa* (355) | ***Hūsā*** | ablative in apposition to *regiōne*; the shureq, as the settled *Ūzus* |
| the Sabeans | *Sabæī* 1:15 | שְׁבָא · *Sabæi* (356) | **confirmed** | Gaffiot *Săbæī*; the settled *Sabæ* (1 Kgs 10:1), *Sabam* (Gen 10:28) |
| the Chaldeans | *Chaldæī* 1:17 | כַּשְׂדִּים · *Chaldæi* (356) | **confirmed** | the settled *Chaldæī* (2 Kgs 25) |
| Satan | *satan, satani, satanem* 1:6–2:7 (13) | הַשָּׂטָן · *Satan* (355–356) | ***satanī*** ×4 (1:7, 1:8, 1:12, 2:6); *satan, satanem* kept | the dative's long *-ī*, the stem short (settled *Satan*, Gaffiot *sătăn*); the capital: call 1 |
| Eliphaz the Temanite | *Eliphas* ×5, *Elipham* 42:7; *Themanita* ×5, *Themanitam* 42:7 | אֱלִיפַז הַתֵּימָנִי · *Eliphas Themanita*, *Elipham Themanitam* (374) | ***Elīphas, Elīpham; Thēmānīta, Thēmānītam*** | the settled *Elīphaz-* marks and *Thēmān-* stem; *-īta*; not unified (another man; another adjective) |
| Bildad the Shuhite | *Baldadus* ×5; *Suhita* ×4, *Suitha* 25:1 | בִּלְדַּד הַשּׁוּחִי · *Baldadus Suhita* (356, 359, 363, 366, 374) | *Baldadus* kept; ***Sūhīta*** ×5 | *Baldadus*: Castellio's *a* for the hireq (no yod), patah: no long vowel; *Sūhīta*: the shureq (settled *Sūhæ*, *Sūhāmō*), *-īta*; 25:1 draft fix 1 |
| Zophar the Naamathite | *Sophar* ×4; *Naamathita* ×4 | צֹפַר הַנַּעֲמָתִי · *Sophar Naamathita* (356, 360, 363, 374) | ***Sōphar; Naamāthīta*** | holem; qamets, hireq-yod (Hebrew only) |
| Elihu son of Barachel the Buzite, of the family of Ram | *Elīus* ×6; *Barachelis* ×2; *Buzita* ×2; *ramia* 32:2 | אֱלִיהוּא בֶן־בַּרַכְאֵל הַבּוּזִי מִמִּשְׁפַּחַת רָם · *Elius Barachelis filius Buzita, ex cognatione Ramia* (369) | *Elīus* **confirmed**; ***Barachēlis, Būzīta, rāmiā*** | *Elīus* the settled (1 Chr 12:20, 26:7, 27:18, the same Hebrew name); *-ēl* the tsere; *Bū-* the settled *Būsī*; *rāmiā* ablative adjective, *Rā-* the settled *Rāmus* |
| Tema, Sheba | *Themam, Sabam* 6:19 | תֵּמָא, שְׁבָא · *Themam* (358) | **confirmed** | the settled *Thema* (Gen 25:15, 1 Chr 1:30, unmarked: S over the tsere), *Sabam* (Gen 10:28) |
| Leviathan | *Leviathanem* 3:8 | לִוְיָתָן · *Leuiathanem* (356) | ***Leviāthānem*** | the two qamets (Gaffiot *Leviathan* gives no quantities). Castellio names Leviathan only here: 41:1 *bālænam*, 40:15 *elephās* (Behemoth) are Latin words, 26:12 and 9:13 have no *Rahab* |
| Ophir | *Ophirisque* 22:24; *ophireo* 28:16 | אוֹפִיר · *Ophiris&* (365), *Ophireo* (367) | ***Ophīrisque, ophīreō*** | the settled *Ophīr-* (*O-* unmarked there); *-eus* short as *aureus* |
| Ethiopia | *æthiopicus* 28:19 | כּוּשׁ · *Ethiopicus* (367) | **confirmed** | Gaffiot *Æthĭŏpĭcus*: no long vowel |
| the Jordan | *Jordānem* 40:23 | יַרְדֵּן · *Iordanem* (373) | **confirmed** | the settled *Jordānem* |
| Adam | *Ādamus* 31:33 | אָדָם · *Adamus* (369) | **confirmed** | the settled *Ādamus* (Gen 4:1, 1 Chr 1:1) |
| the stars | *Arctūrum* 9:9, 38:32; *Ōrīōnem* 9:9, *Ōrīōnis* 38:31; *Vergiliās* 9:9, *Vergiliārum* 38:31; *Lūciferum* 38:32 | | **confirmed** | Latin words, Gaffiot and Wiktionary: *Arctūrus*, *Vergĭlĭæ, ārum*, *Lūcĭfĕr*. *Ōrīōn-*: Wiktionary and the M source *Ōrīōnis*, Gaffiot *Ōrīōn, ŏnis* (the *o* of the stem short); the preview's *-ōn-* kept, with two sources of three (a call for Nathan only if he wants Gaffiot's) |
| the underworld | *Plūtō* 26:6, 28:22 (*orcus* 26:6) | | **confirmed** | Gaffiot, Wiktionary *Plūtō* |
| Job's daughters | *Jemiam, Cassiam, Querenappucam* 42:14 | יְמִימָה, קְצִיעָה, קֶרֶן הַפּוּךְ · *Ieminam … Cassiam … Querenappucam* (374) | ***Jemīam*** (or ***Jemīnam*** with §5.9), *Cassiam* kept, ***Querenappūcam*** | *Jem-ī-*: the hireq-yod (Castellio drops the second *m*; 1573 has *n* for it); *Cassiam* is the Latin *cassia*, the spice the Hebrew name means (Gaffiot *căsĭa, cassia*: no long vowel), not a transliteration of *Qəṣîʿāh*, so the hireq-yod is not marked; *-pūc-* the shureq, the segols short |

## Questions for Nathan

1. **Satan's capital** (r1's question), 1:6–2:7, 13 words (*satan* ×8, *satani* ×4, *satanem* 2:1). Evidence:
   - 1738 prints lower case all 13 times (read on the page; `text/orig/JOB.usfm` 1:6–2:7), but *Satan* at 1 Chr 21:1
     (`text/orig/1CH.usfm`), settled so.
   - **1573 capitalizes** every one its hOCR shows (12 of the 13; canvases 355–356: *Satan*, *Satani*, *Satanem*), and
     its chapter summaries too (*instigante Satane*). Wikisource has *Satan* (1:6).
   - The Hebrew has the article here, *haśśāṭān* ("the adversary"), and none at 1 Chr 21:1 (*śāṭān*), the usual reason
     given for reading a title in Job and a name in Chronicles. The Vulgate (*Satan*), the KJV and the BSB capitalize
     Job 1:6. The LXX has *ὁ διάβολος*. Gaffiot's headword is lower case, *sătăn*.
   - The NT has *Satanās* (settled), 1 Chr 21:1 *Satan*.

   **Recommendation: capitalize** (*Satan, Satanī, Satanem*), following 1573, Castellio's last revised text, and the
   one spelling the rest of the Bible gives him. 1738's lower case may be its printer's, since 1573 has the capitals.
   The printed text keeps 1738's lower case either way. If accepted, the change goes in the layout rows of the 10
   verses (1:6, 1:7, 1:8, 1:9, 1:12, 2:1, 2:2, 2:4, 2:6, 2:7; one word's case each, two words in 1:7, 1:12 and 2:1).
   The forms rows *satanī* stand either way. Hebrew-only reading: keep lower case as "the adversary".
2. **25:1 *Suitha* → *Suhita*** (draft fix 1): recommended. If Castellio's *Suitha* is kept, the 25:1 row becomes
   *Sūitha* (the shureq; *-itha* with no hireq-yod mark to place, since the letters are out of order).
3. **The gentilics' identities** (decision 88, rule J, not proposed): *Būzīta* (Elihu the Buzite) might be the people
   of Nahor's son Buz, the settled *Busum* (Gen 22:21; and *Būsī* 1 Chr 5:14 for another Buz, both with *s*), and
   *Sūhīta* (Bildad the Shuhite) the people of Abraham's son Shuah, the settled *Sua, Suam* (Gen 25:2). If Nathan takes
   them as the same peoples, rule S would make them *Būsīta* and *Sūīta* (dropping Castellio's *h*, which 1573 and 1738
   print in all five). Recommended: keep Castellio's forms. The text does not name the ancestors, and Castellio's *h*
   is the Hebrew's *ḥ*.
4. **Hebrew-only marks** (13 rows: *Sōphar, Naamāthīta, Barachēlis, Leviāthānem, Jemīam, Querenappūcam*): as 2 Kings'
   call 4 (kept by Nathan) and Nehemiah's call 2. If dropped, *Sōphar, Leviāthānem, Jemīam, Querenappūcam* go,
   *Naamāthīta* becomes *Naamathīta* (the gentilic's *-īta* stays) and *Barachēlis* stays only if the settled *-ēl*
   names (*Jeīēl, Cadmīēl*) are taken as its rule.
5. **42:14 *Jemīam* / *Jemīnam***: the row follows the draft. If §5.9 of `../job1-42-draft-fixes.md` is accepted
   (*Jeminam*, 1573, 1750, Wikisource), the row's form becomes *Jemīnam*.

## Noticed, not changed

- **Capitals of the name-adjectives**: 1738 prints *ramia* 32:2, *ophireo* 28:16 and *æthiopicus* 28:19 lower case;
  1573 prints *Ramia*, *Ophireo*, *Ethiopicus* (canvases 369, 367), and Wikisource *Ramia*. The layout rows (r7, r8)
  keep 1738's lower case, as the settled *ex terrā thēmāniā* (Gen 36:34) is lower case. Left to the layout rows; listed
  for the proofreaders, since the settled books are not consistent here (Nehemiah's preview capitalizes *Mōabīticās*,
  *Azōticās*).
- **28:18 *Ramot et gabis***: Castellio transliterates the Hebrew words for coral and crystal (רָאמוֹת, גָּבִישׁ) rather
  than naming; not names, left to the forms. By the Hebrew they would be *Rāmōt*, *gābīs*. The preview leaves them
  unmarked. The capital *Ramot* only opens the verse.
- **6:10 *Augustī*** (the Holy One, God): a title, capitalized by the layout row, not a name; Gaffiot *augustus*: no
  mark needed.
- **2:11, 42:9** are the only verses with all three friends; their forms agree with 4:1, 8:1, 11:1 etc. after the rows
  above.

## Report

- **Rows**: 40 in `names-forms.tsv` (*Elīphas* 5, *Thēmānīta* 5, *Sūhīta* 5, *Sōphar* 4, *Naamāthīta* 4, *satanī* 4,
  *Barachēlis* 2, *Būzīta* 2, one each: *Hūsā, Elīpham, Thēmānītam, rāmiā, Ophīrisque, ophīreō, Leviāthānem, Jemīam,
  Querenappūcam*); all replace preview forms; 25:1 assumes the draft fix; 42:14 follows the draft (Jemīnam if §5.9 is
  accepted).
- **Draft fixes proposed** (1, 1 Apply line): 25:1 *Suitha → Suhita* (rule P; 1573 *Suhita*).
- **For Nathan**: calls 1 (*Satan*'s capital: recommended capitalized, with 1573), 2 (*Suhita*), 3 (*Būzīta, Sūhīta*
  kept, not unified with *Busum, Sua*), 4 (Hebrew-only marks), 5 (*Jemīam/Jemīnam*).
