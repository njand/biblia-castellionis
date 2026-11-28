# 2 Chronicles 10–18: aligner 2's report (2026-11-26)

Rows in `data/versification/2Chr.draft.edits.tsv` (rows 48–107, after aligner 1's 46), all `approved`, in book
order, notes in 2 Kings' style.

## Edits by op (60)

| op | count |
|---|---|
| split | 28 (one follow-on: `2Chr.10.2+chapter+split`) |
| merge | 30 |
| chapter | 1 (13:1) |
| opens | 1 (18:37) |
| absent | 0 |
| range | 0 |

Per chapter: ch. 10 – 11 (10:2/3 twice inside 1738's 10:2, 10:3/4, 10:5/6, 10:9–10, 10:13/14, 10:17/18); ch. 11 – 2
(11:2–4); ch. 12 – 3 (12:2/3, 12:15–16) and the 12/13 break (`chapter` at 13:1); ch. 13 – 14 (13:2/3, 13:4/5, 13:6/7,
13:10–12, 13:14/15, 13:16/17, 13:20–21); ch. 14 – 2 (14:9/10); ch. 15 – 6 (15:1/2, 15:5/6, 15:14/15); ch. 16 – 2
(16:13/14); ch. 17 – 8 (17:1/2, 17:3/4, 17:5/6, 17:7–9); ch. 18 – 10 (18:2–4, 18:9–10, 18:14/15, 18:19/20, 18:31–32,
18:33–35) and the 18/19 break (`opens` at 18:37).

Addressing after aligner 1's `chapter` at 10:2: 1738's 10:2 (now 10:1) is split as `2Chr.10.2+chapter`, and the
second split inside it as `2Chr.10.2+chapter+split` (the ids `apply_edits` gives; tested).

## Tests

`python -m pipeline versify 2Chr --draft --to <copy>` on scratch copies of `text/draft/2CH.usfm` and
`text/orig/draft/2CH.usfm`: both "106 edits, 105 boundaries moved, 42 verses renumbered", same words; the only problems
are 2Chr 19 (13 vs 11: 1738's 18:37 now opens it), 21, 25, 26, 27, 33 and 35, outside this range. Chapters 10–18 now
have the KJV's counts (19, 23, 16, 22, 15, 19, 14, 19, 34); the two copies have the same verse ids and the same number
of words in every verse of 10–19. Ch. 13 opens with `\nb` (mid-sentence, *qui Jeroboamo annum duodevicesimum
regnante*), ch. 19 with `\p` before *Josaphatus autem Judaeae rex*. I then read 10–18 of the renumbered draft against
the KJV verse by verse.

## Judgment calls

- **12:16 / 13:1** (`chapter`, as 2 Kgs 12:1): 1738's 13:1 *Postquam Roboamus ad manes concessit … successit ei in
  regnum Abias ejus filius,* ends ch. 12 as KJV 12:16; KJV 13:1 begins at the relative *qui Jeroboamo annum
  duodevicesimum regnante, regnare coepit in Judaea.*, so the break falls mid-sentence (`\nb`). 1738's 12:16 (*Fuit
  autem … perpetuum bellum.*, KJV 15b) joins 15.
- **18:37 → 19:1** (`opens`, no anchor): *Josaphatus autem Judaeae rex domum Hierosolymam rediit incolumis.* opens
  ch. 19. Aligner 3 then has ch. 19 at 13 verses: 1738's 19:1 *Ei obviam egressus Jehus* is the new 19:2 (KJV 2a) and
  1738's 19:2 *tene impio* (KJV 2b) and 19:12 *et Zabadias* (KJV 11b) are the readers' merges; 1738's ids there are
  unchanged.
- **12:2–3, one sentence with the verb last, split at KJV 3's start**: *anno ejus regni quinto Sesacus Aegypti rex*
  (KJV 2) ‖ *cum mille ducentis quadrigis … comitati,* (KJV 3) *expeditionem in Hierosolymitanos, qui a Jova
  defecerant, fecit,* (KJV 2's 'came up against Jerusalem, because they had transgressed'). 1738's margin *3* stands at
  *expeditionem* (reader 04 asked for a check). Split at *cum mille ducentis*, so 2 and 3 each begin with their own
  words; KJV 2's verb stays at 3's end, where Castellio's order puts it (no place for that boundary). Keeping 1738's
  division would leave all of KJV 3 in verse 2.
- **11:2–4**: split at *ut Roboamo Solomonis filio* (KJV 3 'Speak unto Rehoboam'); 1738's 3 *Jovae nomine
  nuntiaret, ne expeditionem facerent …* serves as KJV 4 'Thus saith the LORD', though its verb *nuntiaret* is KJV 3's
  'Speak', placed after the persons; left so. 1738's 4 *Ita illi … destiterunt* (KJV 4b) joins it.
- **10:1–3**: 1738's 10:2 (now 10:1) holds KJV 1–3a: split at the subject *Jeroboamus Nabati filius* (KJV 2) and at
  the main verb *arcessitus evocatusque adfuit* (KJV 3 'And they sent and called him. So Jeroboam … came'); 1738's 3
  opens with *Atque hi a Roboamo postularunt,* (KJV 3 'and spake to Rehoboam, saying'), moved back, and KJV 4 begins at
  the request *ut, quoniam ab ejus patre jugo pressi fuissent*.
- **Lead-in clauses moved back to the verse they report** (as aligner 1 and 2 Kgs): 10:5 *Atque illis digressis,*
  ('And the people departed'), 13:3 *Quum esset autem bellum inter Abiam et Jeroboamum:* (KJV 2b), 13:5 *audite me,
  Jeroboame, et omnes Israelitae!* (KJV 4b), 13:12 *Retinemus enim nos institutionem … a vobis derelicti:* (KJV 11b),
  14:10 *Qui quum ad Maresam pervenisset:* (KJV 9b), 15:6 *quod omnes incolae multis agitabantur tumultibus,* (KJV 5b),
  17:2 *qui victis a se Israelitis,* (KJV 1b 'and strengthened himself against Israel'), 17:5 *multasque divitias et
  gloriam consecutus,* (KJV 5b), 18:15 *Michaea, bellumne … dabitur vobis de eis victoria.* (KJV 14b), 18:20 *Atque
  aliis aliter dicentibus:* (KJV 19b).
- **Splits inside a sentence where the KJV verse's words stand clear**: 10:14 at *juvenum secutus consilium, ita
  dixit:*; 10:18 at *a quo rege Roboamo missus* (reader 04 placed 1738's 18 by its margin at *Itaque*); 13:7 at *ad
  quem sese adgregaverunt*; 13:11 at *et Jovae solida sacrificia*; 13:15 at *classicumque cecinere Judaei:*; 13:17 at
  *magnam ab Abia et ejus copiis cladem*; 15:2 at *Asae obviam egressus*; 15:15 at *eoque sacramento laetati sunt*;
  16:14 at *et humatus est in sepulcro suo*; 17:4 at *sed Deo suo patrio studuit* (one verb for both halves); 17:9 at
  *qui per Judaeam docerent*; 18:3 at *rogabat, an vellet se … comitari* (KJV 3 'Wilt thou go with me'); 18:4 at *sed
  interim tibi censeo, inquit*.
- **Introductions at a verse's end left where Castellio puts them**: 17:13 *quorum per familias ducta ratio haec est.*
  (KJV 14 'And these are the numbers of them according to the house of their fathers', introducing the list, as
  aligner 1's 6:13 *sic locutus est:*); 18:18 *atque ita dicentem:* (KJV 19 'And the LORD said').
- **Readers' starts confirmed as the KJV's**: 10:8 *quaerens* (KJV 9), 13:4 *surrexit* (KJV 4; its subject *Abias*
  stands in 3), 14:11 *Jovam Deum suum* (KJV 11; subject *Asa* in 10), 15:4 *sed*, 16:5–14 (gutter numerals placed by
  reader 05).
- No `absent`, no `range`.
- Seen in passing (not a versification matter): Castellio's numbers in 13:3 and 13:17 are a tenth of the Hebrew's
  (*quadraginta millibus*, *octoginta … millia*, *quinquaginta millibus*; KJV 400,000, 800,000, 500,000), a possible
  candidate for `pipeline notes`.
