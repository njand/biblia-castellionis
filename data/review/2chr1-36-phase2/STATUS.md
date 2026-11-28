# 2 Chronicles phase 2: where it stands

Begun 2026-11-26, straight after phase 1 (Nathan, 2026-11-18: take a new book all the way through stage 5 before
asking; the printed text waits for his approval, `../2chr1-36-transcription.md`).

Done:
- `../2chr1-36-draft-fixes.md` §1–2 (nine slips and a tilde, Castellio's marks at 25:28 and 33:13) applied to
  `text/draft/2CH.usfm`.
- `python -m pipeline propose 2Chr 1-36` → `../2chr1-36-ch01.md` … `-ch36.md` and `text/draft/2CH.preview.usfm`
  (before any reader's calls).
- `python -m pipeline notes 2Chr` → `../2chr-notes-candidates.md`.
- Brief: `BRIEF.md` (verse readers, names reader).

Readers, one at a time (the quota checked before each):

| id | chapters | state |
|---|---|---|
| r1 | 1–4 | done: 19 layout, 46 forms; draft fixes *Solo mo* 2:1, *homi nes* 2:17 (1738 breaks them at a line end with no hyphen; the printed text has the same split), *Cariathjarimo* 1:4; asks: *hyacynthi* 2:14 (rule?), ¶ at 3:13, 4:7–8 (1738's indents) not taken, 2:3; *ad-* rule gaps *adpositam*, *adplicātīs*, *adplicātōs*; names *Ornānis*, *Parvāicum*, *Sarēdātham* |
| r2 | 5–7 | done: 30 layout, 36 forms; no draft errors; poetry 6:1–2, 6:41–42 (no `\qt`; ask); ¶ 5:11, the petitions 6:22–40, 7:17 (253 words; may drop); edition slip: Num 22:5, 22:10, 32:1 *sōlum* "ground" (Gaffiot *sŏlum*); 6:13 *genubus* left; names *Jeduthūn* (Hebrew only) |
| r3 | 8–10 | done: 13 layout, 30 forms; no draft errors; 10:1 keeps `\p` (a whole sentence moved); asks: 10:16 the cry as poetry or prose (prose taken), ¶ 9:17 (1738) or 9:20 (KJV, 1 Kgs 10:21); edition slip: Mark 16:1 *arōmatis* → *arōmatīs*; rule gap 10:6 *adpāruerant*; names *Jedōnis* (Qere), *Asiōngāber* |
| r4 | 11–14 | done: 14 layout, 29 forms; draft fixes 12:1 *deseruissent*, *Benj-* ×4 (§3); 13:1 `\nb` → `\p`; ¶ moved from 13:4 into 13:2 at *Cum esset*; asks: ¶ 12:5 optional, split 13:2b–12 at 13:8?; edition slip 2 Kgs 14:29 *manēs* → *mānēs*; rule gaps *adgregāvērunt*, *adgredimur*, *adplicāverant*; 13:3, 13:17 a tenth of the Hebrew (one scaling) |
| r5 | 15–18 | done: 30 layout, 38 forms; no new draft errors; ch. 18 as 1 Kgs 22 (18:10 no inner quote, 18:11 quoted); ¶ 17:7, 17:12, 18:18, 1738's 18:5, 18:8 (or one paragraph as 1 Kgs 22:1–12); asks: the approved *obedi → oboedi* rule hits the name *Obedi* (15:1, 15:8; settled Judg 9:26, 28, 31 *Obœd-*); edition slips *utī* → *ūtī* (1 Kgs 22:4, 2 Sam 1:14, Gen 24:14); rule gap *adspīrābō*; 15:11 *sexcentos* for the notes; names *Ammōnem* vs 1 Kgs 22:26 *Āmōnem* |
| r6 | 19–21 | done: 25 layout, 35 forms; no new draft errors; 19:1 keeps `\p`; poetry 20:21 (or prose); ¶ 20:13 (for 20:14), 20:27 (for 20:26), 19:8 optional; four verse-end commas made stops where 1738 capitalises; asks: 20:33 *nec dum* → *necdum*?; names *Hasassonthamar* (Gen 14:7 *Hasasonthamar*), *Silechis* (1 Kgs 22:42 *Salis*) |
| r7 | 22–25 | done: 23 layout, 42 forms; draft fix *deseruerant* 24:24 (and 28:6, §3.3); 23:1, 25:1 keep `\p` lower case; ¶ 22:7 (for 22:8), inside 22:9 at *Cum autem* (for 22:10), 24:4, 24:8 optional, 25:21 (1738; 2 Kgs 14:8–14 one paragraph); asks: 22:10 comma after *vidēns* dropped as Nathan's 2 Kgs 11:1?; *Obedi* 23:1 (the rule); names *Bethsamem* (2 Kgs 14 *Bēthsemem*), *Amri* (2 Kgs 8:26 *Ambris*); 22:2 42 years (Hebrew of Chr.; 2 Kgs 8:26 22) |
| r8 | 26–29 | done: 15 layout, 38 forms; no new draft errors (28:6, 29:7, 29:34 listed); 27:1, 28:1, 29:1 `\p` lower case; ¶ 26:9, 26:16, 28:9, 29:12, inside 29:31; 28:22 optional; asks: 29:4 *plateā* (Gaffiot) vs the settled *platēārum, platēās, platēīs*; 27:8 *decimō quīntō* a slip (27:1 and the Hebrew 25: a note); names *Teglathphalnasar* (2 Kgs *Theglathphalasar*), *Azothi* (*Azōtus*), *Jechelia* (2 Kgs 15:2 *Jecholiā*) |
| r9 | 30–32 | done: 14 layout, 44 forms; no draft errors; ¶ 30:6, 32:27 (1738), 30:21; optional 32:16, 31:20; 32:2 keeps the comma after *vidēns* (2 Kgs 19:9; bears on r7's 22:10); *platēam* 32:6 (r8's question); rule gaps *adplicuissent*, *adfirmābat*, *adsecūtus*; names *Issāchariānōrum*; notes: 30:24 (7,000 sheep for 10,000), 32:26 (near the bar) |
| r10 | 33–34 | done: 13 layout, 42 forms; no draft errors (33:13 *pœnitet* the draft's one ligature); **the prayer (33:13) as Manasseh's quoted speech in three prose paragraphs** (*Domine* at 1738's indent, *Atquī*, *Quamobrem*), `\p` at *Itaque pācātus est*; Huldah nested as 2 Kgs 22; ¶ 33:9 (optional), 33:18 (1738 indents 33:19), 33:20, inside 34:28 at *Hæc rēs*; rule gap *adsignāsset*; names *Ahicamo* (2 Kgs *Ahīchāmō*), *Abdoni Michæ* |
| r11 | 35–36 | done: 7 layout, 24 forms; no new draft errors; 35:21 Necho's message direct (colon for 1738's semicolon); 36:23 Cyrus' edict nested; ¶ 35:10, inside 36:8 at *Eī successit* (for 36:9); 35:7, 35:16 optional; rule gap *adsignāvit*; notes: 36:9 *octāvum* (Chr. 8; 1738's footnote 18 as 2 Kgs 24:8), 36:11 *ūndecimō* (21: a slip, the bar of 2026-11-21) |
| names | 1–36 | done: 107 forms rows (`names-forms.tsv`); 7 draft fixes (9 Apply lines: *Amonem* 18:25, *Ambri* 22:2, *Ahichamo* 34:20, *Bethsemem* ×3, *Engaddi*, *Hasasonthamar* 20:2, *Jecholia* 26:3), applied as draft fixes §4; asks: *Obedi* and the *obedi → oboedi* rule (a word row `obedi → obedi` recommended; Judg 9:26, 28, 31 *Obœdī* → *Obedī*), *Amonem*, *Jecholia*, *Silechis*, Hebrew-only marks, *Ēden*; settled slips noticed: Jude 9, Rev 12:7 *Michāēl*, Jude 11 *Corānāque* |
| notes A | 1–18 | done (`notes-a.md`, `notes-1554-a.md`, `docs/editions.md` § 2 Chronicles in 1554 and 1573): notes proposed 18:29 (*vestītum*, word for word the settled 1 Kgs 22:30 note) and 13:3 with 13:17 (the numbers, Castellio's 1554 annotation: *numerus incredibilis*; near the bar); left out 9:12, 9:18, 15:11 (*sescentōs* is 1554's), 17:1, 15:8; 1554: 2 Chr on canvases 239–258, annotations *IN II. PARALIPOMENON* canvas 834 (ten: 4:10, 9:15, 9:18, 13:3; 20:1, 21:2, 22:6, 28:16, 29:19, 36:8); asks: 6:13 *genubus* (1554, 1573 *genibus*, as 1 Kgs 8:54) |
| notes B | 19–36 | done (`notes-b.md`, `notes-1554-b.md`, `docs/editions.md` § 2 Chronicles … Chapters 19–36): notes proposed 33:13 (the Prayer of Manasses from the Vulgate, if it stays), 27:8 (*decimō quīntō*, the book against itself), 36:11 (*ūndecimō*, against 2 Kgs 24:18; near the bar), 32:26 (*subāctus est*; near the bar); left out 29:19, 28:19, 30:24, 29:22, 35:22, 25:28; 1554 prints the prayer inside ch. 33 marked *L.* … *H.* with the side-head *Manaßis precatio* (canvases 256–257), 1573 numbers it 13–25; all ten asterisks mark the ten 1554 annotations |
| p1 | 1–9 | done: 1 forms row (2:14 *Daniā*); no word, layout errors; rule gap *tantumdem* (row added, decision 52's family), *hyacynthi* 2:14 (draft fix §5); settled-book questions: *appositīti-* two ways, Luke 16:7 *cōrōs*, Num 13:33 *locustæ* |
| p2 | 10–18 | done: 3 forms rows (13:8 *parātis*, 15:13 *fēmina*, 18:33 *ēdūcat*); no word or layout errors; 18:27 *Sī quidem* as printed (1 Kgs 22:28 *Sīquidem*); settled-book: 1 Kgs 22:34, Num 27:17 *ēducat* (→ `../settled-fixes-2chr.md` §7), Gen 10:19, 26:1 *Gerara* unmarked |
| p3 | 19–27 | done: 3 forms rows (20:9, 20:21 *hōc*, 24:10 *plēbeiī* by Gaffiot), 2 layout rows (¶ from 20:5 to 20:4); no word errors; rule gap *consumtisque* (row added); asks: *vendicaret* 22:9, *subripuit* 22:11 (rules?), *plēbeiī*, *circumvāllō* (settled 2 Kgs 11:8, Luke 19:43 marked; Gaffiot unmarked) |
| p4 | 28–36 | done: 4 forms rows (30:10 *Manassēnsiumque*, 31:1 *succīdērunt*, 35:20 and 36:22 *hōc*); no word or layout errors; the Prayer of Manasses matches 1738 word for word; rule gaps *sumtisque*, *promtiores*, *negligerent* (rows added); 35:9 *Jejēl* left; settled-book: ablative *hoc* unmarked ×10 and Josh 18:3 *negligētis* (→ `../settled-fixes-2chr.md` §8–9) |

Merged 2026-11-26 (after r1–r11): draft fixes §3 applied to `text/draft/2CH.usfm` (13 Apply lines: *Solomo*,
*homines*, *Cariathjarimo*, *deseruissent* ×2, *deseruerant* ×2, *Benj-* ×4, *adjuverunt*, *valvis*); `merge.py
--write` → `data/decisions/2Chr.layout.tsv` (203) and `2Chr.forms.tsv` (403), the fixes carried into two layout rows;
`propose 2Chr 1-36` rebuilt the review items (822) and the preview (86 “, 15 ‘; 13 quotation flags and 133 words unknown
to every source, for the proofreaders). Next: the names reader, then the notes readers, then four proofreaders.

Then (2026-11-26): 17 *ad-* rows added to `data/rules/orthography.tsv` under decision 37's standing rule
(*adferebatur, adferretur, adfirmabat, adgredimur, adgregaverunt, adparuerant, adplicatis, adplicatos, adplicaverant,
adplicaverat, adplicuissent, adplicuisti, adpositam, adscensuri, adsciscas, adspirabo, adsumunt*; *adsignasset* added
as rejected, *adsignō* keeping *ad-*; *adsecūtus* already rejected), r1's 3:16 row respelled *applicātīs* to match,
`propose` rerun. The readers' slips in settled books proposed in `../settled-fixes-2chr.md` (8 Apply lines, `review
check` ok; Decision blank). Proofreaders' brief `PROOF.md` written.

Names merged 2026-11-26: draft fixes §4 applied (9 Apply lines), `merge.py --write` (203 layout, 507 forms; the three *Ōbēdī* rows wait on the rule), `propose` rerun (unknown words 40).

After p1 (2026-11-26): rule row *tantumdem → tantundem*, draft fix §5 (*hyacinthi* 2:14) applied, `merge.py --write`, `propose` rerun.
After p2: `merge.py --write` (510 forms), `propose` rerun.
After p3 and p4 (2026-11-26): rule rows *sumtisque, promtiores, negligerent, consumtisque*; `merge.py --write`, `propose` rerun.

Summary for Nathan written 2026-11-26: `../2chr1-36-edition.md` (gate 2, 11 points); 822 items `ok`; the notes' 6 Apply lines ok against the preview; tests pass (218). HUMAN.md updated. Phase 2 through stage 5; settling waits for Nathan (after gate 1).
