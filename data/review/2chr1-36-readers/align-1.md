# 2 Chronicles 1–9: aligner 1's report (2026-11-26)

Rows in `data/versification/2Chr.draft.edits.tsv` (created with its header; rows 2–47), all `approved`, in book
order, notes in 2 Kings' style.

## Edits by op (46)

| op | count |
|---|---|
| split | 22 (one `+split` follow-on: 6:29) |
| merge | 23 |
| chapter | 1 (10:2) |
| opens | 0 |
| absent | 0 |
| range | 0 |

Per chapter: ch. 1 – 0; ch. 2 – 6 (2:5/6, 2:8/9, 2:13/14); ch. 3 – 0; ch. 4 – 4 (4:20–22); ch. 5 – 6 (5:5/6, 5:9/10,
5:13/14); ch. 6 – 16 (6:12/13, 6:22/23, 6:26/27, 6:28–30, 6:32/33, 6:34–41); ch. 7 – 4 (7:1/2, 7:11/12); ch. 8 – 4
(8:3/4, 8:16/17); ch. 9 – 4 (9:3/4, 9:5/6), and the 9/10 chapter break (`chapter` at 10:2 with the `merge` of 10:2's
emptied marker, as 2 Kgs 16:2): 1738's 10:1 *Defuncto vita Solomoni … successit in regnum Roboamus ejus filius.* ends
ch. 9 as the KJV's 9:31.

## Tests

`python -m pipeline versify 2Chr --draft --to <copy>` on scratch copies of `text/draft/2CH.usfm` and
`text/orig/draft/2CH.usfm`: both "46 edits, 46 boundaries moved, 23 verses renumbered", same words; the only problems
are 2Chr 10 (18 vs 19: 1738's 10:2, now 10:1, still holds KJV 10:1–2), 18, 19, 21, 25, 26, 27, 33 and 35, outside this
range. Chapters 1–9 now have the KJV's counts (17, 18, 17, 22, 14, 42, 22, 18, 31), the two copies have the same
number of words in every verse of 1–9, and the new ch. 10 opens with `\p` before *Is quum Sichemam*. I then read 1–9
of the renumbered draft against the KJV verse by verse.

## Judgment calls

- **6:34–41** (reader 02's finding, checked): the KJV's 35 *exaudito de caelis eorum preces … caussam agito.* is split
  from 1738's 34; 1738's 35 and 36 become 36 and 37; 37's *suum peccatum, culpam scelusque confitentes,* (KJV 37b
  'saying, We have sinned') joins 36, and the KJV's 38 begins at *atque ad te tota mente*; 38 and 39 become 39 and 40;
  40 *Age jam* and 41 *induant* are merged as the KJV's 41.
- **"Then hear thou" moved to the verse it opens**: 6:23 *exaudito tu de caelis,*, 6:27 *audito de caelis,*, 6:30
  *audito de tuo caelesti domicilio atque sede,*, 6:33 *audito de caelo, tuae sedis domicilio,*, 6:35 (above); 1738
  ends the condition's verse with them.
- **Lead-in clauses moved back to the verse they report** (as 2 Kgs): 5:5 *quibus sacerdotibus Levitis ea
  gestantibus,* (KJV 5 'these did the priests and the Levites bring up'), 5:9 *Atque ibi adhuc est arca:* (KJV 9 'And
  there it is unto this day'), 5:13 *tanta nubes aedem Jovae replevit,* and 7:1 *tantusque Jovae splendor templum
  replevit,* (the KJV's verse ends with the cloud or glory filling the house; its next verse begins at the result
  clause *ut prae ea / ut prae eo splendore*), 6:28 *denique quaecumque clades aut morbus erit:*, 8:16 *Perfecto Jovae
  templo,* (KJV 16 'So the house of the LORD was perfected').
- **Splits inside a sentence where the KJV verse's words stand clear**: 2:6 at the question *ad cujus construendum
  templum quis virium satis habeat?*; 2:9 at the purpose clause *ut ita ingens mihi paretur copia lignorum.*; 2:14 at
  *dania matre natum, patre tyrio,* (KJV 13 ends with *Hiramum Abium*, 'of Huram my father's'); 4:21 at *liliis et
  lucernis* and 4:22 at *nec non et musicis instrumentis*; 6:13 at *adstans apud lavacrum aeneum* (the scaffold); 7:12
  at the main clause *adparuit ei Jova noctu*; 8:4 at *et Palmiram in desertis aedificavit*; 9:4 at *et ejus mensae
  victum*; 9:6 at the result clause *ut, quum hominum sermonibus non ante crederem*.
- **Speech introductions at a verse's end left where Castellio puts them**: 6:3 *inquit:* (KJV 4 'And he said'), 6:13
  *sic locutus est:* (KJV 14 'And said'), 9:4 *sic regem adloquitur:* (KJV 5 'And she said to the king').
- **Left as Castellio divides**:
  - 3:11–12: KJV 11 gives the first cherub's two wings and KJV 12 the second's; Castellio regroups them, 11 *quarum
    alarum utriusque cherubi una hinc, altera hinc templi parietem attingebat:* (both outer wings) and 12 *alterae
    inter se cohaerebant.* (both inner wings), so the KJV's boundary has no place in his words (reader 01's doubt).
  - 6:1–2: *ego tibi Jova,* (the subject of KJV 2's 'But I have built') is fronted into 1 before KJV 1's relative
    clause *qui tenebras inhabitare statuisti,*; 2 begins at the object *commorandi domicilium*, KJV 2's 'an house of
    habitation', as reader 02 placed it.
  - 6:12: *passis in caelum manibus* (KJV 12 'spread forth his hands' and 13 'spread forth his hands toward heaven')
    is given once, in 12.
- **Readers' doubts resolved without a move**: 1:6 (placed by sequence), 2:18 *fecit ex eorum* (not *Quumque*: the
  *quum* clause is KJV 17's 'and they were found …'), 3:6, 3:7, 8:8 *id est, ex illorum posteris* and 9:18 *cujus solii*
  are the KJV's starts.
- No `absent`, no `opens`, no `range`. For aligner 2: 1738's 10:2 is now 10:1 and its id for a split is
  `2Chr.10.2+chapter`; it still holds KJV 10:2 from *Jeroboamus Nabati filius*.
