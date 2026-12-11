# 3 Esdras, phase 2: the Septuagint's and the WEB's numbering mapped to 1738's

*2026-12-10. Brief: `MAPS-BRIEF.md` here. Decision 90: 3 Esdras keeps 1738's own numbering (451 verses: 58, 31, 24, 63, 73,
34, 13, 99, 56), so 1738's ids are the targets. Rows written: `1Esd` in `data/versification/lxx.map.tsv` (1 `=` row and 42
shift rows) and `web.map.tsv` (1 + 41), each block placed just before `Tob` (book order: `1Esd` before `Tob`). No Vulgate rows:
the Clementine Vulgate here has no 3 Esdras. Nothing else in the repo edited. Rows generated from a per-verse table (scratch
script, outside the repo) and compressed to contiguous runs; each note gives the first words of the run's first source verse
and of its first 1738 verse (`text/orig/1ES.usfm`, as printed).*

## Method

Every chapter read side by side: 1738's verse (`text/orig/1ES.usfm`) beside the WEB and Brenton's Greek
(`sources/parallel/<key>/1Esd.tsv`), both 448 verses (58, 30, 24, 63, 73, 34, 15, 96, 55). The readers' notes
(`data/review/1esd1-9-readers/reader-0N.md`) were used as leads only; every seam was decided on the texts.

Rule, as for Tobit: each source verse goes to **the 1738 verse where its content begins**; where only a few opening words (a
speech tag, a subject or participial phrase, the tail of the sentence before, one entry of a list) fall at the end of the 1738
verse before and the bulk lies in the next, to the next. In the lists (5:9–35, 8:29–40) a source verse goes to the 1738 verse
holding most of its names, the first one on a tie.

Nothing is left out as unaligned (`-`): every source verse has a 1738 verse where its content begins.

Checked with a script after writing: all 448 source verses of each text resolve through `parallel.aligned` / `realign` to the
table's target, every target exists in 1738, `aligned` reports no gaps, the result is **monotonic in both texts (no crossing)**,
and the unit tests pass. Shifted verses: Brenton 160, the WEB 158.

## Where the WEB and Brenton divide differently

The two have the same 448 verse numbers, and most of their seams agree. Where they differ, the target differs only once:

- **1:51–52**: Brenton's 1:51 is only *Αὐτοὶ δὲ ἐμυκτήρισαν ἐν τοῖς ἀγγέλοις αὐτοῦ* (= the end of 1738's 1:50, *deridebant
  eius nuntios*) → 1:50, and his 1:52 *καὶ ᾗ ἡμέρᾳ ἐλάλησε Κύριος …* → 1:51. The WEB's 1:51 runs on (*But they mocked his
  messengers. In the day when the Lord spoke, they scoffed at his prophets*) → 1:51 (few-words rule), and its 1:52 → 1:52.

Seams that differ with the same target: 1:10–12 (Brenton's 1:10 ends at *οἱ Λευῖται*, his 1:12 holds *and set them before all
the people*); 2:22–23; 3:17–19 (Brenton's 3:19 opens *πῶς ὑπερισχύει ὁ οἶνος*, the end of 1738's 3:18, → 3:19); 5:59–60
(Brenton's 5:60 opens with the Levites and their cymbals, the end of 1738's 5:59, → 5:60); 6:7–8 (Brenton's 6:7 ends with the
greeting *βασιλεῖ Δαρείῳ χαίρειν*, which opens the WEB's 6:8); 6:24–25; 8:17–21 (Brenton has no salt in 8:20); 8:43–44;
8:65–66; 8:86–87.

## Judgment calls (both texts unless named)

- **1:4, 1:13, 1:32, 2:3, 2:7, 3:5 (Brenton), 3:19 (Brenton), 4:5, 4:60, 4:63, 5:37, 5:60, 9:46, 9:47**: the source verse opens with a few words
  (or a clause ending a sentence) at the end of the 1738 verse before, and keeps its own number by the few-words rule. The
  closest of these: **4:5** *They kill and are killed, and don't disobey the king's commandment* is 1738's 4:4 end (*occidunt et
  occiduntur, neque regis dictum excedunt*), the tail of the Greek sentence of 4:4; **4:63** *to go up and to build Jerusalem and
  the temple* is the infinitive ending 1738's 4:62; **5:37** *and they could not show their families* is the main clause of
  1738's 5:36 parenthesis, but the verse's list entry (Dalan, Nekodan, 652) is 1738's 5:37; **9:47** *All the people answered,
  Amen* is the end of 1738's 9:46.
- **1:19–20**: 1:19 (*So the children of Israel … held the Passover … seven days*) opens with *egerunt Israelitæ, qui per id
  tempus aderant* at the end of 1738's 1:18, and goes to 1:19; 1:20 (*not since the prophet Samuel*) is inside 1738's 1:19 → 1:19.
  So 1:20–24 sit one back (1738's 1:19 holds the Greek's 19–20, 1:23–24 its 24).
- **5:8** (*They returned to Jerusalem … who came with Zorobabel, Jesus …*): the return is the end of 1738's 5:7, the leaders 5:8;
  the opening clause taken as few words → 5:8.
- **5:12–25, the list**: Brenton's and the WEB's 5:12 (Elam, Zathui, Chorbe, Bani) → 5:12 (Elam is the last name of 1738's 5:11);
  5:15 (Ater, Kilan, Azaru) → 5:16 (Ater is 1738's 5:15); so 5:15–21 sit one ahead and 1738's 5:15 shows no source verse.
  5:22 and 5:24 (two names each, split across two 1738 verses) keep their numbers by the tie rule.
- **5:50** (*Some joined them out of the other nations … they erected the altar … offered sacrifices morning and evening*) → 5:48
  (*quamuis in eos conspirarent reliquæ nationes*), though its altar and sacrifices are 1738's 5:49.
- **5:53** (*All those who had made any vow … began to offer sacrifices from the new moon of the seventh month*): *qui vota Deo
  nuncupauerant* ends 1738's 5:51 → 5:52 (few words). 5:54 (money to the masons) is also 5:52; 5:55 (carts to Sidon and Tyre) →
  5:53, whose opening *et carris Sidoniis et Tyriis* ends 5:52.
- **5:56–58**: 5:56 (second year, second month, Zorobabel … began) → 5:54 and spans 5:54–55; 5:57 (the foundation) → 5:56; 5:58
  (the Levites set over the work) → 5:57 and spans 5:57–58 and the first clause of 5:59.
- **5:68–69**: 5:68 (*they went to Zorobabel … and said, We will build together with you*) opens with a participle in 1738's
  5:66 → 5:67; 5:69 (*For we, just like you, obey your Lord, and sacrifice to him since Asbasareth*) opens in 5:67 (*sese enim
  eidem cum illis Domino obedire*) → 5:68, where its bulk lies. 5:70–73 → 5:69–72; 1738's 5:73 (*prohibitique sunt … duos annos*)
  is the end of the Greek's 5:73.
- **6:7** (the letter's heading *ἀντίγραφον ἐπιστολῆς …*, with the senders' names) → 6:6 (*Misit autem ille scriptam ad Darium
  epistolam, cuius exemplar est hoc*), where it begins; 1738's 6:7 (the address) shows none.
- **7:4** (*They finished these things by the commandment of the Lord … and with the consent of Cyrus, Darius, and Artaxerxes*):
  its first clause, a sentence of its own, is the end of 1738's 7:3 (*eaque Domini … iussu effecta sunt*) → 7:3; 7:5 (finished on
  23 Adar) → 7:4.
- **8:14** (*with that also which is given of the people for the temple … be collected: the gold and silver for bulls, rams*):
  begins at 1738's 8:12 (*præter ea, quæ a gente … collata fuerint*) → 8:12; 8:15 (*to offer sacrifices*) → 8:13.
- **8:46** (*commanded them to speak to Loddeus … to send us such men as might execute the priests' office*) → 8:42, where it
  begins; 1738's 8:43 shows none.
- **8:62** (*When we had been there three days, the silver and gold was weighed … on the fourth day*): the subordinate clause ends
  1738's 8:62 → 8:63.
- **8:69** (*The nation of Israel, the princes, the priests, and the Levites haven't put away …*): the subject ends 1738's 8:69 →
  8:70; 1738's 8:71 (the nations listed) shows none.
- **8:76–77**: 8:76 (*ever since the time of our fathers. We are in great sin*) → 8:78 (few words in 8:77); 8:77 (*For our sins … we
  with our kindred … were given up*) → 8:78, where it begins; 1738's 8:79 shows none.
- **8:90** (*Behold, now we are before you in our iniquities, for we can't stand …*) → 8:91 (*ecce tibi nos … ob scelera nostra
  obnoxios*), where it begins; 1738's 8:92 shows none.
- **8:92** (Jechonias speaks) → 8:95 (*… Iechonias Ieelis filius … sic clara voce loquitur*); his words are 1738's 8:96, which
  shows none.
- **9:49–55**: 9:49 (Attharates speaks) → 9:50, spanning 9:50–51's *omnes monuerunt*; 9:52 → 9:53 and holds 9:54; 9:53 → 9:55;
  9:54–55 → 9:56.

## 1738 verses no source verse reaches (from `aligned`, after writing)

| ch | Brenton | WEB |
|---|---|---|
| 1 | 8, 24, 52 | 8, 24 |
| 2 | 5, 31 | as Brenton |
| 5 | 15, 49, 55, 58, 73 | as Brenton |
| 6 | 7, 28 | as Brenton |
| 7 | 8 | as Brenton |
| 8 | 20, 30, 43, 48, 53, 55, 62, 71, 79, 84, 92, 94, 96 | as Brenton |
| 9 | 49, 54 | as Brenton |

All are content carried by a neighbouring source verse (a source verse cannot be split): none is missing from the Greek. 1738's
2:30–31 are the Greek's single 2:30; its 7:1–13 are the Greek's 7:1–15 in fewer, longer verses; its 8:1–99 are the Greek's
8:1–96, cut more finely in the decree, the lists and the prayer.

## Seen in passing (not decided here; for the notes search)

- 1:38: 1738 *eius fratrem Ioachazum abduxit in Aegyptum*; the Greek (*Ζαράκην … ἀνήγαγεν ἐξ Αἰγύπτου*) and the WEB name
  Zarakes and bring him *out of* Egypt.
- 2:14: 1738 and Brenton *5469* (*ἑξηκονταεννέα*); the WEB *five thousand four hundred seventy-nine*.
- 5:20 *Pirani 700* in 1738 has no counterpart in either (reader 04 noted it); 5:41 horses *736* (Brenton *ἑπτακισχίλιοι
  τριακονταέξ*, 7036).
- 5:39: 1738 *claritate et integritate instructus … pontifex* for the Greek *ἐνδεδυμένος τὴν δήλωσιν καὶ τὴν ἀλήθειαν*.
- 9:35 *Ex Ethmæ* (the WEB *Nooma*); 9:44 ends *… Nabaria et Analabone*, where the WEB has *Zacharias* (reader 09 noted it).
