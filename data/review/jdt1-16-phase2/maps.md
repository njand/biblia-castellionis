# Judith, phase 2: the Vulgate's, the Septuagint's and the WEB's numbering mapped to 1738's

*2026-12-11. Brief: `MAPS-BRIEF.md` here. Decision 90: Judith keeps 1738's own numbering (344 verses: 15, 16, 13, 16, 24, 24, 30, 35,
16, 23, 20, 20, 21, 23, 21, 27), so 1738's ids are the targets. Rows written: `Jdt` in `data/versification/vulgate.map.tsv` (1 `=`
row and 112 rows: 111 shifts and one `-`), `lxx.map.tsv` (1 + 92) and `web.map.tsv` (1 + 92; its old row "numbered as the KJV
(assumed …)" replaced in place). Placed after the `Tob` rows. Nothing else edited. The rows come from a per-verse table (scratch script,
outside the repo), compressed to contiguous runs of the same offset; each note gives the first words of the source verse and of 1738's
verse (`text/orig/JDT.usfm`, Castellio's *L.*/*G.* marks left out of the quotation).*

## Method

Every chapter read side by side: 1738's verses beside the Clementine Vulgate and the WEB (`sources/parallel/<key>/Jdt.tsv`). Brenton's
Greek has the same 339 verse ids as the WEB, and the WEB translates it verse for verse. The Greek was checked at every seam where a
call depended on where a verse begins (1:1, 2:28, 3:4, 4:5, 4:7, 5:10, 7:13, 7:19, 8:5, 10:2, 10:6, 10:9–10, 10:19, 11:10, 11:18, 14:8,
15:2, 16:1, 16:13), and the two divide alike at all of them. So `lxx` and `web` carry the same rows; only the notes differ (Greek
first words or English). The readers' notes (`jdt1-16-readers/`) were not consulted; every chapter was read through on its own.

Rule (as Tobit's): **the 1738 verse where the source verse's content begins**; but where only a few opening words (a speech tag, a
clause ending the sentence before) fall at the end of the 1738 verse before and the bulk lies in the next, the next. Where the
opening is a clause of its own and about as long as the rest, it decides. The borderline calls:

- WEB/Brenton 1:1 (*In the twelfth year of … Nebuchadnezzar … in the days of Arphaxad, who reigned over the Medes in Ecbatana*) → 1:1
  (*ARPHAXADVS Medorum rex fuit Ecbatanis*). Castellio moves the date clause to 1:6 and opens with Arphaxad. Mapping to 1:6 would
  make the whole chapter cross.
- Few words, sent to the next verse: WEB 1:9 / Vulgate 1:9 (*to all who were in Samaria*) → 1:10; Vulgate 1:6 (*in campo magno qui
  appellatur Ragau*) → 1:7; WEB 4:5 (*occupied … the tops of the high mountains*) → 4:4; Vulgate 5:5 / WEB 5:5 (Achior's speech tag)
  → 5:5; Vulgate 5:7 / WEB 5:7 (*first lived in Mesopotamia*) → 5:7; Vulgate 5:9 (*unum Deum cæli coluerunt*) → 5:8; Vulgate 5:11
  (*Cumque ejecissent eos Ægyptii*) → 5:12; WEB 6:3 (*He will send forth his might*) → 6:7; WEB 7:13 (*because all the inhabitants
  of Bethulia get their water from there*) → 7:13; Vulgate 8:10 / WEB 8:11 (*they came to her, and she said*) → 8:10; Vulgate 9:18
  (*Memento, Domine, testamenti tui*) → 9:15; WEB 10:2 (*that she rose up where she had fallen*) → 10:2; WEB 10:6 (*They went out to
  the gate*) → 10:6; Vulgate 10:11 (*cum descenderet montem, circa ortum diei*) → 10:12; WEB 11:11 → 11:10; WEB 11:18 (*Then I will
  come and tell you*) → 11:16; WEB 12:11 (*he said to Bagoas*) → 12:10; Vulgate 13:7 (*Confirma me, Domine*, which 1738 has at 13:7)
  → 13:5, where *respice … opera manuum mearum* is; Vulgate 14:4 → 14:4; WEB 14:8 (*Now tell me all the things you have done*) →
  14:10, Judith's account; Vulgate 15:2 (*ita ut nullus loqueretur*) → 15:2; WEB 16:13 (*I will sing to my God a new song*) → 16:14.
- A clause of its own, kept in the verse before: WEB 2:25 / Vulgate 2:15 (Cilicia) → 2:14; WEB 3:4 → 3:4; WEB 4:7 / Vulgate 4:6
  (the ascents) → 4:5; WEB 5:10 (*they went down into Egypt*) → 5:9; WEB 7:19 (*cried to the Lord … their spirit fainted*) → 7:18;
  WEB 8:5 / Vulgate 8:5 (the tent on the roof) → 8:4; WEB 9:6 → 9:4; WEB 10:19 (*They marveled at her beauty*) → 10:18; WEB 11:10
  (*don't neglect his word*) → 11:8; Vulgate 13:16 (*accendentes luminaria*) → 13:11; WEB 15:2 (*Trembling and fear fell upon them*)
  → 15:1; Vulgate 15:10 / WEB 15:9 (the elders' blessing tag) → 15:12.
- Across chapters: Vulgate 2:18 and WEB 2:28 (the terror) → 3:1; Vulgate 5:26–29 and WEB 5:22–24 (the uproar against Achior) →
  6:1–4 and 6:1–3; Vulgate 16:1 and WEB 16:1 (Judith begins the song) → 15:21; Vulgate 13:27–31 (Achior and the head) → 14:7–11.

## The Vulgate (Clementine)

**Recension**: Jerome's own, 346 verses. Shorter than the Greek in the narrative (no battle with Arphaxad, Greek 1:13–16; little
of Nebuchadnezzar's speech, Greek 2:5–13; the camps of Greek 7:17–18 missing), longer where Castellio marks *L.*: 104 of 1738's verses
hold an *L.* passage, and those read here match the Vulgate (the longest: 4:9–13 Eliakim's exhortation, 5:17–19, 6:2–4, 6:19–22,
7:27, 8:23–25, 9:6–12, 14:10–11, 14:16–20). 112 rows.

**Left out (`-`), one verse**: 8:14 *Sed quia patiens Dominus est, in hoc ipso pœniteamus, et indulgentiam ejus fusis lacrimis
postulemus*. Castellio's 8:15–17 here follow the Greek (8:14–17), and his *L.* passage in 8:17 begins with Vulgate 8:16
(*humiliemus illi animas nostras*). The nearest words, 8:17 *oremus cum fletu*, are 8:17's own.

**Crossings** (four; each verse placed where its content is, out of the Vulgate's order):
- 3:2–5: Vulgate 3:2 (*Desinat indignatio tua … melius est … viventes serviamus*) → 3:5 (*L. et omitte istam in nos sæuitiam*) and
  3:6; then 3:3–5 (*Omnis civitas nostra … montes … sint omnia nostra sub lege tua … servi tui sumus*) → 3:4, and 3:6 (*Veni nobis
  pacificus*) → 3:5. The Vulgate puts the plea before the list, Castellio after.
- 10:17–19: Vulgate 10:17 (*Cumque intrasset ante faciem ejus, statim captus est in suis oculis Holofernes*) → 10:23 (*Iuditha
  postquam in eius … conspectum venit*), then 10:18 (*Quis contemnat populum Hebræorum*) → 10:19, 10:19 (the canopy) → 10:21,
  10:20 → 10:23. The second half of 10:17 is 1738's 11:1 *adspectu primo captus oculis* (unmarked).
- 13:27–14:5: Vulgate 13:27–28 (Achior called; Judith: *Deus Israël, cui tu testimonium dedisti … ecce caput Holofernis*) → 14:10–11
  (Castellio's *L.* passage); 13:29–31 (Achior faints, worships, *Benedicta tu … in omni tabernaculo Jacob*) → 14:7–9; then Vulgate
  14:1–5 (hang the head, the sally) → 14:1–5. The Vulgate tells Achior's scene before Judith's orders, the Greek and Castellio after.
- 14:9–12: Vulgate 14:9–10 (the noise at the door; no one dared knock) → 14:16–17 (*L.*); 14:11–12 (the captains to the
  chamberlains: *Intrate … egressi mures de cavernis suis*) → 14:15, which tells the same in the Greek's order (Castellio's footnote
  *a) L. muros ex suis cauernis egressos* is on it).

Also out of the Vulgate's place but not crossing: 14:6 (Achior's conversion, before the morning) → 14:13, after the shout (the
Greek's place).

## Brenton's Septuagint and the WEB

**Recension**: the common Greek text, 339 verses, which Castellio translates and returns to at every *G.*. The WEB has the same verse
ids and the same divisions (checked at the seams listed under Method). 92 rows each; none left out; no crossings: every source verse
runs forward through 1738's numbering. Many-to-one runs where Castellio joins short Greek verses (2:5–13 Nebuchadnezzar's orders into
2:5–8; 7:8–12; 9:4–6; 16:4–18 shifted one throughout, since Castellio divides the song's opening, Greek 16:2, into 16:1–2).

## 1738 verses no source text reaches (from `aligned`, after writing)

Many are only content carried by a neighbouring source verse (a source verse cannot be split). Vulgate (70): 1:3, 5, 11, 14, 15;
2:6, 8; 3:3, 6, 11; 4:6, 14; 5:4, 9, 10, 16; 6:9–11, 15, 18; 7:5, 8, 11, 13, 14, 16–19, 21, 30; 8:6, 14, 15, 19, 21, 22, 27, 29, 35;
9:9, 13; 10:10, 17, 18, 20, 22; 11:4, 12, 16; 12:11, 13, 16; 13:3, 6, 17, 20; 14:6, 12, 20; 15:3, 7, 8, 13, 15, 18, 19; 16:2, 25.
Brenton and the WEB (67): 1:3; 3:5, 6, 10, 11; 4:6, 10–12, 14; 5:4, 10, 13, 17–19; 6:4, 8, 13, 24; 7:5, 8, 9, 19, 27; 8:5, 12, 20,
25, 26; 9:5, 6, 10, 11, 13; 10:9, 13, 19; 11:9, 15, 17; 12:11, 13, 16; 13:3, 5, 15, 17, 21; 14:4, 9, 11, 16, 17, 20; 15:2, 4, 7, 8,
14–16, 18; 16:2, 4, 25, 27. Where the content itself is missing, it is a passage marked *L.* (from the Vulgate) for the Greek, and
a Greek passage the Vulgate lacks for the Vulgate (1:14–15 the battle, 7:16–19 the camps, 8:21–22, 16:25 her goods).

## For the notes search

Passages only Castellio has (in neither the Vulgate nor the Greek): none found. Every verse read has its words in one or the other;
what he adds is joining words. The mixture itself may want a note where it changes the story:

- **11:1** *adspectu primo captus oculis*: Vulgate 10:17 (*statim captus est in suis oculis*), set unmarked inside a Greek verse.
- **14:7–11**: Achior's scene in the Greek's place (before it, Judith's orders), with the Vulgate's *L.* words of Judith (14:10–11)
  added after the Greek's 14:8–9.
- **8:1**: the Greek's genealogy in the text, the Vulgate's in footnote *d)*.

The Vulgate has what Castellio lacks (or reads otherwise):
- 8:14 (*patiens Dominus … pœniteamus*), left out above.
- Numbers: 2:1 the thirteenth year (1738 *duodeuicesimo*, the Greek's eighteenth); 1:2 walls thirty cubits wide (1738 fifty, the
  Greek's); 7:2 120,000 foot and 22,000 horse (1738 150,000 and 12,000; the Greek 170,000 and 12,000; Castellio's footnote *a) L.
  viginti. b) G. viginti duo.* stands here); 7:11 the siege's twenty days (1738 7:20 thirty-four, the Greek's); 8:4 three years and
  six months a widow (1738 four months, the Greek's).
- 16:26–27: chastity joined to virtue; *diebus festis procedens cum magna gloria* (mapped to 16:23, *Fiebat autem in dies clarior*,
  the nearest).
- 13:7 the order *Confirma me … respice*: Castellio has only *respice* in 13:5 and *confirma me* at the sword (13:7, as the Greek).

The Greek (Brenton, WEB) has what Castellio lacks: no passage found missing. Small things the reading saw: 8:7 *She remained on those
lands*; 16:23 *in the cave* of Manasses (1738 *tumulo*); 1:15 *to this day* (1738 *iaculis confixit: eoque ita profligato*).
