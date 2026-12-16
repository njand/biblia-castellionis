# 4 Esdras, phase 2: the WEB's numbering mapped to 1738's

*2026-12-15. Brief: `MAPS-BRIEF.md` here. Decision 90: 1738's own numbering, so its ids are the targets (`text/orig/2ES.usfm`,
approved, decision 119: 872 verses, 40, 48, 37, 52, 55, 59, 70, 60, 47, 60, 46, 51, 58, 48, 63, 78; its margin skips 8:3–4).
Source: the WEB only (`sources/parallel/web/2Esd.tsv`, 945 verses: 40, 48, 36, 52, 56, 59, 140, 63, 47, 59, 46, 51, 58, 48, 63,
78); the Clementine Vulgate here and Brenton lack 4 Esdras.*

| File | `2Esd` |
|---|---|
| `web.map.tsv` | 1 `=` row + 14 rows, after the `Bel` rows (13 runs and the `-` row for 7:36–105) |

*No other repo file edited. The rows were built by a scratch script from the per-verse calls below and compressed to contiguous
runs. Each note gives the first five words of the run's first WEB verse and of 1738's verse.*

## Method

I read every chapter of 1738's text beside the WEB, verse by verse. For each verse I compared the opening and closing words of
both, and read the full text wherever the seams did not match. The phase 1 readers' numbering notes
(`2esd1-16-readers/STATUS.md`) were leads only. Rule (as for Baruch, the Letter, Susanna and Bel): a WEB verse goes to the 1738
verse where its content begins. Where only a few opening words fall at the end of the 1738 verse before, it goes to the next.
Where the opening is a clause of its own and about as long as the rest, the opening decides.

## Per chapter

- **1, 2, 4, 6, 12, 13: divide as 1738 throughout.** I checked the seams where a few words cross (e.g. 2:43/44, 4:2/3 and 4/5,
  12:1/2, 12:29/30, 13:7/8, 13:20/21, 13:25/26), and they stay where they are under the rule.
- **3** (1738 37, WEB 36): 1738 splits the WEB's 3:31–33 differently. WEB 31 → 31 (*neque tu … significasti*); WEB 32 (*Or is there
  any other nation*) → 32, inside it after *Numquid meliora facit Babylon* (WEB 31's end); WEB 33 (*Yet their reward doesn't
  appear … abound in wealth*) → **33**, whose second half (*illarum quidem operæ pretium non adparet …*) is that opening clause.
  That leaves 1738's 34 (*Peragrans enim gentes …*, the rest of WEB 33) with no WEB verse of its own. Sending WEB 33 to 34
  would only empty 33 instead. WEB 34–36 → 35–37.
- **5** (55 against 56): WEB 52 → 52; WEB 53 (*She also will answer you*) falls inside 1738's 52 (*et dicet illa tibi …*) → 52;
  WEB 54–56 → 53–55.
- **7**: 1–35 as 1738. **WEB 7:36–105, the passage found in 1875, is in no 1738 verse: `-`.** Castellio's 7:35 (*præmium
  subsequetur …*) runs straight on to his 7:36 (*Et ego: primus Abrahamus …*), which is WEB 106. WEB 106–140 → 36–70. At
  107/108, *et Samuelis tempore* ends his 37 (a few words), so WEB 108 → 38.
- **8** (1738 1, 2, 5–62): WEB 3 (*Many have been created, but few will be saved*) and WEB 4 (*Drink your fill of understanding
  then, O my soul*) are both inside 1738's 2 (*… multis quidem creatis, sed paucis seruandis. At ego: hauri ergo, o anima mea …*) →
  2 (two single rows, since a run would carry 4 to 3, which does not exist). WEB 5–48 → 5–48. WEB 48 (*Yet in this will you be
  admirable*) and 49 (*in that you have humbled yourself*) are both 1738's 48 (*Ideo autem in pretio es … quoniam tu te …
  submittis*), and WEB 49–63 → 48–62. At 15/16 and 19/20 the opening words of WEB 16 and 20 fall inside 1738's 16 and 20, so they
  stay where they are.
- **9**: WEB 13 holds 1738's 13–14. WEB 14 (*I answered,*) is the start of 1738's 15 (*At ego:*) → 15, and WEB 15 → 15. WEB 17
  holds 1738's 17–18. WEB 18 (*when I was preparing … no one spoke against me*) → 19, WEB 19 (*for no one existed. But now …
  corrupted*) → 20, WEB 20 (*So I considered my world*) → 21, and WEB 21 (*I saw and spared them*) is inside 21 → 21. WEB 22–47
  match.
- **10** (60 against 59): WEB 59 holds 1738's 59 and 60 (*… So I slept that night and another* = *Itaque ego noctem illam …*). No
  row is needed. 1738's 60 has no WEB verse of its own.
- **11**: WEB 13 holds 1738's 13–14 (*The next wing rose up and reigned …*). WEB 14 (*its end came also … like the first*) → 15,
  WEB 15 (*a voice came to it*) → 16, and WEB 16 (*Listen …*) is inside 16 → 16. At 29/30 and 40/41, WEB 30 and 41 begin inside
  1738's 30 and 41, so they stay where they are.
- **14**: WEB 14 → 14, and WEB 15 (*lay aside the thoughts … hurry to escape from these times*) is inside 1738's 14 → 14. WEB 16
  → 15 (*Nam quæ iam contigisse mala*). WEB 17 → 16: 1738's 16 opens *fient:*, WEB 16's last word. WEB 18 → 17: 1738's 17 opens
  *accident mala:*, a few words. WEB 19 (*Then I answered … Let me speak*) → 18 (*At ego respondens*). WEB 20 holds 1738's 19
  and 20 → 19. 21–45 match. WEB 45 holds 1738's 45–46, WEB 46 (*keep the last seventy*) → 47, WEB 47 → 48, and WEB 48 (*I did
  so* = *Atque ego ita feci*) → 48 with no row.
- **15**: WEB 60 holds 1738's 60–61. WEB 61 (*cast down by them as stubble*) → 62 (*Et tu diruta eris illis pro stipula*), and
  WEB 62 → 62. Two calls kept by the "few opening words" part of the rule, because in each the opening clause is shorter than the
  rest: **WEB 8** (*I will hold my peace no more concerning their wickedness which they profanely commit* is 1738's 7, *iam non
  conniuebo … quæ irreligiose perpetrant*, while the rest is his 8) → 8; and **WEB 37** (*There will be fearfulness and great
  trembling upon earth* is the end of his 36, *multusque sit in orbe timor atque tremor*, while the rest is his 37, *horrentibus,
  qui supplicium illud videbunt*) → 37. Both keep every 1738 verse filled. At 43/44 and 53/54 the openings are a few words, so
  they stay where they are.
- **16** (78 against 78, offset in the middle): 1–18 match, but WEB 18 also holds 1738's 19 (*in quibus malis quid faciam …* = *What
  will they do when the calamities come?*). WEB 19–77 → 20–78, checked verse by verse: WEB 21 → 22 (*Tum quum erit tanta
  annonæ vilitas*); WEB 22 → 23, inside it after *arma, fames, et ingens perturbatio*; WEB 23 → 24; WEB 24 → 25, inside it;
  WEB 26 → 27 and 27 → 28, where 1738's 28 opens with WEB 26's last clause; WEB 37 → 38 (*qui dicit instare mala*); WEB 47 → 48
  (*Tum qui rapina negotiantur*); WEB 62 → 63 (*et omnipotentis Dei adflatum*); WEB 76 → 77 (*et eorum, qui mandata …*). WEB 78
  (*It is shut off and given up to be consumed by fire*) is the end of 1738's 78 → 78, with no row.

## Crossings and unaligned verses

- **Crossings: none.** The resolved ids run monotonic.
- **Left out (`-`)**: the WEB's 7:36–105 (70 verses), the passage found in 1875. No other WEB verse is dropped.
- **1738 verses with no WEB verse of their own** (their text is in the WEB verse mapped to the verse before): 3:34, 9:14, 9:18,
  10:60, 11:14, 14:20, 14:46, 15:61, 16:19. Every one except 3:34 is forced, because the WEB verse holding it begins in the 1738
  verse before. For 3:34, see chapter 3 above.
- **1738's 8:3–4** do not exist (the margin skips them). Their content, the WEB's 8:3–4, is in 1738's 8:2.

## Check

I ran a scratch script through `parallel.aligned("web", "2Esd")`. It found 875 WEB verses resolved and 70 dropped (7:36–105, the
chapter's one gap). Every resolved id exists in `text/orig/2ES.usfm`. 863 of the 872 1738 verses get text, and the nine listed
above do not. The ids are monotonic, with no crossing. `aligned("web", "Bel")` and `("web", "Bar")` are unchanged (39 and 131).
The test suite passes (246 tests).

## For the notes search

These are places I noticed while reading the verses side by side. It is not a full collation.

- **The missing passage**: the WEB's 7:36–105 (the intermediate state, the seven ways, and *no one will pray for another on the day
  of judgment*) is not in Castellio. This matches the Latin printed before Bensly's 1875 discovery: the leaf had been cut from the
  Latin manuscripts.
- **14:44, the number of books**: Castellio *libri quatuor et ducenti* (204), the WEB *ninety-four*. This is worth a note.
- **12:32**: Castellio *hic est ventus* (the Latin's *ventus*), the WEB *this is the anointed one*, plus its bracketed *of days, who
  will spring up out of the seed of David* (not in Castellio).
- **13:3**: the WEB's bracketed *this wind caused to come up from the midst of the sea something like the appearance of a man* (from
  the Syriac) is not in Castellio, who has *conualescentem illum hominem cum copiis cælestibus*.
- **3:14**: Castellio lacks the WEB's *the end of the times secretly by night*. He has only *vt ei soli tuam ostenderes voluntatem*.
- **14:13**: Castellio lacks the WEB's *and instruct those of them who are wise*.
- **14:18**: the WEB's *the eagle which you saw in vision*, against Castellio's *quod tu per visum vidisti* (no eagle).
- **14:42–43**: the WEB's *in characters which they didn't know, and they sat forty days … at night they ate bread* against Castellio's
  *dictatas lymphationes nocturnas, quas nesciebant … Sumebant autem cibum noctu*. The WEB reads differently.
- **6:29**: the WEB's *the place I stood on rocked back and forth* against Castellio's *ego paullatim intuebar in eum, ante quem stabam*.
- **1:38**: Castellio *frater*, the WEB *father*.
- **2:20**: Castellio prints *pupillo patrocinare* twice (as printed, kept in `text/orig/`).
- **7:28–29**: both have *filius meus Iesus* / *Christus*.
