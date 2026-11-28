# 2 Chronicles 28–36: aligner 4's report (2026-11-26)

Rows in `data/versification/2Chr.draft.edits.tsv` (rows 147–245, after aligners 1–3's 145), all `approved`, in book
order, notes in 2 Kings' style.

## Edits by op (99)

| op | count |
|---|---|
| split | 44 |
| merge | 54 |
| chapter | 1 (29:2) |
| opens | 0 |
| absent | 0 |
| range | 0 |

Per chapter: ch. 28 – 11 (28:1/2, 28:2–4, 28:6/7, 28:10/11, 28:16/17, 28:18–20, 28:23/24); the 28/29 break (`chapter` at
29:2, with a `merge` at 29:2); ch. 29 – 18 (29:1, 29:2–3, 29:4–5, 29:13/14, 29:17–19, 29:23/24, 29:26/27, 29:30–32,
29:35/36); ch. 30 – 4 (30:4/5, 30:5/6, 30:18/19); ch. 31 – 6 (31:9/10, 31:11/12, 31:16/17); ch. 32 – 8 (32:3/4, 32:5/6,
32:9/10, 32:12/13); ch. 33 – 20 (33:12/13 and the prayer's 14 merges, 33:14/15, 33:20/21, 33:22/23, 33:24/25); ch.
34 – 10 (34:9/10, 34:14/15, 34:19/20, 34:21, 34:23, 34:26/27, 34:28/29); ch. 35 – 5 (35:3/4, 35:5/6, 35:26/27); ch. 36 –
14 (36:1–4, 36:8–10, 36:16–18).

Addressing: 1738's 28:1 after aligner 3's break is `2Chr.28.1+chapter` (its *anno aetatis suae vicesimo, regnavit
Hierosolymis annos sexdecim:*), and `merge 2Chr.28.2` joins *nec Jovae … paruit:* to it. 28:20 is split twice
(`2Chr.28.20`, then `2Chr.28.20+split`). The `chapter` at 29:2 leaves *successit in regnum Ezechias ejus filius,* under
the marker `2Chr.29.2` at ch. 28's end, and `merge 2Chr.29.2` after it joins that clause to 1738's 29:1, as aligner 3's
25:1; 1738's 29:3 then joins `2Chr.29.2+chapter`. Every split comes before the merge of the same id (a merged marker
can no longer be found).

## Tests

`python -m pipeline versify 2Chr --draft --to <copy>` on scratch copies of `text/draft/2CH.usfm` and
`text/orig/draft/2CH.usfm`: both "244 edits, 243 boundaries moved, 76 verses renumbered; checks passed (same words,
KJV verse counts)". **The whole book passes**: every chapter of 1–36 has the KJV's count; chapters 28–36 now have 27,
36, 27, 21, 33, 25, 33, 27, 23. The two copies have the same verse ids throughout and the same number of words in every
verse of 27–36. Ch. 28 and 29 open with `\nb` (mid-sentence breaks), 30–36 with `\p`. I then read 28–36 of the
renumbered draft against the KJV verse by verse.

## The Prayer of Manasses (ch. 33)

As ALIGN.md says: KJV 33:13 'And prayed unto him' begins at *et eum supplicavit in hunc modum: L.* (split inside
1738's 12, whose *In ea angustia … multum submisit,* is KJV 12), and 1738's 13–25 (the prayer) and 26 (*Itaque pacatus
est ei Jova … Jovam esse Deum.* = KJV 13b) are merged into it. So KJV 33:13 holds the lead-in, the whole prayer from
*L.* to *Amen. H.*, and 1738's 26. 1738's 27–35 are KJV 14–25 with one merge and four splits (below). Where each of the
prayer's verses began in 1738 (draft | printed), for phase 2:

| 1738 | draft | printed |
|---|---|---|
| 33:13 | *Domine omnipotens Deus majorum nostrorum* | *Domine omnipotens Deus maiorum nostrorum* |
| 33:14 | *qui caelum terramque fecisti* | *qui cælum terramque fecisti* |
| 33:15 | *cujus gloriae majestas* | *cuius gloriæ maiestas* |
| 33:16 | *quippe qui dominus sis* | *quippe qui dominus sis* |
| 33:17 | *tu quidem Domine, pro tua* | *tu quidem Domine, pro tua* |
| 33:18 | *Atqui, o Domine justorum Deus* | *Atqui, o Domine iustorum Deus* |
| 33:19 | *qui quoniam arenae maris* | *qui quoniam arenæ maris* |
| 33:20 | *adeo iram tuam incendi* | *adeo iram tuam incendi* |
| 33:21 | *Quamobrem flexis animi genibus* | *Quamobrem flexis animi genibus* |
| 33:22 | *Peccavi, Domine, peccavi* | *Peccaui, Domine, peccaui* |
| 33:23 | *Te supplex oro, Domine* | *Te supplex oro, Domine* |
| 33:24 | *sed qui Deus es, Deus, inquam* | *sed qui Deus es, Deus, inquam* |
| 33:25 | *Ego te per omnem vitam meam laudabo* (ends *gloria praeditum sempiterna. Amen. H.*) | *Ego te per omnem vitam meam laudabo* (ends *gloria præditum sempiterna. Amen. H.*) |
| 33:26 (KJV 13b) | *Itaque pacatus est ei Jova* | *Itaque pacatus est ei Ioua* |

The draft has `\p` before 1738's 33:21 (*Quamobrem flexis*), as the printed text does; it now stands inside KJV 33:13.

## Judgment calls

- **Chapter break at the age formula** (as aligner 3's 25:1, 27:1, 28:1): KJV 28:27 'And Ahaz slept with his fathers …
  and Hezekiah his son reigned in his stead' is 1738's 29:1 *Achazo vita defuncto, … illatus est,)* and the clause that
  opens 29:2, *successit in regnum Ezechias ejus filius,*; KJV 29:1 begins at *annum aetatis agens vicesimum quintum:*
  (`chapter` + `merge` at 29:2). The same cut, without a chapter break, at 33:21 (*anno aetatis suae vicesimo
  secundo*, after *successit in regnum filius ejus Amon,*), 36:2 (*annum aetatis agens vicesimum tertium:*, which 1738
  keeps in 36:1) and 36:9 (*annum aetatis agens octavum.*: *Ei successit in regnum Joachin ejus filius,* joins KJV 8,
  as 25:1; not flagged by reader 13).
- **Splits inside a sentence where the KJV verse's words stand clear**: 28:3 at *sed etiam in valle* (one *non solum
  … sed etiam* clause for KJV 2–3, as 21:11); 30:5 at the infinitive's clause *statuere, ut per omnes … ediceretur*
  (subject of *visum est*, KJV 5 'So they established a decree'; reader 10: 1738's 4 = KJV 4–5); 30:19 at the relative
  clause *qui mentes suas* (KJV 19 'That prepareth his heart'); 35:4 at the participle's phrase *et in familias per
  classes … distributi,* (KJV 4 'And prepare yourselves by the houses of your fathers'); 35:6 at *et pascha
  immolarent,*; 35:27 at *tum de ejus gestis, a primis ad ultima* (one *De … tum de* sentence, as 21:11); 29:14 at *ex
  Hemanensibus*; 29:32 at *quarum solidarum hostiarum … numerus*; 32:6 at *belli duces copiis praeficit,*; 32:10 at
  *ita dicit Senacheribus*; 32:13 at *An nescitis*; 31:17 at *videlicet sacerdotibus*; 33:15 at *deos peregrinos*; 33:23
  at *neque se Jovae submisit*; 33:25 at *quos omnes conjuratores*; 36:18 at *omnia fani*.
- **31:11/12, the participle goes with its clause**: KJV 11 ends 'and they prepared them', which is *composita* inside
  the relative clause that is KJV 12 (*in quae composita honorarium, et decumae, et consecrata fideliter illata
  sunt,*); split at *in quae composita*, so the participle stands in KJV 12, as 22:6's *vulneratus a Syris* (1738's
  margin *12* stands at *curatore*, reader 11).
- **34:10/11, left as Castellio divides**: KJV 11 'Even to the artificers and builders gave they it' begins with *in
  fabros et structores:*, the last words of 1738's 10 (*quam porro operis curatores … impenderent ad farciendum
  reficiendumque templum in fabros et structores:*): a prepositional phrase inside KJV 10's clause, which does not
  stand clear; 1738's 11 *ad comparanda saxa quadrata* is the KJV's 11.
- **Splits at the main verb, the subject or its participle in the verse before** (as 22:9): 29:24 *mactant sacerdotes,*
  (KJV 24 'And the priests killed them'); 31:10 *respondit Azarias* (after *Interrogantique Ezechiae … de acervis,*);
  34:15 *indicavit Saphani scribae* (after *nactus Helcias pontifex librum …*); 34:20 *imperavit Helciae* (after *Rex
  audita legis oratione, scissa veste*, KJV 19 'he rent his clothes'); 36:3 *abdicavit eum Aegypti rex*; 36:4 *regem
  creavit*; 36:10 *ineunte vere misit rex Nabuchodonosor*; 36:17 *immisit eis Chaldaeorum regem*; 29:3 *atque anno
  regni sui primo* (after *Paruit autem Jovae, Davidem conditorem suum imitatus,*).
- **Lead-in clauses moved back to the verse they report** (as aligners 1–3): 28:18 *ibique consederant,* (KJV 18 'and
  they dwelt there'), whose verse goes on at the ablative absolute *perdomante Judaeos Jova* (KJV 19) and then *Itaque
  ad eum profectus Teglathphalnasar* (KJV 20); 29:17 *Atque ita lustrato … absoluto opere,*; 29:18 *aram victimariam et
  mensam ordinariam, cum earum omni instrumento,*; 29:30 *Quumque illi laeti laudassent, et suppliciter adorassent:*;
  29:35 *Ita, constituta templi Jovae operatione,*; 30:18 *bonum illum Jovam fore propitium omnibus,*; 32:3 *Itaque
  adjuvantibus illis,* (KJV 3 'and they did help him'; not flagged by reader 11); 33:14 *eumque murum fecit altissimum.
  Item militiae duces … disposuit:*; 34:9 *Hierosolymam reverterunt,* (KJV 9 'and they returned to Jerusalem', the main
  verb of 1738's 9); 34:26 *sic dicit Jova, Deus Israelitarum: quod ad ea pertinet, quae audivisti,* and 34:28 *Haec
  res postquam relata regi est:* (neither flagged by reader 12); 35:3 *jamque Jovae Deo suo et ejus Israelitis
  inservirent,*; 36:16 *donec tandem concitus in suos Jova ira irremediabili,*; 36:17 *omnibusque in ejus potestatem
  traditis,*.
- **Introductions to a speech at a verse's end left where Castellio puts them** (as 19:5): 28:9 *eos hujusmodi verbis
  excepit:*, 28:12 *eis ita dixerunt:* (KJV 13 'And said unto them'), 29:4 *sic adlocutus est:* (KJV 5 'And said unto
  them'), 32:6 *comiter adloquitur in hunc modum:*, 32:9 *qui ita dicerent:*.
- **Readers corrected**: reader 12 took 1738's 34:21 on as the KJV's, but 1738's 22 is only *Quibus illa sic retulit.*
  (KJV 23 'And she answered them'), so 1738's 22–23 are KJV 23 (merge at 34:23) and 1738's 21 is KJV 22; with the split
  at 34:15 and the merge at 34:20 the chapter keeps 33. Readers' placements confirmed: reader 09's ch. 28 mapping
  (20's start, which it left uncertain, is KJV 18b); reader 10's 29:14, 29:18, 29:19, 29:24, 29:27, 29:31, 29:32, 29:36,
  30:4–6, 30:19; reader 11's 31:10, 31:12, 31:17, 32:6, 32:10, 32:13 and the prayer's numbering; reader 12's 33:28
  (uncertain), 34:10 (uncertain), 34:15–20, 35:6 (uncertain); reader 13's 35:26 and 36:2–4. Reader 10's 31:2–3 and
  30:2–5 (placed by 1750) need no edit beyond 30:4/5: each verse says what its KJV verse says.
- **34:6/7, no edit**: 1738's 6 is the place phrase (*In Manassensium quoque … circumquaque locis,*) of 7's *aras et
  lucos evertit*; it says what KJV 6 says ('And so did he in the cities of Manasseh …'), so the division stands.
- No `absent`, no `range`, no `opens`.
- Seen in passing (not a versification matter): 36:11 *Sedecias anno aetatis suae undecimo* (printed *vndecimo*) where
  the KJV has 'one and twenty' and the Vulgate *Viginti et unius*: a candidate for `pipeline notes` or a check on the
  page. The draft's 33:24 has *pœnitet* with œ (the printed text's spelling), where the draft writes *poeniteat* at
  33:17. The doubled *meis tot peccatis et vitiis* in 33:19 is reader 11's, already noted.
