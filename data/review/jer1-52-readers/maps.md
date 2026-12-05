# Jeremiah: the Septuagint's and the Vulgate's numbering against the KJV

Phase 2's first step (decision 85; PLAN.md §4), 2026-12-05. Rows added to `data/versification/lxx.map.tsv` (42: the
book row and 41 shift rows) and `data/versification/vulgate.map.tsv` (2: the book row and one shift row). Sources:
`sources/parallel/lxx/Jer.tsv` (Brenton), `kjv`, `vulgate`, `bsb`; the OSHB map in `wlc.map.tsv` for 8:23.

## How it was checked

1. Verse counts per chapter (KJV, Vulgate, Brenton) and each Brenton chapter's verse numbers.
2. Each Brenton chapter's first and last verses, and its headings (ΤΗ ΑΙΓΥΠΤΩ, ΤΗ ΜΩΑΒ, ΤΟΙΣ ΥΙΟΙΣ ἈΜΜΩΝ …), read
   beside the KJV to find the KJV chapter it translates. Brenton's source numbers the verses of most moved chapters
   as the Hebrew does (its 26 runs 2-28, its 32 runs 15-38, its 46 runs 1-3, 14-18), so most rows move a whole
   chapter by a fixed offset; its 25:14-20 and 30 are numbered in the Septuagint's own way.
3. Every verse's length, Greek against the KJV, after the rows (ratio to the book's median, 0.85): 55 verses fall
   outside 0.6-1.6 of the median; each was read, and each is a shorter Greek text of the same verse (the
   Septuagint's shorter Jeremiah), none a misplaced verse. Every KJV verse under 75 characters (the "word of the
   LORD came" formulas, where a missing verse would shift the numbering) read beside its Greek: all in place
   except 16:1, now moved.
4. Three verses a chapter (first, middle, last of the verses aligned there) read Greek beside the KJV, for all 52
   chapters, and every moved or joined verse read in full.
5. `parallel.aligned("lxx", "Jer")`: 1,299 Brenton verses → 1,296 KJV ids; the only ids holding two Brenton verses are
   the three joins meant (10:5, 16:2, 25:13); no verse lands outside the KJV's verses; no `-` rows.
6. The Vulgate: counts equal the KJV's except 37 (20 against 21); every verse's length after the row (outside the band
   only 37:4, which holds KJV 37:4-5, and 7:8 and 29:24, both read and in place); three verses a chapter read.
7. Tests: `python -m unittest discover -s pipeline/tests -t .` — 233 run, OK (4 skipped).

## The Septuagint rows (in KJV order)

| Row | What it does |
|---|---|
| `Jer.8.23 → 9.1`, `Jer.9.1-25 → 9.2` | as the Hebrew (OSHB): Brenton's 8:23 (Τίς δώσει κεφαλῇ μου ὕδωρ) is KJV 9:1 |
| `Jer.10.9a → 10.5` | Brenton's 10:9a (Αἰρόμενα ἀρθήσονται … μὴ φοβηθῆτε αὐτά) is KJV 10:5b; joined after his 10:5. His 10:9 (silver from Tarshish) stays at 10:9 |
| `Jer.16.1 → 16.2` | Brenton's 16:1 (Καὶ σὺ μὴ λάβῃς γυναῖκα) is the first half of KJV 16:2; joined with his 16:2. KJV 16:1 (the word of the LORD came) is not in the Greek |
| `Jer.23.40a-b → 23.7` | the Septuagint has KJV 23:7-8 (the LORD liveth … out of the north) after 23:40 |
| `Jer.25.14 → 25.13` | Brenton's 25:14 (Ἃ ἐπροφήτευσεν Ἱερεμίας ἐπὶ τὰ ἔθνη, τὰ Αἰλάμ) is the end of KJV 25:13 (which Jeremiah hath prophesied against all the nations) with Elam's name; joined to 25:13 |
| `Jer.32.15-38 → 25.15` | the cup of wrath, KJV 25:15-38 (the source keeps the Hebrew verse numbers) |
| `Jer.33.1-24 → 26.1` … `Jer.51.31-35 → 45.1` | the Septuagint's 33-51 are KJV 26-45, one row a chapter (51 split into 44 and 45), each by the source's own verse numbers |
| `Jer.38.35 → 31.37`, `Jer.38.36-37 → 31.35`, with `38.1-34` and `38.38-40` | Brenton's 38:35-37 are KJV 31:37, 31:35, 31:36 (the heavens measured first, then the sun and the ordinances) |
| `Jer.26.2-28 → 46.2` | Egypt |
| `Jer.29.1-7 → 47.1` | the Philistines (ἘΠΙ ΤΟΥΣ ἈΛΛΟΦΥΛΟΥΣ) |
| `Jer.31.1-44 → 48.1` | Moab |
| `Jer.30.17-21 → 49.1` | Ammon |
| `Jer.30.1-16 → 49.7` | Edom (ΤΗ ἸΔΟΥΜΑΙΑ) |
| `Jer.30.29-33 → 49.23` | Damascus |
| `Jer.30.23-28 → 49.28` | Kedar and Hazor |
| `Jer.25.20 → 49.34`, `Jer.25.15-19 → 49.35` | Elam: Brenton's 25:15-19 are KJV 49:35-39; his 25:20 (Ἐν ἀρχῇ βασιλεύοντος Σεδεκίου … περὶ Αἰλάμ), the date the Septuagint puts last, is KJV 49:34 |
| `Jer.27.1-46 → 50.1`, `Jer.28.1-64 → 51.1` | Babylon |

Chapters 1-24 and 52 keep their numbers (apart from the rows above).

## The Vulgate row

`Jer.37.5-20 → 37.6`: the Vulgate's 37:4 runs on from Jeremiah's freedom (KJV 37:4) into Pharaoh's army (*Igitur
exercitus Pharaonis egressus est*, KJV 37:5), so its 37:5-20 are KJV 37:6-21. KJV 37:5 is left empty; the text
shows inside 37:4 (as the Vulgate rows for Acts 7:55 and Josh. 21:36 do).

## KJV verses empty beside the Greek (68)

Brenton has no verse for these; the Septuagint lacks them (or, at 2:1, 7:1, 11:7 and 16:1, keeps only a word or two,
shown in the next verse).

| Chapter | Verses |
|---|---|
| 2 | 1 (Brenton's 2:2 opens with Καὶ εἶπε) |
| 7 | 1 |
| 8 | 11-12 |
| 10 | 6-8, 10 |
| 11 | 7 (11:8 has only Καὶ οὐκ ἐποίησαν) |
| 16 | 1 |
| 17 | 1-4 |
| 25 | 14 |
| 27 | 1, 7, 13, 17, 21 |
| 29 | 16-20 |
| 30 | 10-11, 15, 22 |
| 33 | 14-26 |
| 39 | 4-13 |
| 46 | 1, 26 |
| 48 | 45-47 |
| 49 | 6 |
| 51 | 45-48 |
| 52 | 2-3, 15, 28-30 |

The Vulgate: one, 37:5 (inside 37:4).

## Doubts

- **25:14 → 25:13.** Brenton (and Rahlfs) treat τὰ Αἰλάμ as the heading of the Elam oracle; I joined the whole verse
  to KJV 25:13, whose last clause it translates, so that KJV 49:34 holds only the date verse (25:20), which renders
  all of 49:34. The other choice (25:14 with 25:20 at 49:34) would put the 25:13 clause beside Elam.
- **Half-verse boundaries left as is.** Where Brenton divides a verse pair at another point (5:16-17, 30:7-8 = his
  37:7-8, the start of 2:2), the verses stay where their numbers put them, as Isaiah's 63:19/64:1 was left.
- **Shorter Greek verses.** Many verses (e.g. 27:19-22, 29:14, 48:40-41) are much shorter in the Greek; they are the
  same verse, not misplaced, and need no row.
