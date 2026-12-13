# Sirach, phase 2: the Vulgate's, the Septuagint's and the WEB's numbering mapped to 1738's

*2026-12-13. Brief: `MAPS-BRIEF.md` here. Decision 90: Sirach keeps 1738's own numbering (`text/orig/SIR.usfm`, 1,570 verses,
the translator's preface as chapter 0, verses 1–9, and the headings 24:0 and 51:0), so 1738's ids are the targets. Rows written:
`Sir` in `data/versification/vulgate.map.tsv` (1 `=` row and 151 rows: 145 shifts, six `-`), `lxx.map.tsv` (1 + 233, no `-`) and
`web.map.tsv` (1 + 232, one `-`; its old row "numbered as the KJV (assumed …)" replaced in place). Placed after the `Wis` rows (at
the end of `vulgate` and `lxx`). Nothing else edited. The rows come from a per-verse table (scratch scripts, outside the repo),
compressed to contiguous runs of the same offset; each note gives the first five words of the source verse and of 1738's verse
(Castellio's *L.*/*G.*/*H.* marks left out of the quotation).*

## Method

Every chapter read side by side: 1738's verses beside the Clementine Vulgate and the WEB (`sources/parallel/<key>/Sir.tsv`). A
lexical alignment (Latin stems for the Vulgate; an English–Latin word list for the WEB) gave a first table; every chapter was then
read and the table corrected verse by verse (110 corrections for the Vulgate, about 230 for the WEB), the doubtful seams read in
full. Brenton's Greek outside chapters 30–36 has the WEB's ids (the WEB follows the NRSV's numbering there); the Greek/English
length ratio of every verse was screened and the outliers read. They differ in division only where the target does not change
(4:23, 7:26, 20:2, 30:12, 31:16–17 Greek = WEB 34:16–17, 38:34/39:1), and at 22:9–10 (Brenton's 22:9–10 are the WEB's 22:7–8:
the potsherds, the tale told to a sleeper) and 7:17 (below). So Brenton's rows are the WEB's, carried through its own numbering
in 30–36 and its lettered verses. The readers' notes (`sir1-51-readers/`) were used as leads only.

Rule (as Wisdom's, Tobit's and Judith's): **the 1738 verse where the source verse's content begins**; but where only a few opening
words fall at the end of the 1738 verse before and the bulk lies in the next, the next. Where the opening is a clause of its own and
about as long as the rest, it decides. Borderline calls:

- Few words, sent to the next verse: Vulgate 51:1 (the title *Oratio Jesu filii Sirach*) → 51:1, not 51:0; WEB 37:9 (*and say to
  you, "Your way is good."*, 1738's 37:9 end *tuum quidem institutum rectum esse, dicat*) → 37:10; WEB 23:27 (*And those who are
  left behind will know*, 1738's 23:34 end *scientque minores*) → 23:35; Brenton 30:26 (*καὶ ὡς τρυγῶν ἐπλήρωσα ληνόν*, the end of
  1738's 33:16) → 33:17 *Considerate*; Brenton's prologue 1:1d, 1:1e, 1:1f (each opens with the end of a 1738 sentence) → 0:6, 0:8,
  0:9.
- A clause of its own, kept in the verse before: WEB 24:28 (*The first man didn't know her perfectly*, 1738's 24:39 end *quam neque
  primus perfecte nouit*) → 24:39; WEB 32:8 (*Sum up your speech, many things in few words*, 1738's 32:9 end) → 32:9; WEB 44:11 (*A
  good inheritance remains with their offspring*, 1738's 44:10 end) → 44:10; WEB 48:20 (they called on the merciful Lord, 1738's
  48:20 end) → 48:20; Brenton 1:1a (*ἀλλὰ καὶ τοῖς ἐκτὸς*, 1738's 0:2 *sed etiam externis*) → 0:2.
- A whole source verse falling inside a 1738 verse after its start: WEB 45:14 (*His sacrifices shall be wholly burned, twice every
  day*, the last words of 1738's 45:16) → 45:16; WEB 45:21 → 45:25 (*scilicet vt Domini victimis vescerentur*); Brenton 7:17
  (*Ταπείνωσον σφόδρα τὴν ψυχήν σου*, 1738's 7:16 *animum tuum multum submitte*) → 7:16, its 7:17a–b → 7:17.
- The Vulgate (from the reading): 7:19 → 7:17; 14:17 → 14:16; 17:2 → 17:1; 19:18 → 19:20; 23:5 → 23:4; 35:22 → 35:23; 38:28 →
  38:27; 39:9 → 39:8; 41:6 → 41:5; 42:1 → 41:29 (Castellio ends chapter 41 with *Ita vere prudens eris*); 43:34 → 43:31; 44:13 →
  44:11; 44:27 → 45:1 (Castellio opens chapter 45 with Moses); 49:6 → 49:5.

**The WEB's empty rows.** The WEB keeps a row, empty, for each verse of the longer Greek text (GII) it leaves out (1:5, 7, 21; 3:19;
10:21; 11:15; 13:14; 16:15; 17:5, 9, 16, 18, 21; 18:3; 19:18, 21; 20:3, 32; 22:9; 23:28; 24:18, 24; 25:12; 26:19). Castellio
translates most of these passages, often in parentheses. Each empty row goes to the 1738 verse that has that passage where it
falls in order (1:21 → 1:26 *Domini metus peccata depellit*; 19:18 → 19:18; 24:18 → 24:24 *Ego pulchræ caritatis*; 24:24 → 24:34;
25:12 → 25:16; 26:19 → 26:23, the start of his 26:23–31; and the like). Where that would cross (20:3 → his 20:8 *Perpulchrum est,
reprehensum agere pœnitentiam*; 17:5 → his 17:5; 22:9 → his 22:8–9) or he lacks the passage (3:19, 18:3), the row goes with the
verse before. An empty row puts no text on the page, so this only matters for counts. Claude may prefer them all with the verse
before.

## The prologue (1738's 0:1–9)

- **Vulgate**: the Clementine has the prologue inside its 1:1 (*Prologus. Multorum nobis …* followed by *Omnis sapientia a Domino
  Deo est*). One row cannot be split, so `Sir.1.1 → Sir.0.1`: the whole prologue and 1:1 show at 0:1, and 1738's 0:2–9 and 1:1 have
  no Vulgate text. (Moving it to 1:1 instead would put the prologue beside *Omnis sapientia*; either loses something.)
- **Brenton**: the prologue is the unlettered `Sir.1.1` and `1:1a–g`; *ΠΑΣΑ σοφία* is `1:1h`. Rows: `Sir.1.1 → 0.1`, `1:1a-b → 0.2`
  (a → 0:2, b → 0:3, which also holds 0:4), `1:1c-d → 0.5` (c → 0:5, d → 0:6), `1:1e-f → 0.8` (e → 0:8, f → 0:9), `1:1g → 0.9`, `1:1h →
  1.1`. 0:4 and 0:7 get no Greek row of their own (their text is in b and d).
- **WEB**: has no prologue.

## The Vulgate (Clementine)

**Recension**: 1,592 verses; Castellio follows the Greek, keeping some Latin passages and marking them. 151 rows.

**Left out (`-`), six verses**, one per chapter (the map reader takes one `-` range per chapter): 1:19 *Timenti Dominum bene erit*;
19:6 *Qui peccat in animam suam, pœnitebit*; 29:23 *Vir repromittit de proximo suo*; 31:34 *Quid defraudat
vitam? mors.*; 35:3 *Et propitiationem litare sacrificii*; 37:22 *Vir peritus multos erudivit*. Castellio has none of them.

**Crossings, six** (where Castellio orders the Latin's clauses otherwise): 1:23 → 1:21; 7:11 → 7:9 (*Ne dicas: In multitudine
munerum*); 12:5 → 12:7 (then 12:6 → 12:4, 12:7 → 12:5); 20:4 → 20:8 (*Quam bonum est correptum manifestare pœnitentiam*, his
parenthesis; 20:5–8 → 20:4–7); 31:24 → 31:21 (*somnus sanitatis*; 31:23 → 31:22); 37:7 → 37:11.

## Brenton's Septuagint

**Recension**: the shorter Greek (GI), 1,370 verses, without the GII verses (its ids skip 1:5, 7, 21; 3:19, 25; 6:1–2 (as 6:2a–b);
10:21; 11:15–16; 13:14; 16:15–16; 17:5, 9, 16, 18, 21; 18:3; 19:18–19, 21; 22:7–8; 24:18, 24; 25:12; 26:19–27). 233 rows; none
left out.

**Chapters 30–36 in the Greek order** (the two blocks the Latin and the English exchange), so these crossings are certain: 30:1–24
→ 30:1–26; 30:25–40 → 33:16–32 (the gleaner; 30:39–40, the two *Εἰ ἔστι σοι οἰκέτης*, → 33:31–32); 31:1–26 → 34; 32:1–20 → 35;
33:1–11 → 36:1–11 (the prayer, to *Σύναγε πάσας φυλὰς Ἰακώβ*); 33:12 → 30:27 (*Λαμπρὰ καρδία*); 34:1–31 → 31; 35:1–24 → 32; 36:1–15 →
33:1–15; 36:16 (*Κᾀγὼ ἔσχατος ἠγρύπνησα, καὶ κατεκληρονόμησα αὐτοὺς*) → 33:16 (it joins the gleaner's opening to the prayer's 36:11
end; the gleaner's opening is where it begins); 36:17–31 → 36:12–27.

**Other crossings**: 10:10 (as the WEB's, below); 30:13a (*Καὶ μὴ παρίδῃς τὰς ἀγνοίας αὐτοῦ*) → 30:11 and 30:13b (*Κάμψον τὸν
τράχηλον αὐτοῦ ἐν νεότητι*) → 30:12, the halves Brenton prints after 30:13 (the WEB's 30:11b and 30:12a); Castellio's 30:11–12 have
neither clause. Lettered: 6:2a-b → 6:1-2.

## The WEB

**Recension**: 1,383 verses in the NRSV's numbering, but with chapters 30–36 in the Vulgate's order (30:1–25, 31:1–31, 32:1–24,
33:1–31, 34:1–26, 35:1–20, 36:1–26), so no block crossings; the GII verses as empty rows (above), some ids missing (11:16, 16:16,
19:19, 22:10, 26:20–27). No prologue. 232 rows.

**Left out (`-`), one verse**: 3:25 *There is no light without eyes. There is no wisdom without knowledge.* Castellio has nothing of
it; neither does the Vulgate.

**Crossing, one**: 10:9 (*Why are dirt and ashes proud?*) → 10:13, then 10:10 → 10:12 and 10:11 → 10:13: Castellio puts the
disease and king (*Longum morbum medicus …*) before the dust and ashes.

## The check (`parallel.aligned`, after writing)

Every source row resolves to an existing 1738 id or is left out; the numbering runs forward except at the crossings listed.
Vulgate: 1,592 rows, 1,476 1738 verses reached, 6 rows left out. WEB: 1,383 rows, 1,329 reached, 1 left out. Brenton: 1,370 rows,
1,322 reached, none left out.

## 1738 verses no source text reaches

Most are content carried by a neighbouring source verse (Castellio divides more finely: 1,570 verses against the Greek's 1,370).
The full lists (94 for the Vulgate, 241 for the WEB, 248 for Brenton) are what `aligned` gives; those none of the three reach (54):
0:4, 7; 1:34; 2:7; 5:4; 6:38; 10:10; 14:17; 17:5; 18:13; 19:19; 22:6, 8, 9, 27, 30; 24:0, 25, 35; 25:15; 26:24–31; 29:16, 17, 26;
32:12; 33:20; 35:22; 37:12; 38:28; 39:18; 41:19, 21, 24; 42:8; 43:28, 33; 44:22; 45:19; 46:14; 48:18, 21; 49:9, 15; 50:7, 32; 51:0, 4.
Of these, the ones whose content is missing from all three are under the notes search below; the rest are clauses the sources run
into a neighbour.

## For the notes search

Passages only Castellio has among the texts at hand (his parentheses, the longer Greek; Brenton has none, the WEB only an empty row,
the Vulgate not these):

- **17:5** *(Sexto loco, mentem quoque impertiuit, et septimo sermonem …)* (the WEB's empty 17:5).
- **22:9** *(Liberi, si cum contumacia imperitiaque fastuosi sunt …)* and **22:8** *Liberi, si cum proba vita victum habent* (the WEB's
  empty 22:9; the GII 22:9–10).
- **22:30** *(Nec enim spernenda semper angusta res est …)*.
- **26:23–31** *(Fili, ætatis tuæ vigorem incolumem conserua …)* to *(Clamosa mulier et linguax …)* (the GII 26:19–27; the WEB's
  empty 26:19).
- **29:16–17** (*Hominis beneficentia ipsi pro loculis est … et postea resurgat*), reached by no
  row.
- **50:32** *Prædicetur Deus in perpetuum) etiam atque etiam*, closing the parenthesis of 50:31.
- Also in parentheses, but with a source verse beside them: 1:26, 11:16, 17:8, 18:8, 19:18–19, 20:4, 20:8, 20:32, 23:36, 24:24–25,
  24:34–35, 25:16, 37:18, 38:37, 47:13 (the Vulgate has most; the WEB has their empty rows).

Places where the Vulgate or the Greek has what Castellio lacks (or reads otherwise):

- The Vulgate's six verses left out above (1:19, 19:6, 29:23, 31:34, 35:3, 37:22).
- The WEB's 3:25 (*no light without eyes*), not in Brenton's 3 either (its 3:25 is missing), nor in Castellio.
- Brenton's 30:13a–b (*do not overlook his follies*; *bow down his neck in youth*), not in Castellio's 30:11–12.
- The Vulgate's prologue heading *Prologus* and its title *Oratio Jesu filii Sirach* (51:1), where Castellio has his own heading
  51:0 *Iosuæ Sirachi filii precatio*.

## For Claude to decide

- The WEB's empty rows: placed with the passage Castellio has (in order) or with the verse before; could all go with the verse
  before.
- The Vulgate's prologue at 0:1 (rather than 1:1).
- Brenton's 30:13a–b to 30:11–12 (a crossing), rather than joining 30:13.
