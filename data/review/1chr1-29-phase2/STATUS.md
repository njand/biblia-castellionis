# 1 Chronicles phase 2: where it stands

Begun 2026-11-25 on Nathan's "Start phase 2", after the printed text was approved for now
(`../1chr1-29-transcription.md`).

Done:
- `../1chr1-29-draft-fixes.md` §1–2 (six slips, an accent, the draft's *adivv-* twice, two capitals) applied to
  `text/draft/1CH.usfm`.
- `python -m pipeline propose 1Chr 1-29` → `../1chr1-29-ch01.md` … `-ch29.md` and `text/draft/1CH.preview.usfm`
  (before any reader's calls; 0 quotation marks).
- `python -m pipeline notes 1Chr` → `../1chr-notes-candidates.md` (81 numerals, 50 BSB version notes, 7 short verses;
  its one mark, 18:8, a false hit from 2 Sam 8:8's raw OCR).
- Briefs: `BRIEF.md` (verse readers, names reader), `NOTES.md` (notes readers), `PROOF.md` (proofreaders); `merge.py`
  (2 Kings', for r1–r10).

Readers, one at a time (the quota checked before each; Nathan's pacing rule):

| id | chapters | state |
|---|---|---|
| r1 | 1–2 | done: 10 layout, 154 forms; draft fix 2:16 *Sarvia* (§3); paragraphs 2:25, 2:42 added; capitals *Mōabīticō*, *Idūmæī*, *Jāīriōs*, *Ægyptium*; ~35 names on the Hebrew alone (2 Kings call 4); asks: *Esron*/*Hesron* 2:9, *Jābēnsium* 2:55 (Jabez, not Jabesh), *Zamrām*, *Rohōbōthis*, *Metabeēl*, *Hemāthem* vs Genesis; 1:29 *Nabajothus*, 1:40 *Aja* (Genesis *Nabaiothus*, *Aiam*) |
| r2 | 3–5 | done: 6 layout, 171 forms; draft fix 3:1 *Jezraelitide* (§3.2); 3:6–8 one list of nine sons (as 2 Sam 5:14–16); ¶ 4:39, 5:18; *Manassēnsis* capitalized; **the preview's œ step joins *Eliōēnais*, *Jōēlis*** (rows override; the rule needs a guard for names); asks: *-jās*/*-jas* names one form?, 5:19 *Jetūræōs* vs Gen 25:15 *Jetur*, 3:18 *Jercemias* (2:41 *Iecamias*: misprint?), 5:14 *Jādōæ*, 4:2 *Jahadum*, 3:2 *Talmais* vs 2 Sam 3:3 *Thomais* |
| r3 | 6 | launched 2026-11-25 at 91%, ~10 min before the reset (Nathan: use the rest of the window); resumed after r4: done, 20 layout, 72 forms; no draft errors; 6:1 `\nb` → ¶; ¶ 6:16, inside 6:33 at *Hēmān cantor* (1738), 6:50, 6:66; 6:57 stop → comma (one list, as Josh 21:13–16); fifteen adjectives capitalized; *Zera*, *Saulus* (Kohathite), *Jōēlis* ×2; asks: 6:51 *Rahias* (6:6 *Zarajas*) and 6:21 *Jeahtrais* slips?, *Joramus* vs 1 Sam 1:1 *Jerōhāmī*, *Toæ*/*Thōhī*, *Bethsames*/*Bēthsemes*, *Hilen*/*Hōlōnem*, *Gaulanem*/*Gaulōn*, *Masal*/*Messāl*, *Jazam*/*Jāsa*; notes: 6:28 *Vasnis* ("the second" as a name), 6:57 *asyla* both towns |
| r4 | 7–9 | done (resumed after the reset): 8 layout, 227 forms; draft fixes §3.3–5 (*Somerum*, *eorumque cognati*, *Japhleth-*); ¶ 9:3, 9:14 (1738's indents), 9:28 (BSB); capitals *Thōlānārum*, *Mōabīticō*, *Ajālōnēnsium*, *Netōphātiōs*, *Lēvīticārum*; *Cīm* = Castellio's accusative of *Cis* (as *Zamrim*, *Semeim*; 1554 too); *Banaam* kept (1554); **the merge must keep a row's capital** (7:36 *Sōpha*); asks: ¶ at 9:39 to match 8:33?, *-jās* names, *Nōnem* vs *Nūnis*, *Salphādus*, *Gūnis*, *Jazīēl*, *Barīa*, *Suphimus/Huphimus*, *Bōchris* |
| 1554 locator | — | done (resumed after r3): `notes-1554-locate.md`; text canvases 221–239 (cols. 417–449; 224 = 226 doubled); annotations *IN LIBROS PARALIPOMENON* canvas 833 col. 362 – 834 col. 363, ten (2:18, 2:24, 2:54, 3:5, 3:22, 4:21, 11:12, 24:6, 25:1, 26:21–22); 1738's seven footnotes are 1554's lettered margins; 1554 has one more, 22:9 *à pace nomen habet*; *Cim*, *Banaam*, no *Gareb*, no *millia*, no mark at 18:8 (all Castellio's); `docs/editions.md` § 1 Chronicles in 1554 |
| r5 | 10–12 | done: 19 layout, 114 forms; draft fix 12:37 *Transjordaninis* (§3.6); quotes 11:19 (as 2 Sam 23:17), 12:17, 12:18; **poetry 12:18** (Amasai, four lines; `\q1` in the row as 2Kgs.layout.tsv); ¶ 11:15, 11:20, 11:26, 12:16, 12:38; 12:39–40 stay in 12:38's paragraph (as 2 Kgs 11:21); *valle gigantum* lowered (as 2 Sam 23:13); **the merge must keep *Īra*'s capital** (11:28, 11:40); œ step again (*Arōērēnsis*, *Jedīaēl*, *Jōezer*, *Jōēla*); asks: 12:18 poetry or prose?, rule *adpello → appello*?; names: the heroes as Castellio spells them vs 2 Sam 23 (*Melchisuam*, *Odollam*, *Capselensis* …), *Achōīta*/*Ahōhēnsis*, *Jōzābādus*/*Jōsābādus*, *Gadītīs*/*Gadīnī*, *Gedudā* |
| r6 | 13–16 | done: 44 layout, 94 forms; draft fix 13:5 *Cariathjarimo* (§3.7); 13:1 ¶ with lower-case *cōnsilium* (as 2 Kgs 12:1); quotes 13:2–3, 14:11 (as 2 Sam 5:20), 14:14–15, 15:12–13, 16:36b *Āmēn*; **psalm 16:8–36 poetry on the BSB's lines, all in “…”** (as 2 Sam 23:1), inner ‘…’ 16:22, 16:35, stanza breaks 16:23, 16:34, `\m` 16:36b; ¶ 13:8 → 13:9, 16:4 added, 15:29 and 16:7 out; 16:32 *intonet* lowered; œ again (*Jōēlem*, *Jōēlis*); asks: the whole psalm in quotation marks?, rule *adgrediendis → aggrediendis*?; names *Baalpharazimum*/*-sim-* 14:11, *Elīphālethus* 14:5 (Elpalet), *Secheniās*, *-jās* names, *Jejēl* |
| r7 | 17–20 | done: 15 layout, 40 forms; no draft errors; Nathan's oracle nested as 2 Sam 7 (LORD “…”, the messages ‘…’; 17:10 *mē Jōvam* inside, first person as the Hebrew); David's prayer “…” reopening at ¶ 17:20; Joab 19:12–13; ¶ 17:3, 17:20, 18:9, 19:6, 19:16 added, 17:16 → 17:15, 19:10 out; *Susā* 18:16 (not the city); rule gap *redemtorum* (17:21, the approved *-mpt-* family: add at the merge); doubts 19:6 *ex Syria Maacham*, 17:21 lower case after questions; names *Thōus*/*Thōis*, *Sōphacus*/*Sōbachus*, *Sobochæus*, *Saphaim*/*Saphum*, *Goliæ*/*Goliathus*, *Chūne* |
| r8 | 21–23 | done: 23 layout, 49 forms; draft fix 21:16 *in Hierosolymam* (§3.8; **the printed text has the same join: a proposal against text/orig for the summary**); Gad's message nests the LORD's (21:11–12), quotes 21:2–24 as 2 Sam 24; *X, “words,” inquit Y: words* with a comma (21:13, 21:24); David's charge 22:7–16 with the LORD's words ‘…’ 22:8–10; 22:18–19; 21:3 stop → ?; 22:6 stop → colon; ¶ 21:9, 21:28, 22:17, 23:4; *ærisque* (not *āeris*), *āra victimāria* nominative; rule gaps *adparatum*, *adplicate*, *adgredimini* (approved *ad-* family: add at the merge); asks: capitals after 21:17's questions (2 Sam 24:17 *Mē pete*)?, 21:3 question mark?, a break in 22:6–16 (228 words)?; names *Jaūs*, *Jesia*, *Ornan*, *Leedan* … |
| r9 | 24–26 | done: 8 layout, 145 forms; no draft errors (word-by-word against 1738); ¶ 24:5, 26:12, 26:29; 25:1 `\nb` → ¶; capitals *Lēvīticus*, *Lēvīticārumque*, *Trānsjordānīnōrum*; 26:3 comma → stop; **the preview made the lot ordinals ablative** (*quīntā* … : nominative with *sors*, 25 rows); œ/æ step again (*Nathanaēlis*, *Sūbāēl*, *Jedīaēl*, *Eliōēnais*); *Raphaēl* (Gaffiot); rule gaps *adscriberentur*, *septemtrio* (approved families: add at the merge); asks: break at 25:9 (248 words)?, 26:3 stop?; names *Jedias* (Jerijah, *d* for *r*), *Solomothus*/*Solomithus*, *Rahabias*/*Rohobias*, *Jeremothus*, *Isaari*, *Emmero*/*Immēris*, *Sebuel*/*Sabuel*, the *-ān-* adjectives one rule |
| r10 | 27–29 | done: 18 layout, 59 forms; no draft errors (word by word against 1738); 29:30 *omnī* (1738's circumflex marks the ablative); David 28:2–10 “…” reopening at ¶ 28:9, God's words 28:3, 28:6–7 reported (no ‘…’), 28:20 *(inquit …)* set off with commas as 1 Kgs 1:43, 29:1–5 and the prayer 29:10–19 “…”; ¶ 27:23, 28:9, 28:20, 29:6, 29:21 → 29:20; 1738's 28:12 indent not taken (mid-sentence); joining step again (*Jazeraēnsis*, *Ismaēlīta*), *Ephrāimō*; rule gap *adparatum* (28:2, as 22:5); asks: breaks at 29:16, 28:4, or 1738's 28:12?; names *Camūēlis*, *Jeremōthus* (Jerimoth vs Jeremoth), *Jemīnī*, the heroes as printed (*Jasobeamus*, *Banaas* …), *Asmothus*, *Arachius* |
| names N1 | 1–5 | done (the names reader split in three, N1 1–5, N2 6–12, N3 13–29; merge.py reads every `names*-forms.tsv`): 16 rows in `names1-forms.tsv`, `names1.md`; read 1554 for all of 1–5; six draft fixes proposed in `names1.md` where 1738 differs from 1554 (1:9 *Sabathacham*, 1:53 *Mabsar*, 4:2 *Lahadum*, 4:19 *Esthamoa*, 4:20 *Benzohethus*, 5:6 *Theglatphalnasare*; four rows wait on them; not yet copied into the draft fixes or applied); kept as 1554: *Esron*, *Jercemias*, *Talmais*, *Maredus*, *Jādōæ*; asks: *-jas* → *-ās* throughout?, Genesis *Nabaiothus*/*Aiam* vs *j*, Gen 10:18 *Hamathem*, *Jetur*/*Jetūræōs*, Num 13:13 *Michāēlis*; notes for N2/N3: *Michāēlis* 6:40, 27:18, *Eliāsībō* 24:12, *Jeūsum* 8:39 |
| names N2 | 6–12 | done 2026-11-27: 31 rows in `names2-forms.tsv`, `names2.md`; read 1554 for 6–12 (canvases 224–230); 13 draft fixes proposed where 1738 differs from 1554 (6:21 *Jeathrais*, 6:72 *Dabratham*, 6:73 *Anemam*, 6:79 *Mephaatham*, 7:35 *Jemnam*, 12:3 *Anathothenses*, 12:7 *Zabadias*; low priority 6:44, 7:32, 8:36, 11:36, 11:37, 12:7 *Gedula*); 11 rows wait on them; 8 merged rows to drop after the fixes, and 7 merged rows marking the vowel before *j* (*Merājōth-* …) to drop (the preview is right); *Sōmērum* 7:32, *Sōmēr* 7:34; Castellio's own kept (*Rahias*, *Joramus*, *Cim* …); 1738's changes toward the Hebrew kept (*Obadias* …); 12:29 *saulinæ domus* vs 1554 *Saulini generis*; asks: 11:37 *Hesro*?, 7:34 *Sōmēr*?, the low-priority fixes?; for N3: 27:18 *Michāēlis*, 26:2 *Sabadiās*, 27:32 *Hacmōnis*, 27:4 *Ahōhīta* |
| names N3 | 13–29 | done 2026-11-27: 16 rows in `names3-forms.tsv`, `names3.md`; read 1554 for 13–29 (canvases 230–239); five fixes proposed (14:5/7 *Eliphaletus*, 14:11 *Baalpharasimum*, 24:15 *Happiseso*; low: *Jeiel* ×5, 18:8 *Tebatha*); 1738's changes toward the Hebrew kept (*Achimelechus*, *Ithamarus*, *Saphatus* …); Castellio's own kept (*Thōus*, *Jedias*, *Solomothus* …); asks: the *-ān-* adjectives (Exod 6:24 *Cōranæ*), 15:8, 15:11 *Semaia*/*Semeia*, *Jeiel*/*Jejel*, *Tebatha*, 1738's corrections kept? |
| notes A | 1–12 | done: no notes proposed; near the bar, left out (Apply ready): 6:28 *Vasnis* (Joel missing, as the Hebrew; strongest), 2:24 *Calebus cum Ephrata* (Greek and Vulgate, his 1554 annotation says so), 11:40 *Gareb* (Castellio's omission); all numerals as the Hebrew; 1554's seven annotations on 1–12 read (canvases 833–834) and matched: rows 150 = 2:24, 212 = 2:54, 271 = 3:22; **4:21 has an annotation but no asterisk in 1738** (leaf 464 seen); 1554 marks no lemma (the asterisks are a later printing's); 1573's OCR has the annotations on the text canvases; *Ephrata*/*Ephratha* mixed in the preview (2:19, 2:24, 2:50) |
| notes B | 13–29 | done: one note proposed, **24:23** (Castellio follows the Vulgate's *filiusque ejus* and gives Hebron's four sons of 23:19 to Jahath; the Hebrew only lacks the father's name; his own 1554 margin *hic ueterem uersionem secutus sum*; the 2026-11-21 rule; closest call); left out near the bar (Apply ready): 20:3 *serrīs … excruciāvit* (as the settled 2 Sam 12:31), 22:9 *à pace nomen habet* (1554's gloss 1738 drops); the seven footnotes are Castellio's 1554 margins, none printed; nine asterisks mark ten annotations; 18:4 *millia* serves both numbers; **21:30 *Dei* dropped by 1738 alone** (1554, 1573, 1750 have it): draft fixes §6, for Nathan; layout for the proofreaders: 18:4 comma after *equitum* (1554), 25:3 comma after *quī*; editions.md: 1554's *genius* → *angelus* in 21, 17:27 *bene fortuna* → *felicita* |
| p1 | 1–6 | done: 13 forms rows, 0 layout; words all rules or fixes, no omission; every 1738 indent kept, no paragraph over 250 words; no œ/æ join left; rows: *Cenazī*, *Nahamī*, *domūs*, *līnāriæ*, *sēdēs*, *lectum* (bed), *Hagārēnīs* ×2, *-nepōte* ×3, *tribūs* ×2; rule gap *adpellantur* (6:65); asks: 1:48 *Rohōbōthis* abl. pl. short as the settled *Sochōthis* (Exod 13:20, Num 33:5–6)? |
| p2 | 7–12 | done: 12 forms rows, 0 layout; words all rules, fixes or rows; layout right (quotes 11:19, 12:17–18, poetry 12:18, paragraphs ≤ 219 words); rows: genitives *Baradī*, *Thahathī* ×2, *Barzaithī*, *Sesacī*, *Azmothī*; *Jōvā* 9:20 (*ūtor*), *patellāriæ*, 11:23 *Īdem* (the pronoun); **found that dropping r3's and r4's seven rows with a mark before *j* lost their other marks** (*Barajas*, *Merajothus* … unmarked): the drop undone; asks: *Galaadī*/*Galaādō* one stem?, 11:29's stop mid-list kept |
| p3 | 13–20 | done: 1 forms row (14:15 *prōdītō*, *prōdeō*'s imperative, not *prōditō* "betrayed"), 1 layout row (18:4 comma after *equitum*, as 1554, so *mīllia* serves both numbers); words all fixes or rules; quotes balanced, the psalm on the BSB's lines, paragraphs ≤ 231 words; no œ/æ join left; asks: the 18:4 comma over 1573's and 1738's colon? |
| p4 | 21–29 | done: 6 forms rows (*Ornanī* ×3 dative, 22:16 *adjuvante Jōvā*, 27:20 *tribūs*, 28:17 *crātērēs*), 1 layout (25:3 comma after *quī* out, as 1554); **28:9 *deserveris*: the draft's u/v step** (1738 *deserueris*): draft fix §3.9, applied by Claude with the row *dēserueris* (short *-is* as the settled *fueris*); lots' ordinals all nominative; quotes balanced; paragraphs ≤ 232 |

Merged 2026-11-25 after r1–r10: draft fixes §3 (eight, 2:16–21:16) applied to the draft; eight spelling rows added to `data/rules/orthography.tsv` in approved families (*adpello, adgrediendis, adparatum, adplicate, adgredimini, adscriberentur* → assimilated; *septemtrio* → *septentrio*; *redemtorum* → *redemptorum*); `merge.py --write` → 171 layout and 1125 forms rows; `propose` rebuilt the items and preview (39 “, 6 ‘, balanced; 16:22 and 16:35 ‘…’ flagged, r6's direct speech). Two forms rows the readers named but never wrote (3:1 *Jezrælītide*, 7:32 *Sōmērum*) left to the names readers.


Merged again 2026-11-27 after N1–N3: draft fixes §4 (14 names, 1738's slips against 1554) applied to the draft; §5 (ten low-priority, 1554's spelling where 1738's is not wrong) left for Nathan, and the eleven names rows that wait on them held out of the merge (`HOLD` in merge.py; propose rejects a form whose letters differ from the draft's); 16 reader rows dropped (`DROP`: nine respelled by §4, seven marking the vowel before *j*); `merge.py --write` → 171 layout, 1151 forms rows; `propose` rebuilt (39 “, 6 ‘, balanced).

Rebuilt 2026-11-27 after p1–p2: the seven rows dropped for marking the vowel before *j* restored (p2: propose strips only that mark; dropping lost the rest); *adpellantur* added to the rules (p1); `merge.py --write` → 171 layout, 1178 forms rows; `propose` rebuilt, so p3 and p4 read the corrected preview.

Final merge 2026-11-27 after p3–p4: draft fix §3.9 applied; merge.py's carried fixes limited to §3–4 (it took every section after §3, §5 and §6 too); `merge.py --write` → 173 layout, 1186 forms rows; `propose` rebuilt (39 “, 6 ‘, balanced); `review check` 936 `ok`, 6 `already`; the 24:23 note `ok` against the preview; tests pass (218). Ledger 1Chr.1–29 → in-review.

Done: `../1chr1-29-edition.md` written for Nathan (ten points), with `../1chr-orig-inhierosolymam.md` (point 5); HUMAN.md updated.
## After the walk-through (decision 88, Nathan 2026-11-27)

- Points 1, 3, 4, 5, 7, 9, 10 as recommended; §5 *Jeiel* only; 24:23 note accepted.
- New notes bar (point 2): a note for every name the text leaves out, and for any contradiction or place that could
  confuse (`../ot-notes-process.md` §2). The notes to be read again under it, after the names are unified.
- Names (point 8): *-ās* for *-ias/-jas*; **one spelling per person or place** across 1 Chronicles and the settled
  books, with the settled books edited. `../names-settled-2026-11-27.md` §1–2 applied (30 edits in Gen, Num, 2 Sam,
  1–2 Kgs; gold rebuilt; tests pass). §3, the rest of the shared names: unifier U1 (1–12) launched, U2 (13–29) next.
- The *-ān-* rule: always long (Nathan, "Always long -ān-"): `../names-settled-2026-11-27.md` §4 applied (Exod 6:24 *Cōrānæ*, 1 Sam 10:21 *Matriāna*; gold rebuilt); 1 Chronicles' five *Cōrān-* in `final-forms.tsv` (merged last; not yet written, so as not to rebuild the preview under U1).
- Nathan, 2026-11-27: "make sure to check if the names ending in -jās shouldn't be -iās with a vocalic i", and "I do
  want a complete screen, including the New Testament, to unify names". Checked: the Hebrew's yod is consonantal
  (Bᵉnāyāh), but the Greek (Ἠσαΐας, with the diaeresis; the LXX's Βαναιας) and the Latin tradition (Wiktionary
  *Ēsāïās*; the settled NT *Ēsāiās*; Castellio's own *Esaias*, *Banaias*) read a vowel. Put to Nathan with the NT/OT
  rule. The screen: `name-clusters.tsv` (scratch script), 367 groups of names spelled more than one way, 90 of them
  across both Testaments (*Ēsajās*/*Ēsāiās*, *Ezechiās*/*Ezeciās*, *Abram-*, *Aminadab-*, *Hierosolym-* …); with the
  identity-based pairs (U1, U2, and the OT people named in the NT) still to add.
- Nathan: "Yes, vocalic -iās". `../names-settled-2026-11-27.md` §5 applied: 40 forms in 2 Samuel and 1–2 Kings
  (*Banaiās*, *Ēsaiās*, *Saraiam*, *Semeiæ*, *Phadaiæ*, *Michaiæ*, *Asaiās*, *Adaiæ*, *Banaiamque*); gold rebuilt; tests
  pass. U1 told (and that the OT form wins over the NT's for OT people; the NT screen comes after). Plan for the
  complete screen: U1 (1–12), U2 (13–29), then the OT people named in the NT, then the 367 spelling groups of
  `name-clusters.tsv`, in batches; one Apply file for the settled books and draft fixes for 1 Chronicles.
- U1 done (1–12): 104 pairs unified, `unify1.md` §b1–b2 (171 draft fixes) and §c (10 settled-book edits: Gen 3,
  Exod 3, 1 Sam 1, 2 Sam 1, 2 Kgs 2) accepted under decision 88 and applied; gold rebuilt. Draft fixes §5.9
  (*Jeiel*) and §6 (*Dei*) accepted by Nathan and applied. merge.py now carries every applied fix (§3–4, §5.9, §6,
  the unifiers') into the layout rows, takes `unify*-forms.tsv` over the readers' and proofreaders' rows, and drops a
  forms row whose word is no longer in the draft (90, printed). `verses.vowel_i`: a decided form may keep a vocalic
  *i* against the i/j rule (*Oduiās*, *Banaiās*; test added). propose rebuilt: 936 ok, 6 already; tests pass.
- U1's questions decided by Claude under decision 88: (1) the same person under another Hebrew form of the name is
  unified too, except where the Hebrew changes it on purpose (2:7 *Āchar*), listed for Nathan; (2) Genesis's slips
  (*Ananim*, *Cassubim*, *Nassis*, *Mabār*, *Ophīren*) corrected to 1 Chronicles' letters, *Mabsār* in both; (3) Amalek
  left. U2 launched (quota 42%): 13–29, and (1) across 1–29.
- U2 done (13–29, and the same person under another Hebrew form across 1–29): 64 pairs, `unify2.md` §b1–b2 (121
  draft fixes) and §c (11 settled-book edits: Gen 5 slips, Num 26:12, 1 Sam 16:9, 17:13, 2 Sam 17:25, 21:21, 23:33)
  accepted under decision 88 and applied; gold rebuilt. Kept for Nathan: the wordplay names (*Āchar*, *Esbaal*,
  *Merībbaal*, *Beeliāda*); calls made on judgment listed in unify2.md §d 3 (*Arauna* for Ornan, *Sema-* for Shimea
  in 1 Samuel, *Jōāchin* for Jeconiah …). merge.py now carries the fixes into every layout row (p4's 25:3 had kept
  *Esajas*). Merged: 173 layout, 1346 forms rows; propose: 936 ok, 6 already; tests pass.
- U3 launched (quota 62%): the OT people and places named in the NT (`unify3.md`).
- U3 done: `unify3.md`, 22 items accepted under decision 88 and applied (55 lines: Matt 1, Luke 3, Acts, Rom 15:12,
  Jude, 2 Pet, Rev 7:7; and the OT: Isaiah *Ēsāi-* in 2 Kings, the dictionaries' long *ā*; *Sodomīt-*, *Elamīt-*,
  *Mēdiā*, Gen 30:18 *Issācharem*). Item 19 (the city Haran as *Harān-*) rejected: Castellio keeps the man *Harān*
  (הָרָן) apart from the city *Charra* (חָרָן); item 23 brings the city to *Charr-* (Gen 27:43, 28:10, 29:4, 2 Kgs
  19:12). 1 Chronicles' four Jeshaiahs take *Ēsāi-* (`unify3-forms.tsv`). Gold rebuilt; propose 936 ok, 6 already;
  tests pass. For Nathan: Jeconiah as *Jōāchin* in Matthew (U2's rule), and the NT's Greek letters taken over
  (*Bosor* → *Beōr*, *Assarōn* → *Sarōn*, *Ragau* → *Reus*, *Aram* → *Rām*).
- The spelling screen: `name-clusters.tsv` regenerated after U1–U3 (313 groups), split in three (`name-clusters-1.tsv` … `-3.tsv`, 105/105/103). S1 launched (quota 70%); S2, S3 to follow.
- S1 done (groups 1/3, *abel*–*efraimina*): 8 groups unified, `screen1.md` accepted under decision 88 and applied (Gen
  8, Num 1, Acts 1: *Cenazus*, *Cenezæō*, *Hebr-* for *Ebr-*, *Hebrōne*, *Dodānem*, *Dūma*, *Caiāphās*; *Aradus*
  unmarked by the settled form); 3 rows for 1 Chronicles (`screen1-forms.tsv`, merged after the unifiers'). Propose:
  937 ok, 5 already; tests pass. For Nathan: one spelling also for the same name of different people or places
  (*Adad-*/*Hadad-*, *Edreī*/*Hedreī* …)?; Arad by the settled unmarked form or the Hebrew's *Arād-*?
- S2 launched (quota 73%).
- S2 done (groups 2/3, *efrata*–*manoa*): 15 groups unified, `screen2.md` accepted under decision 88 and applied (18
  lines: Gen 6, Exod 3, Josh 2, Judg 2, 2 Sam 1, Luke 1, Acts 1, Rom 1, and 1 Chr 7:6 *Jediael*: *Hettæ-*, *Ēlim-*,
  *Jabbōc-*, *Jācōbē-* for the people of Jacob, *Jōsēphē-*, *Lūza*, *Jezrælis* …); 8 rows (`screen2-forms.tsv`);
  merge.py also carries the screens' fixes. Propose 937 ok, 5 already; tests pass. For Nathan: Jobab, Jeush by the
  settled unmarked form (as Arad) or the Hebrew's marks?; the same name of different people with other letters
  (*Gōssen-*/*Gōsen-* …) left; *Johanna* or *Jōhanna*?
- S3 launched (quota 79%).
- S3 done (groups 3/3, *mara*–*uris*): 10 groups unified, `screen3.md` accepted under decision 88 and applied (16
  lines: Gen 7, Exod 3, Num 2, Matt, Luke, John: *Ōnān*, *Nāzarethā*, *Rames-* (Raamses too), *Seiris*, *Sēla*, the
  other Shauls *Saūl-* as King Saul (the same name, the same marks), *Simōn*, *Sochōtha*, *Tiberiadis*); 9 rows
  (`screen3-forms.tsv`: *Saūl-*, *Huppīm-*, *Suphīm-*). Propose 937 ok, 5 already; tests pass. **The name screen
  is complete** (U1–U3, S1–S3). For Nathan: the same name for different people or places spelled with other letters
  (*Ōsēa*/*Hōsēa*, *Tahath-*/*Thahath-*, *Gōssen-*/*Gōsen-* …) left; Arad, Jobab, Jeush unmarked by the settled
  forms; *Johanna*.
- Notes reread under the new bar: A2 (1–12) launched (quota 84%), `notes-a2.md`; B2 (13–29) after the reset.
- A2 done (`notes-a2.md`, 18 Apply lines `ok` on a copy of the preview): §B1 eight notes under the new bar (1:17
  sons of Aram, 2:24 Caleb-ephrathah, 2:50 Caleb son of Hur, 4:13 Meonothai, 4:41 the Meunim, 6:28 Joel, 8:29 Jeiel,
  11:40 Gareb); §B2 eight on contradictions the Hebrew itself has (2:15, 3:15, 3:19, 6:22, 8:33 ×2, 8:34, 11:12–14),
  only if the bar covers them; §C left out (names read as words, town counts, single-Bible changes). Questions put
  to Nathan: §B2; names read as words; the town counts; how notes cite other books. notes-a.md's "only if accepted"
  Apply lines were in a form review.py does not read (never checked); notes-a2 rewrites them.
- Nathan, 2026-11-28: "Yes, note them" (A2's question 1: contradictions the Hebrew itself has get notes; the bar then
  reaches back to Samuel and Kings, a later pass). Questions 2–4 as recommended (his standing rule): no notes for
  names read as words; one note for the town counts (added, `notes-a2.md` §B3, 6:60); other books cited by the
  edition's `\h` titles (`../ot-notes-process.md` §2), A2's Apply lines rewritten so (*Gen.*, *Samuēlis I*, *Rēgum II*,
  *Jeremiās*, *Esdræ I*, *Haggæus* by 1738's running heads, *Matth.*). Checked: 19 ok on a copy of the preview.
- B2 (13–29) launched under the new bar (quota 44%, after the reset), `notes-b2.md`.
- Nathan asks whether to shorten further (*Sam. I*, *Rēg. II*); put to him.
- Nathan, 2026-11-28: "Yes, shorten them": *Sam. I*, *Rēg. II* … (`../ot-notes-process.md` §2); A2's lines converted (19 ok); B2's to convert when it reports.
- B2 done (`notes-b2.md`, 10 ok): B1 18:16, 20:5; B2 13:9, 18:10, 18:12, 21:1; 24:23 carried; near the bar 18:16 Susa, 21:12, 21:25. Citations converted to the short form (9 lines). Edition summary point 2 rewritten: 24 notes, 22 put to Nathan.
- Settled 2026-11-28 on "Accept all 22": text/1CH.usfm (937 ok, 5 already; identical to the preview), title, 24 notes, gold, ledger settled, draft and preview removed; orig 21:16 applied, orig rebuilt from the read lines differs only there (draft removed); tests 219 pass.
- Nathan, 2026-11-28, "Take all four": screen1 §2 and screen2 §1 (Arad, Jobab, Jeush marked by the Hebrew), screen2 §3 (*Jōhanna*), letters of shared names kept, unify2 §d 3's calls kept; with 1 Chr 2:6 *Calchōl*: `../names-2026-11-28.md`, 22 words applied to the settled books.
- Nathan, 2026-11-28, "Restore with notes": *Jechoniās* back in 1 Chr 3:16–17 and Matt 1:11–12 with notes (`../jechonias-2026-11-28.md`), reversing unify2 §d 3's Jeconiah item; one Hebrew form for another is not a spelling.
