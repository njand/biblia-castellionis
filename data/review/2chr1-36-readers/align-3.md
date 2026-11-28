# 2 Chronicles 19–27: aligner 3's report (2026-11-26)

Rows in `data/versification/2Chr.draft.edits.tsv` (rows 108–146, after aligners 1 and 2's 106), all `approved`, in
book order, notes in 2 Kings' style.

## Edits by op (39)

| op | count |
|---|---|
| split | 15 |
| merge | 20 |
| chapter | 4 (23:1, 25:1, 27:1, 28:1) |
| opens | 0 |
| absent | 0 |
| range | 0 |

Per chapter: ch. 19 – 2 (19:2, 19:12); ch. 20 – 2 (20:25/26); ch. 21 – 6 (21:10/11, 21:18/19, 21:20–22); ch. 22 – 9
(22:1/2, 22:3/4, 22:5–6, 22:7–8, 22:8/9, 22:9/10) and the 22/23 break (`chapter` at 23:1); ch. 23 – 6 (23:3–4, 23:4–6,
23:19/20); ch. 24 – 6 (24:5/6, 24:17/18, 24:21/22) and the 24/25 break (`chapter` at 25:1, with a `merge` at 25:1);
ch. 25 – 3 (25:10–12, 25:27/28); the 26/27 break (`chapter` at 27:1) and the 27/28 break (`chapter` at 28:1, mine
since it closes ch. 27).

Addressing: 1738's ch. 19 ids are unchanged after aligner 2's `opens` at 18:37 (1738's 19:1 is now 19:2, and the
merges are at `2Chr.19.2` and `2Chr.19.12`). The `chapter` at 25:1 leaves *Ei successit in regno filius ejus
Amasias,* under the marker `2Chr.25.1` at ch. 24's end; the `merge 2Chr.25.1` after it joins that clause to 24:27.
**For aligner 4**: 1738's 28:1 after the break (*anno aetatis suae vicesimo, regnavit Hierosolymis annos sexdecim:*,
now 28:1) is `2Chr.28.1+chapter`; ch. 28 still has 1738's 27 verses (1738's 28:2 *nec Jovae … paruit:* is KJV 1b).

## Tests

`python -m pipeline versify 2Chr --draft --to <copy>` on scratch copies of `text/draft/2CH.usfm` and
`text/orig/draft/2CH.usfm`: both "145 edits, 144 boundaries moved, 40 verses renumbered", same words; the only problems
left are 2Chr 33 and 35, outside this range. Chapters 19–27 now have the KJV's counts (11, 37, 20, 12, 21, 27, 28, 23,
9); the two copies have the same verse ids and the same number of words in every verse of 19–28. Ch. 23 opens with
`\p` (22:12 ends *occultus fuit:*, a colon, which `relay_paragraphs` treats as a stop), ch. 27 and 28 with `\nb`. **Ch.
25 opens with `\p` though the sentence runs on** (*Ei successit in regno filius ejus Amasias, ‖ anno aetatis suae
vicesimo quinto*): `relay_paragraphs` looks only at the text on 24:27's `\v` line, and the merged clause stands on a
line of its own after it; `\nb` is wanted there (not fixed: outside my files). I then read 19–27 and 28:1 of the
renumbered draft against the KJV verse by verse.

## Judgment calls

- **Chapter breaks at the age formula** (as 2 Kgs 12:1, 21:1, 22:1): 1738's 23:1, 27:1 and 28:1 open with the clause
  that ends the KJV's chapter before (*Postquam is apud eos sex annos in fano … occultus fuit:* = KJV 22:12; *Ozia vita
  defuncto … successit in regnum Jothamus ejus filius,* = KJV 26:23; *Jothamo … sepulto: successit in regnum Achazus
  ejus filius,* = KJV 27:9), each left as a verse of its own; the KJV's next chapter begins at *anno septimo Jojada*,
  *anno aetatis suae vicesimo quinto:* and *anno aetatis suae vicesimo,*.
- **24:27 / 25:1, not flagged by the readers** (reader 08 took 1738's 25:1 as the KJV's): KJV 24:27 ends 'And Amaziah
  his son reigned in his stead', 1738's 25:1 opens *Ei successit in regno filius ejus Amasias,* and goes on *anno
  aetatis suae vicesimo quinto* (KJV 25:1 'Amaziah was twenty and five years old'). The break moves to the age
  clause and the succession clause joins 24:27 (`chapter` + `merge`), so both chapters keep their counts.
- **22:1–2 likewise**: 1738's 22:2 *Igitur Judaeae regnum adeptus est Ochozias Jorami filius,* is KJV 22:1's end 'So
  Ahaziah … reigned'; split at *anno aetatis suae quadragesimo secundo* (KJV 2), as 2 Kgs 23:31 (reader 07 took 1738's
  1–2 as the KJV's).
- **22:5/6, left as Castellio divides**: KJV 5 ends 'and the Syrians smote Joram', which is the participle *vulneratus a
  Syris* inside the clause that is KJV 6 (*Ubi quum vulneratus a Syris Joramus Achabi filius Jezrael revertisset ad
  sananda vulnera*); the words do not stand clear, so 1738's 4 is KJV 5 and its 5–6 are KJV 6.
- **Splits at the main verb, the subject in the verse before**: 22:9 *conquisivit Ochoziam:* (KJV 9 'And he sought
  Ahaziah'; *Jehus, dum … peremisset;* is KJV 8), as aligner 2's 10:3; 22:4 *Jovam Achabicorum exemplo offendit*
  (KJV 4 'Wherefore he did evil', after *Hic quoque Achabi stirpem imitatus, (quippe matre …)*).
- **Splits inside a sentence where the KJV verse's words stand clear**: 21:11 at *sed etiam factis in Judaeae montibus
  sacellis* (one *non solum … sed etiam* clause for KJV 10b–11, as 17:4); 21:19 at the result clause *ut, continuatis
  diebus, peracto biennnii spatio* (KJV 19 'in process of time, after the end of two years'); 23:5 at *tertia erit ad
  regiam*; 23:20 at *advocatis centurionibus nobilibusque* (KJV 20 'And he took the captains of hundreds'); 24:22 at
  the ablative absolute *rege sane immemore beneficiorum* (KJV 22 'Thus Joash the king remembered not the kindness');
  25:12 at *et Judaei decem captivorum millia*; 25:28 at *equisque reportatus* (KJV 28 'And they brought him upon
  horses').
- **Lead-in clauses moved back to the verse they report** (as aligners 1 and 2): 20:26 *consumtisque in ea praedatione
  tribus diebus, (tanta erat praedae copia,)* (KJV 25b); 21:11 *Atque eo quidem tempore etiam Lebna … reliquerat,* (KJV
  10b); 22:11 *Quum autem in Ochoziae familia non esset, qui regnum vendicaret:* (KJV 9c); 23:6 *reliquum omne vulgus
  erit in atriis templi Jovae.* (KJV 5b); 24:6 *Sed quum non properassent Levitae:* (KJV 5b 'Howbeit the Levites
  hastened it not'; not flagged by reader 08); 24:18 *obsecuto illis rege,* (KJV 17b).
- **Introductions to a speech at a verse's end left where Castellio puts them** (as 6:13, 17:13, 18:18): 19:5 *quibus
  ita praecepit:* (KJV 6 'And said to the judges'), 19:8 *quibus praecepit in hunc modum:* (KJV 9 'And he charged
  them, saying'), 20:5 *ita locutus est:*, 20:14 *sic effatur:*, 23:3 *Jojada sic loquitur:* (with KJV 3a), 26:17 *eum
  adstantes ita monuerunt:* (KJV 18 'And they withstood Uzziah the king, and said unto him': the main verb, its subject
  in 17).
- **Readers' merges confirmed**: 19:2, 19:12 (reader 06); 21:19, 21:21, 21:22, 22:6, 22:8, 22:10, 23:4 (reader 07);
  23:20, 24:22, 25:11 (reader 08). Reader 07's 20:3 *territus* (margin *3* a line higher) is the KJV's start ('And
  Jehoshaphat feared'); reader 08's doubts at 24:16 and 24:18 and the displaced numerals at 25:16, 18, 19 need no
  edit (each 1738 verse there says what its KJV verse says).
- No `absent`, no `range`, no `opens`.
- Seen in passing (not a versification matter): 27:8 *Anno aetatis suae decimo quinto regnare ingressus* where 27:1
  has *vicesimo quinto* (KJV and Hebrew 25 in both); a candidate for `pipeline notes` or a check on the page.
