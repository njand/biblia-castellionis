# The final audit: run log

## Nathan's pacing order (2026-12-10)

"Keep track of the quota, to determine if you need to start new readers before the reset. Let's aim for 95-100%
usage. Then continue pacing yourself to use about 18% of the quota every hour through the rest of today and tonight."

- The burn before the 14:00 UTC reset (2026-12-10) aims for 95–100% of the window.
- After the reset, about 18% of the window an hour, measured by `get_usage`, which counts the whole account, so other
  sessions are included. One reader of three chapters costs about 2–2.5% of the window (110–145k tokens).

## Readers (blocks of 3 chapters; output `data/review/audit/<osis>/r<N>.tsv` and `.md`)

| Book | Blocks | State |
|---|---|---|
| Mark | r1–r6 | read, checked, applied (302 verses); 59 edge cases and `mark-orig-fixes.md` wait for Nathan |
| Matt | r1 1–3, r2 4–6, r3 7–9, r4 10–12, r5 13–15, r6 16–18, r7 19–21, r8 22–24, r9 25–26, r10 27–28 | all launched 2026-12-10 13:20 UTC; done: r1, r2, r3, r5, r6, r7, r8, r10 |
| Luke | r1 1–3, r2 4–6, r3 7–9, r4 10–12 (13:20); r5 13–15, r6 16–18, r7 19–21, r8 22–24 (13:30) | done: r4 |
| John | r1 1–3 … r7 19–21 (13:30) | launched |

Next books in order: Acts, Romans, 1–2 Corinthians, … Revelation; then the Old Testament (`docs/audit-plan.md` §3.4).
Packets: `python -m pipeline audit <osis>` (build first). Reader prompt: as for Matthew (short; brief + packets only;
save after each chapter; three-line reply).

## After a book's readers finish (a fresh, small session does this best)

1. `PYTHONIOENCODING=utf-8 python -m pipeline audit <osis> --proposals`; `review check data/review/<osis>-audit.md --all`.
2. Spot-check every slip, note and edge row; apply the high sections (`review apply … --write`), gold rebuilt, tests.
3. Edge cases to Nathan, one list per book.

## Findings to carry

- **Soft hyphens (U+00AD) inside words** are in many books (`text/MAT.usfm` six, `text/LUK.usfm` eleven, John some,
  Mark one): remove them all by one Apply file over `text/`, searched by script, not verse by verse.
- Matt 21:38 *Hīc est hērēs* → *Hic* (slip; Greek οὗτός, 1573 *Hic*).
- Readers raise recurring rule questions, for one decision each: Castellio's comma between a subject and its verb
  after a participle phrase (Matt 7–9, 16–18; many verses); a comma after *nē*/*ut* before an inserted clause;
  *Hoc vōbīs dīcō:* with a colon; brackets for words only the TR has (1:1 *Deī Fīliī*, Matt 6:15, 6:25, 16:20, 21:12):
  bracket all, or only phrases?

## 13:30–13:40 UTC 2026-12-10, carry forward
- Done since the last log: Matt r4, r9; Luke r1–r3, r5–r7; John r5–r7. Acts r1 (1–3) and r2 (4–6) launched at 70% with 27 min left.
- Slips to spot-check: Luke 2:26 Spīritūs; 4:9 jace; 6:40 quōque; 9:13 populum; 19:44 habita cūra; 21:19 Vestrā patientiā (check 1573); 21:25 lūnā; John 14:16 vērē (1573 verè).
- Printed text to check on the 1573 page: Luke 14:21 orig *ficos* vs edited *vīcōs*.
- Notes: John 19:38 Greek corrected (may drop); Luke 21:8 new note (edge); John 17:11 note? (edge).
- Recurring rule questions: comma after ut/et before a nested cum or relative clause (Luke r6, John r5); colon before nam/enim → ; (Luke r7); "no comma before an" vs indirect questions (Luke r5 kept commas at 14:28, 14:31); colon after Hoc … dīcō; dropping \p at every reply in an exchange (all readers).
- Edges: John 18:38 Quid est vēritās! → ?; TR-only brackets (Luke 2:40, 6:10, 6:45, 13:35, 18:24; John 17:12, 17:21).
- Luke r5 (13–15), John r1, r3, r4, r6 done; Acts r3 (7–9), r4 (10–12) launched at 75% with 26 min left.
- John 11:40 printed *Dixi ne ego* → edited *Dīxī nē*: the enclitic -ne printed apart; *Dīxīne* is likely right (reader marked edge; Claude thinks high).
- John 2:15 reader moved Castellio's comma to follow the Greek (edge: changes his reading). John 1:34 note proposed (nōnnūllī). John 10:29 note? (edge).
- Luke complete (r1–r8). John: only r2 (4–6) still running.
- Luke 23:39 maledīcēbant → -bat (edge: 1573 prints the plural; Castellio's own or a misprint). Luke 24:48–49 versification move (edge; no kind for it in the brief). Brief gaps: a phrase SBLGNT omits but the NRSVue keeps (24:3, 24:36) — bracket or not?; a kind for versification fixes.
- John complete (r1–r7). John 4:37 hōc; 6:9 *ad tamen multōs* → *tam* (edge: 1573 prints tamen); 5:2 *ea quæ*, 5:4 no verb (questions, printed so).
- Acts r1, r2, r4 done; r3 (7–9), r5 (13–15), r6 (16–18) launched before the reset.
- *baptīz-* is settled (1Cor.forms.tsv: "over 60 forms, against 4"): fix the stragglers as form slips (high): Acts 1:5 baptizandōs, 2:38 baptizāminī, John 10:40 baptizāverat.
- Acts 10:13 macta → mactā (11:7). 10:30 Nudiūs → Nūdius (edge). 12:25 *Paulus*: 1573 prints Paulus (text/orig line 909), Castellio's own; leave.
- Acts r3 done. 8:34 *ipsō nē* → *ipsōne* (high). 9:38 *Petrum Joppæ esse*: 1573 prints *Ioppæ* (text/orig line 687), Castellio's own wording against the Greek's Lydda; not a slip, a note candidate (edge). 7:49 duplicate \q1 removed (check). Packet Greek at 7:46 reads θεῷ where the NRSVue has "house": check the SBLGNT parse (`sources/parallel/sblgnt`) before trusting the G: line.
- Acts r5, r6 done (no slips; check on the page 15:23 *dē gentibus*, 15:39 *ā sē inter sē*; 13:20 note may go; 17:25–28 sentence rebuilt, edge). At 89% with 19 min left: Acts r7 (19–21), r8 (22–24) launched. Next after the reset: Acts 25–28 (r9 25–27, r10 28), then Romans; pace ~18%/hour.
- Acts complete (r1–r9). r7: TR single words bracketed (19:10, 20:25, 20:32, edge). r9: check *[duo]* at 27:1 (neither Greek has "two") and 27:14 *Euro aquilō*; rule gap: nec … nec, tum … tum, neque … neque lists.
- Gospels and Acts all read by 14:00 UTC 2026-12-10. Next: Romans onward at ~18%/hour; process Matt, Luke, John, Acts (--proposals, review check, spot-check, apply high sections).

## 13:57 UTC: applied
- `pipeline/audit.py`: kinds split on any separator (readers wrote "form punct", "para,slip").
- Applied (high sections only; edge cases kept for Nathan): matt-audit.md items 1–342, luke 1–441, john 1–437, acts 1–451. Edge cases: Matt 343–419, Luke 442–554, John 438–492, Acts 452–525.
- `data/review/nt-audit-globals.md` applied: the last 7 soft hyphens (none left in text/), baptīz- at Acts 1:5, 2:38, John 10:40; John 11:40 Dīxīne. Gold rebuilt, tests OK.
- Still to page-check: Luke 14:21 orig *ficos*; Acts 15:23, 15:39, 27:1 *[duo]*, 27:14; the 3 unsure trace flags; Acts 7:46 packet Greek.
- Pacing from 14:00: two readers every 30 min (≈ 16%/h + orchestration ≈ 18%/h), a background sleep as the timer. Order: Romans, 1–2 Cor, Gal … Rev.
- 14:31 window at 10%: Rom r3 (7–9), r4 (10–12) launched. Rom r1, r2 done (no slips; 3:3 diffīdērunt edge).
- Rom 7:3 *adultera nōn fit* after *ita ut*: needs *sit*; long ſ read as f? Check the 1573 page — if it prints ſit, text/orig is a misreading too (orig fix + edited fix).
- Rom r3, r4 done. Rom 7:3 checked on the page (canvas 860): 1573 prints *ſit*. Edited text fixed (`rom-orig-fixes.md` item 2, applied); printed-text item 1 waits for Nathan, as Mark's did. Rom 10:15 extat → exstat (form). 11:21 note? (edge).
- 15:01 window 15%: Rom r5 (13–16), 1Cor r1, r2 launched. 1Cor r1, r2 done: no slips. TR-only single words again (1Cor 1:14 Deō, 2:4 hūmānæ, 2:13 Sānctī, 5:4 Chrīstī, 5:5 Jēsū): decision 52 says "brackets as NA28/SBLGNT"; the single-word question is the top ruling for Nathan.
- Romans complete (r1–r5); rom-audit.md items 1–170 applied (edge 171–216 for Nathan). Rom 16:27's subscription *Scrīpta est Corinthī* is not in 1573 (also in 1TI, 2TI, COL): an earlier choice, left; ask Nathan if it should stay. 16:26 *vāticinās* = vāticinus, -a, -um (printed *vaticinas*): fine.
- 15:31 window 23%: 1Cor r3–r5 launched; all done. 1Cor complete; 1cor-audit.md items 1–193 applied (edge 194–226). Page checks (canvas 876): 14:25 and 14:33 print *fit*; edited text fixed (1cor-orig-fixes.md items 3–4), printed-text items 1–2 wait for Nathan. 16:4 *pretium* is there (*operæprecium*). 9:21 *lucrificarem* is 1573's own.
- 1Cor 16:24 also has a subscription (\cls) not in 1573: same question as Rom 16:27.
- reader-brief.md: kinds joined by commas; TR bracket = note; verse move = slip.
- 2Cor 6:5–6, 6:8–9 verse-boundary moves (KJV) set to edge by Claude, as Luke 24:48–49: versification is Nathan's call.
- 2Cor complete; 2cor-audit.md items 6–108 applied; held for Nathan: 1–5 (single TR-only words bracketed, marked high by readers) and edge 109–152. 13:14 subscription: same question as Rom 16:27.
- Single TR-only words bracketed that went in as high (like Mark 8:26): John 4:42 [Chrīstum], 5:30 and 6:39 [Patris]; Luke 6:10, 18:24 are phrases. If Nathan rules single words stay unbracketed, take these out.
- Gal complete; gal-audit.md items 2–39 applied; held: 1 (single TR word 4:26) and edge 40–59. 6:18 subscription: same question.
- Eph complete; eph-audit.md items 1–44 applied (6:24 [Āmēn] as 1–2 Thess, 1–2 Tim); edge 45–67 held. 6:24 subscription: same question.
- 15:31→16:31: Phil, Col, 1Thess, 2Thess launched at 49%. Applied: 1thess-audit 1–32, 2thess-audit 1–19, col-audit 1–29 (Col 3:22–23 move set to edge). Subscriptions at 1Thess 5:28, 2Thess 3:18, Col 4:18: same question. 2Thess 1:9 note? (edge).
- Phil complete; phil-audit 1–43 applied; 2:15–16 and 3:13–14 verse moves set to edge. Nine Pauline letters done (Rom–2Thess); next: 1–2 Tim, Titus, Philem, Heb.
- Packet Greek checked: SBLGNT itself reads χωρὶς θεοῦ at Heb 2:9 (SBLGNT-master text, with its ⸀ variant mark), so the G: line is right; Acts 7:46 θεῷ is likely the same (SBLGNT's own choice). Heb r1 done: 3:16 note proposed (edge).
- Titus, Phlm complete; titus-audit 1–21, phlm-audit 1–10 applied. Subscriptions at Titus 3:15, Phlm 1:25: same question.
- 2Tim complete; 2tim-audit 1–36 applied (4:7 absolvī, as Acts and John). 3:4 [cæcī] unbracketed (edge). Subscription 4:22: same question.
- 1Tim complete; 1tim-audit 1–53 applied. 2:15 mānserit note (edge); TR single words 1:1, 1:2, 1:12, 2:3, 6:7 (edge). Subscription 6:21: same question.
- Heb 7:5 checked (canvas 932): 1573 prints *qui à Leui genus sacerdotium ineunt*, no *ducentes*; text/orig is right. The edited *dūcentēs* is a word 1573 lacks (from the Wikisource line): left, for Nathan with the other settled-text questions. Heb r2, r4 done (13:9 note, edge).
- Heb complete; heb-audit 1–117 applied; edge 118–144. Pauline letters and Hebrews done. Next: James, 1–2 Peter, 1–3 John, Jude, Revelation.
- Jas complete; jas-audit 1–37 applied. Jas 3:12 checked (canvas 918): 1573 *ſalſam*; edited text fixed (jas-orig-fixes item 2); printed item 1 waits for Nathan.
- 1–3 John complete; 1john-audit 2–52 (item 1 single TR word held), 2john 1–2, 3john 1–7 applied. 1John 5:18 note (edge); 2:13–14 move (edge).
- 2Pet, Jude complete and applied (high sections). Jude 1:14–15 move set to edge. 2Pet 2:15 edited Beōris vs 1573 Bosoris (Greek Βοσόρ): a name choice, for Nathan. 2Pet 2:10 printed *dignitatib* (abbreviation) to check on the page.
- 1Pet complete; 1pet-audit 1–53 applied. The NT through Jude is read and applied; Revelation remains.

## 19:00 UTC 2026-12-10: new window
- Previous window ended ~85%. Paced pairs every 30 min (background `sleep 1800` as timer), ~18%/h.
- Rev r1 (1–4), r2 (5–8) launched at 0%. Next: Rev 9–12, 13–16, 17–19, 20–22; then process Rev; then the OT in book order (Gen first; packets via `pipeline audit Gen`, readers use `build/audit/<osis>/`).
- Processing recipe per book: set any verse-boundary move rows to edge; `audit <B> --proposals --no-packets`; `review check --all`; hold single TR-only word brackets in the Footnotes section (Nathan's open question; Mark 8:26, John 4:42, 5:30, 6:39 already in); apply items 1..edge-1; log here.
- Rev r1, r2 done. 8:10 dēlāpsā (slip). Notes proposed 6:17, 8:13 (edge). Printed text: Rev 2:19 *priorib*, 2Pet 2:10 *dignitatib* — the -bus abbreviation (b;) dropped by the OCR; expand as Mark 1:12 did *-q;* (check pages).
- Rev complete; rev-audit 1–2, 4–192 applied (item 3, single TR word 9:13, held); edge 193–229. THE NEW TESTAMENT IS READ AND ITS HIGH-CONFIDENCE ITEMS APPLIED (2026-12-10 ~20:30 UTC). Next: the OT from Genesis.
- 2026-12-11: Nathan's rulings 4B, 7C, 8, 9, 10 applied (decision 96): printed-text fixes (8), nt-audit-ruling9 (3), verse moves (12 places, word order checked on scratch copies), notes (8), list commas (8 edge items + Heb 10:22 split). Ruling 6 held (1573 does print the subscriptions). Rulings 1, 2, 3, 5, 11 open. Tests OK.
- 2026-12-11: rulings 1, 2C (verbs, adjectives, adverbs count), 3, 5A (decision 97). Brackets: nt-audit-brackets (9). Speaker breaks: Matt 114, Mark 89, Luke 76, John 197 applied; Acts 69 (9:6 added by Claude), Rev 9 applied; the letters none (Rom 11:4 dropped: Scripture inside Paul's argument). Edge cases sorted (edge-calls.tsv): nt-audit-edge-rulings.md 314 items / 477 lines applied; 532 open (paragraph 128, colon/; 98, comma 80, capital 71, verse-final 69, parentheses 40, ?/! 28, other 18). Tests OK.
- 2026-12-11: decision 11 accepted (decision 98): nt-audit-edge-open.md, 531 items / 660 lines applied; no speaker break removed. Every NT edge case settled; THE NT AUDIT IS COMPLETE. Speaker breaks total 554. Tests OK, all formats build. Next: the OT from Genesis (packets built; reader brief has rulings 1–5).

## 22:05 UTC 2026-12-11: the OT audit begins
- Nathan: "Start the Old Testament audit from Genesis". Window at 89% (resets 22:30); Gen r1 (1–4) launched alone. From the reset: pairs every 30 min (~18%/h): Gen 5–8, 9–12, … 49–50 (13 blocks). Then process Gen by the recipe above (speaker breaks now come from the readers, rule card §Dialogue).
- Gen r1 (1–4) done: 30 rows; slips 1:14 exsisterent, 3:18 ipsa (1738 Quum ipsa), 3:19 ortus; 2:19–20 one sentence (1738). Edge: 2:11–12 parenthesis, 4:11–12, 4:2/4:19 Hic, 1:20. Claude: 3:14, 3:17 reopen “ in mid-sentence at the poetry line; no other book does (a scan of text/: only Mark 13:24 has a mid-sentence turn into \q1, without reopening): take the stray “ out (add as items on processing).
- Nathan: "Continue now" (~22:25). Gen r2 (5–8), r3 (9–12) launched. reader-brief: a speech running from prose into poetry lines within one sentence does not reopen “.
- Gen r2 (5–8) done: 24 rows. 5:27 ūndēseptuāgintā → sexāgintā novem: Claude makes it high (no printing, Wikisource or Nathan's 2019 WordPress text has it; all read sexaginta novem). 6:17 exstinguantur. Edges: 6:2, 7:17, 8:3 commas; 6:7 dashes; 8:14 \p; 8:21 parenthesis; 8:9 Quæ cum, ubi.
- CORRECTION: 5:27 ūndēseptuāgintā is decision 70 (classical subtractive numbers in the edited text; Gen.orig.tsv records it): reject r2 5:27 and r3 11:25 (novemdecim). Name forms differing from the print (r3: 10:13, 10:14, 10:18, 10:29) are edited choices: no change. reader-brief: both added.
- Gen r3 (9–12) done: 24 rows, no slips. 9:4 \p and “ dropped, 9:6 stray “ dropped, 9:27 closing ”. Edge: 11:25 (reject, decision 70), 11:29, 10:11, 10:19.

## 22:31 UTC 2026-12-11: new window
- Previous window ended 98%. Gen r4 (13–16), r5 (17–20) launched at the reset. Pairs every 30 min (~18%/h).
- Gen r4 (13–16): 31 rows; quotes closed 13:9, 15:1, 15:21, 16:12. Page checks (1738 leaves 73, 74; crops sources/archive/crops/1738-gen15-7.jpg, 1738-gen16-5.jpg): 15:7 prints *eum* (not cum), 16:5 prints *fit* (crossbar f, not ſ): both high, edited text AND text/orig misread (gen-orig-fixes.md on processing). Edge: 15:18 dash → colon, 16:2 \p before Ad quod.
- Gen r5 (17–20): 37 rows; slip 20:14 dēdit → dedit (high). 17:19–21 speech closed at 17:21; 17:17/18 two speeches. Edge: 17:22, 18:13, 19:23–24 (1738 one sentence; drop \p at 24?), 20:18.
- ~23:00 Gen r6 (21–24), r7 (25–28) launched.
- Gen r6 (21–24): 47 rows; 24:42 vēnī, 24:12/42 prosper- (Gaffiot prospĕr); quotes closed 21:7, 22:18, 23:9, 24:47. Edge: 21:4, 23:11, 24:42, 24:47, 24:62–63; 24:55–57, 24:65 breaks on reported speech (look).
- Gen r7 (25–28): 43 rows; 26:29 bonā, 27:44 īra; quotes closed 25:30, 26:5; speaker breaks 27:38, 28:16. 27:31, 28:13 lone closing comma = ruling 5A (fine). Edge: 25:21, 27:21, 27:37, 27:43, 28:5, 28:6–7, 28:12.
- ~23:30 Gen r8 (29–32), r9 (33–36) launched.
- Gen r9 (33–36): 52 rows; 36:4 Adā; ¶ 34:8, 34:20 restored; speaker breaks in 33; parens → commas 34:13, 35:10, 35:18, 36:8, 36:19. 35:7 exstrūxit: Claude high (as 1:14 exsisterent, 6:17 exstinguantur). Edge: 33:11, 34:7, 35:18, 35:22, 36:7, 36:15, 36:24.
- Gen r8 (29–32): 91 rows (14 edge); 31:27 citharārum. Notes kept as approved (gen-notes.md): 29:27 *ut Jōsēphus*, 32:29 *ex Græcō* rests on Castellio's G.L.…H. mark (1738 leaf 94), not on Brenton. 32:28 Isrāēl etymology: no note (a name). Edge: \p 29:21, 31:19, 31:24, 31:26, 31:51; 32:17–18.
- ~00:00 Gen r10 (37–40), r11 (41–44) launched.
- Gen r10 (37–40): 60 rows; 37:25 cœtum, 40:3 custōdia, 39:17 ebræum → Hebræum (also 41:12: add if r11 misses). 37:35 page (1738 leaf 99, crop 1738-gen37-35.jpg): prints *cumque pater deplorans*: no verb, no sense; likely c/e misprint for *eumque* (Hebrew אֹתוֹ אָבִיו, as 15:7 cum/eum) but no printing has it: EDGE for Nathan (recommend eumque, edited text only). Other edges: paragraphs 37:5/9, 38:6/20, 39:6, 39:19/21, 40:5; 37:10; 38:18.
- Gen r11 (41–44): 96 rows; 42:28 cūrnam. 41:12 ebræus → Hebræus added by Claude to its row. 44:28 page (leaf 107, crop 1738-gen44-28.jpg): prints *nec eum vnquam*: edited nē AND text/orig ne are misreadings → nec (high; add item + gen-orig-fixes). 44:2 aureum already noted (approved). Edge: 41:22, parens, 41:26, 41:28, 42:18, 42:29, 43:15, 44:7.
- ~00:30 Gen r12 (45–48), r13 (49–50) launched: the last of Genesis.
- Prepared r*.tsv for processing (Claude's calls): r2 5:27 and r3 11:25 rows removed (decision 70); r4 16:5, r9 35:7 → high; rows added: r1 3:14, 3:17 (stray “), r11 44:28 nec, r10 37:35 eumque (edge). data/review/gen-orig-fixes.md: printed text 15:7 eum, 16:5 fit, 44:28 nec (checked, waits for Nathan as ruling 10 did).
- Gen r13 (49–50): 28 rows, no slips; ¶ 49:33, 50:4, 50:24. Edge: connective relatives 49:22–23, 50:3–4; 50:7; ¶ 49:33, 50:4.
- Gen processed: gen-audit.md 623 items / 900 lines; items 1–535 applied (standing order), gold rebuilt, tests OK. Edge 536–623 (88) wait: Claude recommends all but 592 (37:35 eumque, a conjecture: Nathan's); 611–614 the 46:31–34 verse move, word order checked SAME (7C). gen-orig-fixes.md (3 printed-text items) waits.
- 2026-12-12: Nathan "Accept them" (decision 99): gen-audit edge 536–623 applied (592 eumque included), gen-orig-fixes 1–3 applied to text/orig/GEN. GENESIS AUDITED. Tests OK. Next: Exodus.
- ~01:07 window 86% (resets 03:30): Exod r1 (1–4) launched alone; next reader only if usage allows (~one per hour).
- Exod r1 (1–4): 51 rows, no slips; 2:23 spatium, 3:3 quānam. 2:22 note reworded by the reader (ex Græcō → ut Vulgāta): rejected, ex Græcō is Castellio's G.…H. mark (approved note); row reset. Edge: 1:6, 2:5, 2:15, 4:7, 4:22.
- 01:13 window 91%: one more reader (Exod 5–8) at ~02:15, then pairs from the 03:30 reset.
- 02:14 window 93%: Exod r2 (5–8) launched. Next pair at the 03:30 reset.
- Exod r2 (5–8): 56 rows, no slips; 6:12 nēdum, 8:18 Magī; 6:20 note kept. 7:8–12 verse move (edge; check word order on processing, ruling 7C). Edge: 5:17, 8:9, 8:28 replies to reported speech; 6:13/14, 8:25/26 breaks; ¶ 5:12, 8:15; 6:6.

## 03:30 UTC 2026-12-12: new window
- Exod r3 (9–12), r4 (13–16) launched at the reset. Pairs every 30 min.
- Exod r4 (13–16): 59 rows (13 edge), no slips, no notes. 1738 commas restored 15:25, 16:9, 16:31. Edge: paragraphs 13:8, 14:10, 14:19, 14:30, 15:25b, 15:27, 16:4, 16:27; 13:20–21, 14:28–29 joins; 13:17; 14:20.
- Exod r3 (9–12): 72 rows (13 edge), no slips; 10:9, 10:24 majōr-. 12:5 *annulus* (yearling?): 1738 (leaf 125, crop 1738-exod12-5.jpg) and 1573 (MDZ canvas 66 search) both print annulus: Castellio's own word, no change. Edge: 9:26, 11:7 Cum-clauses joined; colons 9:17, 11:4, 12:43; ¶ 9:22/23, 10:3, 12:34, 12:50; 10:19.
- ~04:00 Exod r5 (17–20), r6 (21–24) launched.
- Exod r5 (17–20): 53 rows (13 edge), no slips/notes; ¶ 17:14, 19:14, 20:21; the Decalogue one paragraph per commandment, the speech reopened “ (rule card: new section of a law). Edge: 20:13–16 one-liners, 20:21, 19:9, 19:22, 17:7, 18:24, 18:27; replies to reported speech 17:4, 18:9, 20:20.
- Exod r6 (21–24): 65 rows, no slips. Notes proposed (edge): 21:13 forte fortūnā (Hebrew: God put him in his hand), 22:28 Magistrātuī (Hebrew אֱלֹהִים). Edge: parens → commas 23:11, 23:15, 24:10; one-line law paragraphs 21:2, 21:16–17, 23:4, 23:6, 24:15; ¶ 24:8 left out; 24:12.
- ~04:30 Exod r7 (25–28), r8 (29–32) launched.
- Exod r7 (25–28): 45 rows, no slips/notes; 28:36 \p. 28:24 argenteas catenulas (Hebrew and v14 gold): 1573 too (MDZ search), Castellio's own; a material, no note by the brief (Gen 44:2 aureum has one, approved earlier: mention to Nathan). Edge: 25:1 sīc locūtus est, comma vs colon (book-wide); 26:26; NRSVue breaks 26:26, 28:39, 28:40 not taken.
- Exod r8 (29–32): 63 rows, no slips; capitals mid-sentence (vs 1738) fixed 29:22–23, 29:43–46, 30:20–21, 30:23–24. Notes proposed (edge): 32:25 spoliātum ōrnāmentīs (Hebrew let loose; Vulgate nudatus), 32:29 Expiāte (Hebrew fill your hands). Edge: parens 29:22, 30:33 (32:25 kept); 29:43, 31:11 verse-final; 32:1, 32:23 quid.
- ~05:00 Exod r9 (33–36), r10 (37–40) launched: the last of Exodus.
- Exod r10 (37–40): 36 rows, no slips; 38:23 Daniā (also 31:6, 35:34: add on processing). 40:20 aræ: 1573 prints *are* too (MDZ search): shared reading, the approved note (Hebraicē הָאָרֹן, ‘arcæ’) stays. Edge: verse-final colons before connective relatives 37:14, 37:18, 38:13; 38:18; 39:14; 39:15 (1738 ¶ only); 40:12 break in God's speech.
- Exod processed: exod-audit.md 572 items / 780 lines (36:26 deletion line added by hand, after 36:25's range); items 1–453 applied, tests OK. Moves 7:8–12, 36:3–6, 36:25–34 word order SAME; 36 tried on scratch. Edge 454–572 (119) wait, Claude recommends all. exod-orig-fixes.md: 33:1 lactc → lacte (page leaf 147 reads lacte; the read lines had miscorrected it), waits.
- 2026-12-12: Nathan "Accept them" (decision 100): exod-audit edge 454–572 applied, exod-orig-fixes applied to text/orig/EXO. EXODUS AUDITED. Tests OK; gold has Exod.36.25-26. Next: Leviticus.
- 2026-12-12: decision 101 (Nathan's rulings on the Gen/Exod edge questions): gen-exod-audit-rulings.md (19 items) and gen-orig-eumque.md applied; brief and style-rules updated (speech colon, replies to reported speech, laws grouped, parentheses, material notes). Tests OK.

## 2026-12-12 ~09:20 UTC: Leviticus (Nathan: "Start Leviticus, pacing yourself to not use more than 19% quota per hour")
- Window 26% (resets 13:50). Lev r1 (1–4) launched. Blocks: 1–4, 5–8, 9–12, 13–16, 17–20, 21–24, 25–27. One reader at a time, usage checked before each launch (≤19%/h).
- Lev r1 (1–4): 23 rows, no slips/notes; ¶ 2:4, 2:11, 2:14, 3:6 (1738+NRSVue), 3:12 (NRSVue). 4:28 caprum fēminam integrum: Castellio's (caper fēmina), reads: no change. TODO: verse boundaries a clause off the Hebrew/KJV at 3:3–5, 3:9–10, 3:14–16, 4:8–9 (no rows written): moves under 7C, to do on processing (check KJV + word order). Edge: 2:1.
- ~09:46 window 47% (+21% in 25 min, over budget; other processes may be running too): holding. Next check ~10:40; launch Lev r2 (5–8) only if usage ≤ 26% + 19%/h × elapsed.
- ~10:36 window 59% with no reader of mine running (others use ~14%/h): still over the 19%/h line (budget ~50%); holding. Next check ~11:30.
- ~11:26 window 64% (budget ~66%): Lev r2 (5–8) launched (told to write verse-move rows itself).
- Lev r2 (5–8): 37 rows, no slips/notes; ¶ 7:37, 8:10, 8:30. Six formula verses (5:14, 6:8, 6:19, 6:24, 7:22, 7:28) folded into the next verse around an inquit: no moves possible (the speech and its inquit cannot split). Edge: 5:1–4 ; between sī members, 6:4, 6:20, 7:35 break.
- ~11:57 window 69% (budget ~75%): Lev r3 (9–12) launched.
- Lev r3 (9–12): 58 rows, no word slips; verse moves 10:7–9, 11:23–24, 12:1–2 (edge, check word order). 10:15 receptitium: 1573 prints it too (and elsewhere, beside exceptitium): Castellio's own word, no change. Edge: 10:6 nē tondēte note?, 9:24/10:2 commas, 10:9–10, 11:32, 12:5, capital after a new . before et/-que (9:22, 11:11).
- ~12:27 window 73% (budget ~85%): Lev r4 (13–16) launched. Next at the 13:50 reset: r5 (17–20), then r6, r7.
- Lev r4 (13–16) done: 88 rows, one edge move 14:56/57 (check word order), four edge paragraphs (13:59, 14:23, 15:27→28, 15:31). Open question for processing: a note on Azazel (16:8, 10, 26; Castellio *ēmissītiī* / *caprum līberum*). 13:19 *rubricans*, 13:32 *neqne* are 1738 misprints already corrected in the edited text.
- ~12:57 window 76% (budget ~94%): Lev r5 (17–20) launched. Next: r6 (21–24) after a usage check.
- Lev r5 (17–20) done: 41 rows; edge move 20:24/25 (check word order); proposed note 19:20 *verberibus* (Hebrew בִּקֹּרֶת obscure; edge); edge paragraph 19:30. 17:15 print repeats *aqua lauator*; edited *ita pūrgātor* already settled, no change.
- ~13:28 window 78%: Lev r6 (21–24) launched. Next: r7 (25–27) after a usage check.
- Lev r6 (21–24) done: 63 rows; edge move 22:8–9 *Jōva sum* (1738 ¶ and colon tie it to 9; check); edge 22:15–16, 21:14–15, brackets 22:29, 22:31, 24:11. To check: 24:6 *in ārā pūrā* for the table (Exodus *mēnsam*); maybe a note under ruling 101 (material/furnishing contradiction close by?).
- ~13:58 window reset, 4% (new window to 18:50): Lev r7 (25–27) launched, the last block. Then process Leviticus.
- Verse moves checked, all SAME ORDER: 10:7–9, 11:23–24, 12:1–2, 14:56–57, 20:24–25, 22:8–9. Added to r1 (edge, slip): 3:3–5, 3:9–10, 3:14–16 (with r1 3:14 comma), 4:8–9, all SAME ORDER. 24:6 *in ara pura*: 1573 the same (MDZ search *senas*), Castellio's own; no note (ruling 101: no contradiction close by).
- Lev r7 (25–27) done: 65 rows. 25:22 *feretis* → *serētis*: 1738 leaf 183 line 14 prints ſeretis (crop 1738-lev25-22), 1573 ſeretis; raised to high; printed-text fix in lev-orig-fixes.md (waits for Nathan). 11:28: reader's *cadāver* restored to *cadāvera* (print *cadauera*).
- lev-audit.md built: 384 items, 533 Apply lines ok. Items 1–330 applied (449 lines; gold rebuilt; tests OK). Edge 331–384 with Claude's recommendation (accept all except 374–375; 19:20 note line dropped) for Nathan.
- Nathan "Accept them": lev-audit items 331–373, 376–384 applied (81 lines); 374–375 rejected (22:8–9 keeps *Jōva sum* in 9); lev-orig-fixes applied (25:22 *seretis*). Tests OK. Leviticus audited (decision 102).

## Numbers

- 2026-12-12 Nathan: "Start Numbers". `audit Num`: flags (after ? 15, name 47, note 3, paren 16, trace 1), 36 packets. Window 16% (resets 00:00 UTC): r1 (1–4) launched. Blocks of four chapters, nine readers, one at a time at ≤19%/h.
- Num r1 (1–4) done: 37 rows, no slips, census numbers match the Hebrew. Claude: 4:7 *apposititiōrum* → *appositītiōrum* (W appositīcius; Exodus has appositītium); row id 4:38 → 4:38-41 (the USFM range; the packet ran the span on to 4:49). TODO at processing: *apposititiōs* short i in 1KI 7:48, 1SA 21:6, 2CH 4:19, MAT 12:4, MRK 2:26, LUK 6:4 (settled books; a separate proposal). Edge: 1:20, 2:17, 3:13, 3:18, 4:15. ~19:18 window 20%, over the line; r2 waits.
- ~19:38 window 27% (others ~20%/h with none of mine running): r2 held.
- ~20:08 window 27% (flat for 30 min): r2 (5–8) launched.
- Num r2 (5–8) done: 38 rows, no slips or notes; chapter 7 numbers match the Hebrew. Edge moves 5:16–17, 8:20–21 (check order). 6:3 *bibtto*: 1738 leaf 193 line 30 prints it (crop 1738-num6-3), a misprint kept in text/orig; edited *bibitō* right. Reader left 5:14 colon, 5:17 *quod*, 7:8 commas unchanged.
- ~20:13 window 30% (14%/h over the last hour): r3 (9–12) launched.
- Num r3 (9–12) done: 66 rows; note 10:6 raised to high (1738 G. L. … H. present; reworded to the house form); edge move 12:9–10; *depsitītiōs* 11:8 right (W depstīcius). Edge: 10:30, 11:12–13, 11:24, 11:26, 11:27, 12:10.
- ~20:20 window 32% (12%/h over the last hour): r4 (13–16) launched.
- Num r4 (13–16) done: 77 rows; 13:32 *cōnsūmptrīcem* raised to high (M cōnsūmptrīx); note 14:38 (Hebrew חָיוּ, Castellio *erant*; 1573 the same, his own) edge; no G.…H. marks; numbers match. Edge: 13:30, 14:10, 15:11, 16:14 (!).
- ~20:26 window 35% (~13%/h): r5 (17–20) launched.
- Num r5 (17–20) done: 42 rows, no slips or notes; numbers match; no G.…H. marks. Edge: 17:12–13, 20:18, 20:27. Open: no inner quotes for the nested law-speech 18:26–32, 19:2–22 (as the NRSVue; consistent with Lev).
- ~20:31 window 39% (~13%/h): r6 (21–24) launched.
- Num r6 (21–24) done: 67 rows (14 edge); boundary moves 21:13–16, 21:18–19, 22:23–24, 24:3–4 (check order); no notes, no G.…H. marks; numbers match. Edge: 22:4, 23:15, 23:23, 24:23, 22:28?
- ~20:37 window 49% (22%/h over the last hour): r7 held 30 min.
- Num verse moves so far all SAME ORDER: 5:16–17, 8:20–21, 12:9–10, 21:13–16, 21:18–19, 22:23–24, 24:3–4.
- ~21:07 window 59% (+10 in 30 min from others alone; 32%/h over the last hour): r7 held to the 00:00 UTC reset.
- ~23:17 window 64% (reset in 42 min): Nathan said continue now; r7 (25–28) launched.
- ~23:20 Nathan: launch r8 and r9 now too; r8 (29–32), r9 (33–36) launched.
- Num r7 (25–28) done: 50 rows, 4 edge (25:3, 26:5–6, 28:24); no slips, numbers match. Open: 27:18 colon before inquit, 27:1 anacoluthon.
- apposititius-macron.md written (6 settled verses, short i → ī as Exodus; Gospels form is Nathan's 2019): waits for Nathan.
- Num r8 (29–32) done: 47 rows; no slips, numbers match; edge 31:32 (para), 32:17 (paren).
- Num r9 (33–36) done: 47 rows; slip edge 34:7 septentriōnālis→-ī; moves 35:20–21, 35:32–33; edge 33:8, 33:10, 35:13, 35:29, 33:55, 35:11.
- Num 34:7 septentriōnālis: 1573 prints ſeptentrionalis too (MDZ); kept, row reduced to para/high.
- Num: items 1–415 applied (580 lines ok, tests OK); 35:32–33 edited to keep ; and lower-case nē; edge 416–471 wait for Nathan (recommend all but 459, 28:24 brackets).
- Nathan accepted (2026-12-12 "Accept them"): Num edge 416–471 except 459 applied (91 lines); apposititius-macron.md applied (6); forms.tsv 1Kgs/1Sam updated; HUMAN.md row 104 (103 is Wisdom's). Numbers done.

## Deuteronomy

- 2026-12-13 ~00:25 UTC: Nathan "Start Deuteronomy". Flags: after ? 4, name 8, note 6, paren 19, trace 8; 34 packets. Blocks: r1 1–3, r2 4–6, r3 7–10, r4 11–14, r5 15–19, r6 20–24, r7 25–28, r8 29–31, r9 32–34. Window 7%: r1 launched.
- Deut trace flags all checked on 1738 crops (sources/archive/crops/1738-deut*.jpg): 4:14 posſeſſi-/nem, 8:2 haberitis, 9:6 iuſtititiam, 16:11 collocandc, 18:18 cis, 22:16 calumnietnr, 23:7 abhorrerote, 23:18 mrcedem: all printed so; misprints kept in text/orig (decision 58), the edited text already right.
- Deut r1 (1–3) done: 63 rows; no slips/notes; edge: moves 1:35–36, 2:18–19, 2:20–21, 2:23–24 (check order); quote 2:19–20 (God's speech kept open over 2:20–23?); 1:24, 1:37, 3:26 commas; tum…tum commas removed (rule 4B; Num 3:13 kept one, left). 3:25 suō veniam: 1738 and 1750 print it; 1573 OCR has no hit; left as Castellio's, mention to Nathan.
- ~00:35 window 15%: r2 (4–6) launched.
- Deut r2 (4–6) done: 61 rows; moves 4:45–49 SAME ORDER; Decalogue a ¶ each (5:8–21, “ reopened, as the USFM quotes God there); edge 4:9–10, 5:32–33, 6:1–2 joins, 4:23 ¶, 4:34 ?, 4:41, 5:14.
- ~00:37 window 19% (+12 in 12 min): r3 held ~25 min.
- ~01:01 window 20% (+1 in 25 min): r3 (7–10) launched.
- Deut r3 (7–10) done: 53 rows; no slips/notes; edge 9:22 ¶. 9:15 dēscendere (after revertī): 1738 leaf 238 (crop 1738-deut9-15) and 1573 (MDZ) both print descendere: Castellio's own, kept.
- ~01:12 window 23%: r4 (11–14) launched.
- Deut r4 (11–14) done: 40 rows (7 edge): 11:4–5 join across 1738's full stop; ¶ 11:16, 12:17, 14:19 (1738), 11:13, 12:13 (NRSVue). No slips/notes.
- ~01:10 window 28% (21 in 45 min): r5 held ~25 min.
- ~01:36 window 34% (+6 in 25 min from others alone, ~14%/h): r5 held ~25 min more.
- ~02:01 window 40% (others ~14%/h alone): r5 (15–19) launched; one reader an hour keeps the total near 19%/h.
- Deut r5 (15–19) done: 60 rows; moves 15:1–2, 16:16–17, 19:17–18, 19:20–21; ¶ 18:3, 18:6, 19:4, 19:8; edge 16:16 ¶, 15:7.
- ~02:54 window 44% (+4 in the last hour): r6 (20–24) launched.
- Deut r6 (20–24) done: 79 rows (33 edge); moves 20:16–17, 21:3–4, 21:6–7, 21:22–23, 22:18–19, 24:3–4; law ¶s on NRSVue; 24:1 scrībitō no note (Vulgate and KJV read it so).
- ~03:00 window 47%: r7 (25–28) launched.
- Deut r7 (25–28) done: 81 rows (12 edge); moves 26:10–11, 26:13–14, 27:9–10, 28:63–64, 28:65–66 (66's \p dropped), 28:28–29 joined; all SAME ORDER.
- ~03:06 window 49%: r8 (29–31) launched.
- Deut r8 (29–31) done: 42 rows; moves 30:9–10, 31:14–15; edge 29:17–18, 29:23.
- ~03:10 window 52% (12%/h over the last 70 min): r9 (32–34) launched.
- Deut r9 (32–34) done: 36 rows; moves 32:20–21, 32:32–33; notes 32:8, 32:43, 33:8 kept; edge 33:29 ?, 34:10–11.
- Deut: items 1–412 applied (586 lines ok, tests OK); 23:20 ambiguous Apply line fixed (nē fēnerātō;); edge 413–515 wait for Nathan (recommend all).
- Deut: edge 413–515 applied (162 lines ok, tests OK; Nathan 2026-12-13 "Accept them"); HUMAN.md row 105. Deuteronomy done.

## Joshua

- 2026-12-13 ~09:50 UTC window 69% (resets 11:00): flags and 24 packets built (after ? 1, name 38, note 2, paren 19, trace 10). Readers: r1 1–4, r2 5–7, r3 8–10, r4 11–14, r5 15–17, r6 18–20, r7 21–22, r8 23–24. r1 launched.
- Josh trace flags (10): all documented in josh-orig.md / josh1-24-stage2.md (1738 misprints read on the page; 7:12–13 sacrilegum = 1573, chosen); nothing new.
- Josh r1 (1–4) done: 42 rows (40 high, 2 edge: 2:1 cum…tum commas, 4:14 \p); no slips, no notes; boundaries 3:16/17, 4:10/11, 4:12/13 left (would split sentences).
- ~09:53 window 78%: r2 (5–7) launched; r3 after the 11:00 reset.
- Josh r2 (5–7) done: 42 rows; no slips, no notes, 6:23 note kept; edge 5:5 brackets, 6:8 and 6:27 \p, 7:8–9 ?, 7:24 list; boundaries 7:2/3, 7:16–18 left.
- ~09:59 window 85% (16% in ~10 min, other processes too): wait for the 11:00 reset before r3.
- ~11:03 window 0% (reset): r3 (8–10) launched.
- Josh r3 (8–10) done: 65 rows; no slips, no notes; edge 8:10/11 stop, 9:27, 10:6, \p at 10:28, 31, 33, 34, 36, 38.
- ~11:08 window 6%: r4 (11–14) launched.
- Josh r4 (11–14) done: 33 rows; slip 11:20 Jōvā → Jōva (subject; 1738 Ioua; as 11:23), confirmed; counts match; edge 11:16, 12:6, 13:10–11, 13:14, 13:21, 14:11.
- ~11:12 window 9%: r5 (15–17) launched.
- Josh r5 (15–17) done: 18 rows; no slips; 16:10 note kept; ten counts match; edge 17:15 sīquidem.
- ~11:15 window 11%: r6 (18–20) launched.
- Josh r6 (18–20) done: 29 rows; no slips; counts match; edge move 18:18–19 (SAME ORDER), 18:8, 19:9 brackets, 19:16.
- ~11:19 window 15%: r7 (21–22) launched; r8 after ~12:05.
- Josh r7 (21–22) done: 32 rows; moves 21:13–14 (Lebnam), 21:21–22 (Gazer); counts match; 21:36–37 present (1738); edge 22:25, 22:27.
- ~12:04 window 17%: r8 (23–24) launched.
- Josh r8 (23–24) done: 25 rows; no slips; numbers match; note proposed 23:5 (edge, tense); edge 23:14, 24:9.
- Josh: proposals built (285 items, 431 Apply lines, all ok); items 1–245 applied (351 ok, tests OK); edge 246–285 wait for Nathan (recommend all).
- Josh: edge 246–285 applied (78 lines ok, tests OK; Nathan 2026-12-13 "Accept them"); HUMAN.md row 106. Joshua done.

## Judges

- 2026-12-13 ~14:03 UTC window 59% (others used ~40% since 12:04; resets 16:00): flags and 21 packets built (after ? 7, name 4, note 3, paren 10, trace 4; the four trace flags documented: 4:4 conjūnx approved rule, 9:43, 19:9, 20:23 misprints in judg-orig.md). Readers: r1 1–3, r2 4–5, r3 6–7, r4 8–9, r5 10–12, r6 13–15, r7 16–18, r8 19–21. r1 launched.
- Judg r1 (1–3) done: 44 rows; slip 1:27 Jeblamenses → Jeblamēnsēs; edge 3:18–19 move, 1:7, 1:31, 2:14, 2:20, 3:8, \p 2:11, 3:16, 3:24; the conjunction rule (style-rules l.112) covers et/sed too.
- ~14:07 window 65%: r2 (4–5) launched.
- Judg r2 (4–5) done: 34 rows; slip 5:5 Sīnā → Sīna (subject); edge 4:7 Jābīniī → Jābīnis (1738 iabinii; elsewhere Iabinem, Iabine, dat. Iabini), move 4:14–15, 5:7, 5:16, 5:30.
- ~14:12 window 68%: r3 (6–7) launched.
- Judg r3 (6–7) done: 48 rows; no slips, no notes; numbers match; edge 6:35 inline \p, \p 7:2, 7:4, 7:19, 7:10 commas.
- ~14:18 window 70%: r4 (8–9) launched.
- Judg r4 (8–9) done: 60 rows; no word slips; numbers match; moves 9:7–8, 9:32–33; edge 8:11, 8:27, 8:28, 8:33, 9:4, 9:6, 9:47.
- Judg moves 3:18–19, 4:14–15, 9:7–8, 9:32–33: SAME ORDER. ~14:23 window 74%: r5 (10–12) launched; r6 after ~15:05.
- Judg r5 (10–12) done: 40 rows; slip 11:1 Galaadī → Galaādī (as Galaādō, -us, -um); the same Galaadī 8× more in Num, Deut, Josh, 1 Chr: a cross-book proposal to make after Judges; edge \p 10:10, 10:17, 11:40, 12:7, 11:7 ?.
- ~14:29 window 78%: wait until ~15:05 for r6.
- ~15:06 window 89% (others used 11% while idle): wait for the 16:00 reset before r6.
- ~16:03 window 0% (reset): r6 (13–15) launched.
- Judg r6 (13–15) done: 41 rows; no slips; numbers match; notes 14:15, 15:19 kept; edge 13:16–17, 13:21, 15:6, 15:14.
- galaadi-macron.md drafted (8 settled Galaadī → Galaādī; 8 ok).
- ~16:08 window 3%: r7 (16–18) launched.
- Judg r7 (16–18) done: 39 rows; no slips; numbers match; 18:2 note kept; 18:30 Mōsis nepōs (main Hebrew), no note; edge \p 16:29, 17:6.
- ~16:13 window 5%: r8 (19–21) launched.
- Judg r8 (19–21) done: 40 rows; no slips; numbers match; move 20:11–12 (SAME ORDER over 11–13); 20:23 Iouam audiuissent also in 1573 (MDZ search), Castellio's own, kept.
- Judg: proposals built (345 items, 545 Apply lines, all ok); items 1–298 applied (450 ok, tests OK); 11:7 narrowed (? kept, reported rhetorical question); edge 299–345 wait for Nathan (recommend all), with galaadi-macron.md.
- Nathan: "Accept them": edge 299–345 applied (94 ok); galaadi-macron.md applied (8 ok; gold rebuilt Num, Deut, Josh, 1Chr); Num.forms.tsv rows 26:30, 27:1, 36:1 → Galaādī; Decision lines filled; tests OK (245); HUMAN.md row 108. Judges done.

## Ruth

- ~21:52 window 4%: flags built (name 2, note 1, paren 2, trace 1; 4 packets); r1 (1–4) launched.
- r1 done: 55 rows, all high; no slips; printed 3:2 pull is, 1:15 etNoemis, 3:7 QuumqueBoozus seen on leaves 319–320, kept (decision 58); 2:14 mid-verse indent left; 3:16 note kept.
- Proposals built (55 items, 91 Apply lines, all ok); all applied; tests OK; HUMAN.md row 110 (109 taken by Sirach). Ruth done.

## 1 Samuel

- ~22:06 window 13%: flags built (after ? 25, name 15, note 13, note opening 5, paren 19, trace 9; 31 packets, 603 KB). Plan: 11 readers (1–3, 4–6, 7–9, 10–12, 13–14, 15–16, 17–18, 19–21, 22–24, 25–26, 27–31), one at a time, paced 19%/hour.
- ~22:08: r1 (1–3) launched.
- 1Sam r1 (1–3) done: 54 rows (4 edge: 1:12 \p, 2:26, 2:34, 3:17); no slips; numbers match; 2:8 note kept.
- ~22:14 window 17%: r2 (4–6) launched.
- 1Sam r2 (4–6) done: 36 rows (5 edge: 4:18, 4:20, 5:8, 6:13 \p, 6:20 ? kept); no slips by the reader; 5:6 note kept; 6:19 50,070 = Hebrew.
- Claude: 4:18 *in deorsum* (1738) vs 1573 MDZ OCR "de ſella in dorſum delapſus" and Wikisource *in dorsum*; Hebrew backward → slip *in dorsum*, to add to the proposals; record in docs/editions.md.
- ~22:20 window 20%: r3 (7–9) launched.
- 1Sam r3 (7–9) done: 37 rows (3 edge: 7:12 \p, 9:20 colon, 9:26 mid-verse \p at 1738 indent); no slips; 7:3, 9:24, 9:26 settled right against Wikisource.
- ~22:26 window 22%: r4 (10–12) launched.
- 1Sam r4 (10–12) done: 48 rows (6 edge: 10:5, 10:19, 12:6 brackets→commas, 10:20 \p, 10:24, 12:3 indirect questions); slip 10:5 cytharā→citharā (also Neh 12:27 cytharīs, cross-book); 12:11 note kept.
- ~22:34 window 28% (19%/h line from the 21:50 reset reaches 28% at ~23:18): wait.
- cithara-spelling.md drafted (Neh 12:27 cytharīs → citharīs; 1 ok).
- ~23:17 window 34% (others used 6% while idle; line reaches 34% ~23:37): wait.
- ~23:37 window 34%: r5 (13–14) launched.
- 1Sam r5 (13–14) done: 51 rows (5 edge: 13:19, 14:21 brackets, 14:29–30 question, 14:36/37 \p, 14:52 \p); no slips; notes 13:1, 13:17, 14:41, 14:49 kept, 14:51 note moved before the stop (high).
- ~23:46 window 37%: r6 (15–16) launched.
- 1Sam r6 (15–16) done: 40 rows (7 edge: 15:10, 15:17, 15:22, 15:23, 15:34 \p, 16:6 \p, 16:21); no slips; 15:4 = Hebrew.
- ~23:52 window 39%: r7 (17–18) launched.
- 1Sam r7 (17–18) done: 47 rows (7 edge: \p 17:19, 17:51, 18:6, 18:30; 18:8 \m→\p; 17:34, 17:45 commas); no slips; 17:46 conpingit = 1573 côpingit (MDZ search), kept; notes 17:12, 17:43, 17:50 kept.
- ~23:55 window 42%: wait to ~00:03.
- ~00:04 window 42%: r8 (19–21) launched.
- 1Sam r8 (19–21) done: 56 rows (6 edge: 19:17, 20:21, 20:24, 20:27 \p, 20:30 !, 21:7 \p); slips 19:19 nūntiāta→nūntiātā (abl. abs.), 21:4 sī modō→sī modo (24× elsewhere); 21:1 note kept.
- ~00:12 window 45%: r9 (22–24) launched.
- 1Sam r9 (22–24) done: 50 rows (edge 22:14, 23:13 \p, 23:25; brackets kept 23:22, 23:26); slip 23:2 vīctūrum→victūrum (vincō). Claude: all vīct- forms surveyed: only 1Sam 17:9 vīctum, 17:50 vīctum, 23:2 are from vincō; the rest vīvō/convīvō, right. 17:9, 17:50 to add to the proposals. 22:20 note kept; 24:10 fēcerat already left as printed.
- ~00:20 window 48%: r10 (25–26) launched.
- 1Sam r10 (25–26) done: 51 rows (9 edge); slips 25:10 is nē→isne (1738 prints *is ne*), 25:12 repetitō→repetītō; 26:7 ostendunt: Claude read leaf 352 l.26 enlarged: *offen-* (ff ligature), 1573 *offendunt* (MDZ search) → slip in the edited text, read lines corrected, 1sam-orig-fixes.md drafted (waits for Nathan). 22:8 servī meī = 1573 *serui mei* (MDZ), kept.
- ~00:27 window 52%: wait to ~00:34.
- ~00:34 window 52%: r11 (27–31) launched.
- 1Sam r11 (27–31) done: 69 rows (8 edge); slip 28:14 pænula→pænulā; no notes; 28:6 clāritātem left lowercase (Ezra 2:63 and Neh 7:65 lowercase; 14:41 a prayer naming them); 28:3 left.
- Claude: 4:18 (r2) set to slip in dorsum + ; high; 17:9 and 17:50 (r7) vīctum→victum added; docs/editions.md 1 Samuel section updated.
- 26:7 (r10) set high after the page check. Proposals rebuilt: 539 items (907 Apply lines, all ok); items 1–478 applied (769 ok; gold rebuilt; tests OK). Edge 479–539 (61, 138 Apply lines, all ok) wait for Nathan (recommend all), with 1sam-orig-fixes.md (26:7) and cithara-spelling.md (Neh 12:27).
- Nathan: "Accept them": edge 479–539 applied (138 ok); 1sam-orig-fixes.md applied to text/orig/1SA.usfm (1 ok); cithara-spelling.md applied (Neh; 1 ok); Decision lines filled; tests OK; HUMAN.md row 111. 1 Samuel done.

## 2 Samuel

- ~13:05 window 0% (reset 12:30): flags built (after ? 7, name 5, note 22, note opening 9, paren 28, trace 4; 24 packets, 514 KB). Plan: 11 readers (1–2, 3–4, 5–7, 8–10, 11–12, 13–14, 15–16, 17–18, 19–20, 21–22, 23–24), one at a time, 19%/h; brief in the scratchpad (brief_2sam.md).
- r1 (1–2) launched.
- 2Sam r1 (1–2) done: 35 rows (2 edge: 1:19, 2:4 \p); no slips; 2:8 note kept. No Wikisource for 2 Samuel: brief changed to report odd words with leaf/line for Claude.
- ~13:11 window 9%: r2 (3–4) launched.
- 2Sam r2 (3–4) done: 37 rows (8 edge: \p 3:2, 3:26; brackets 3:6, 4:10; 3:18, 3:34, 3:35–36); no slips; 4:5 *in cubile meridiabatur* = 1573 (MDZ search), kept; 4:4 note moved before the stop.
- ~13:16 window 13%: r3 (5–7) launched.
- 2Sam r3 (5–7) done: 42 rows (6 edge: brackets 5:2, 7:7, 7:11; \p 5:13, 6:17; 6:20 !); no slips; 6:6 note kept; 7:23 Quam left.
- ~13:22 window 16%: r4 (8–10) launched.
- 2Sam r4 (8–10) done: 34 rows (3 edge: brackets 8:5, 10:8; 9:7 new sentence); no slips; 8:13 note checked: added in the notes pass after the edition list (2sam1-24-edition.md l.38 named it among those left out), accurate on Syrī; the L.-marked Gebel clause has no note, left (not a slip).
- ~13:26 window 21%: wait to ~13:36.
- ~13:37 window 22%: r5 (11–12) launched.
- 2Sam r5 (11–12) done: 35 rows (edge \p 11:2, 11:22; 12:9); 12:10 *absutūrum*: Claude read leaf 368 c1 l75: *abfu-|turum* (f), → *abfutūrum* high; read lines corrected; 2sam-orig-fixes.md drafted (waits for Nathan); 1573 not found by search. Notes 11:21, 12:31 kept.
- ~13:45 window 25%: r6 (13–14) launched.
- 2Sam r6 (13–14) done: 53 rows (7 edge: new sentence 13:12, 14:8, 14:21; \p 13:37, 14:4, 14:25; brackets 14:30); no slips; 14:9, 14:10 Castellio's; notes 14:27, 14:30 kept; 14:1 chapter opens inside the 13:39 sentence: left (the chapter division).
- ~13:48 window 27%: wait to ~13:55.
- ~13:55: r7 (15–16) launched.
- 2Sam r7 (15–16) done: 43 rows (6 edge: 15:6 \p, 15:27, 16:3, 16:1, 16:13, 16:17); no slips; 15:23 silvam printed; 15:7 quattuor (no note; considered in phase 2, 2sam-notes-candidates.md l.148, 417).
- ~14:01 window 30%: r8 (17–18) launched.
- 2Sam r8 (17–18) done: 42 rows (14 edge, mostly \p); no slips; 17:13 ēverriculābimus printed; 17:25 note kept.
- ~14:06 window 32%: r9 (19–20) launched.
- 2Sam r9 (19–20) done: 59 rows; slips 19:23 Semei→Semeī (dat.), 19:40 Chamaamō, 20:14 Beriēnsibus; edge 19:2 victōriā … conversā (abl. abs.?) and 8 others.
- ~14:11 window 36%: wait to ~14:24.
- ~14:34: r10 (21–22) launched.
- 2Sam r10 (21–22) done: 36 rows (9 edge); slip 22:11 cherubo→cherubō (abl., as Ps 18:10); no \b in the song (none in 2 Samuel).
- ~14:38 window 43%: wait to ~14:46.
- ~14:46: r11 (23–24) launched.
- 2Sam r11 (23–24) done: 24 rows (edge \p 23:11, 23:20, 24:14 and 6 punct); no slips; 23:30 *a flumine Gaa* = 1573 (MDZ search; also 1 Chr 11:32 *Gaa* in 1573), kept; notes 23:8, 23:11, 24:1 kept.
- 2Sam proposals: 439 items (734 Apply lines, all ok); items 1–367 applied (574 ok; gold rebuilt; tests OK); edge 368–439 (72) wait for Nathan (recommend all), with 2sam-orig-fixes.md (12:10).
- Nathan: "Accept them": edge 368–439 applied (160 ok); 2sam-orig-fixes.md applied to text/orig/2SA.usfm (1 ok); Decision lines filled; check --all 728 already, 6 missing (superseded); tests OK; HUMAN.md row 115. 2 Samuel done.

## 1 Kings

- 2026-12-14 ~16:00 UTC: Nathan "Start 1 Kings". Flags: after ? 3, name 6, note 8, note opening 4, paren 24, trace 8; 22 packets. Window 81% (resets 17:30; last-hour rule, up to ~98%). Readers: r1 1–2, r2 3–5, r3 6–7, r4 8, r5 9–10, r6 11, r7 12–13, r8 14–16, r9 17–18, r10 19–20, r11 21–22.
- ~16:05: r1 (1–2) launched.
- r1 (1–2) done: 59 rows; slip 1:25 *Adōniamque* → *Adōnīamque* (page 390/1/64 *Adoniamque*; the settled text has *Adōnī-* everywhere else); notes 2:12, 2:28 accurate; edges 1:51 comma, 2:7 *quippe quī* (style-rules 2.3 vs brief), 2:30 inline \p; 2:46/3:1 paragraph inside the sentence already decided in phase 2 (ch03 item 1, as 2 Sam 14:1): left.
- ~16:09 window 91% (r1 151k tokens; others running too): wait for the 17:30 reset.
- ~17:31 window reset (0%): r2 (3–5) launched.
- r2 (3–5) done: 46 rows; slips (macrons) 5:9 *obsequēris* (future), 5:16 *operīs* (dat. pl. of *operæ* after *præerant*); edges 3:19 brackets, 4:19 comma, 4:22 \p, 5:8 merged into 5:7 against 1738's indent; numbers 4–5 = Hebrew.
- ~17:38 window 7% (r2 171k tokens): next reader at ~18:14 (line 14%).
- ~18:14 window 16% (other sessions): wait to ~18:42 (line 23%).
- ~18:52 window 23% (others ~20%/h): waiting for the line.
- ~19:12 window 27% (line 32%): r3 (6–7) launched.
- r3 (6–7) done: 44 rows; 7:9 *dēfectīs* → *dēsectīs*: page 398/0/39 enlarged shows long ſ (*deſe-*), phase 1 misread; raised to high; read line corrected; 1kgs-orig-fixes.md written (waits for Nathan). 7:38 *singulæ singulīs*: page and 1573 both print it; row withdrawn, kept. Edges \p 6:37, 7:6, 7:51; 6:12; 7:18.
- ~19:30 window 38% (= line; others ~16%/h): wait to ~19:52.
- ~19:53 window 53% (others +15% in 22 min): wait to ~20:39 (line 60%).
- ~20:38 window 63% (line 60%): wait to ~21:11.
- ~21:11 window 76% (others ~25%/h, would reach ~100% by the reset alone): wait for the 22:30 reset.
- ~22:31 window reset (0%): r4 (8) launched.
- r4 (8) done: 44 rows (8 edge); no word slips; 8:53 *Domine Jōva* capital; 8:51 *tuus sunt populus* as printed (402/0/20), kept; numbers 8:63, 8:65 = Hebrew; edges \p 8:14, 8:27, 8:65, brackets 8:29, 8:65.
- ~22:37 window 7%: next at ~23:14.
- ~23:14 window 44% (others +37% in 37 min): wait to ~01:11 (line 51%), checking hourly.
- ~00:13 window 77% (others): wait for the 03:30 reset.
- Nathan: "Keep going, aiming for 99% usage before the reset" (line now ~20%/h, all sessions). ~03:32 reset (0%): r5 (9–10) launched.
- r5 (9–10) done: 42 rows (10 edge); no slips; numbers = Hebrew; 10:14–15 sentence joined (high); edges 9:11 brackets, 9:16, \p 9:25, 10:11, 10:23, 10:26, 9:28/10:8 commas, 10:5, 10:10; 10:29 reading (from/to the Hittite kings) without a note.
- ~03:39 window 6%: r6 (11) launched.
- r6 (11) done: 28 rows (3 edge); slip 11:24 *factāque* (abl. abs.); numbers = Hebrew; edges 11:2, 11:7, 11:26.
- ~03:41 window 9%: r7 (12–13) launched.
- r7 (12–13) done: 45 rows (4 edge); no slips; 12:18 note kept; edges 12:5 inline \p, 12:21 \p, 12:33 brackets, 13:20 new note (the word comes to the prophet who brought him back, Hebrew; Castellio to the man of God).
- ~03:47 window 13%: r8 (14–16) launched.
- r8 (14–16) done: 58 rows; slip 16:31 *scelerātē* (adverb); numbers = Hebrew; notes 15:2, 15:10 moved before the stop; edges 14:10 vs 16:7 (comma before acc.+inf. in apposition), \p 14:17, 14:29, 15:5, brackets 16:8, 16:9.
- ~03:54 window 18%: r9 (17–18) launched.
- r9 (17–18) done: 44 rows (10 edge); no slips; 17:13 *depsitītium* = 1738 (418/1/67) and the settled Exodus, Numbers, Hosea: kept; 18:18 *Baales*: 3rd decl. (Baalem, Baalis, Baalibus), so the plural is *Baalēs*; settled without the macron in Judg, 1Sam, 1Kgs, 2Chr, Jer (10 places): a cross-book file to go with the edges. Edges 17:14, \p 17:19, 18:3–4, \p 18:20, 18:28, 18:29 inline \p, \p 18:39.
- ~04:00: r10 (19–20) launched.
- r10 (19–20) done: 51 rows (9 edge); slip 20:21 *currūsque* (acc. pl.; page 422/1/82 *currusque*); 19:16 note kept; edges 19:3 inline \p, \p 19:11, 19:21, \p 20:7, 20:16, 20:19, 20:23, 20:14 three \p, 20:30.
- baales-macron.md written (10 items, 10 ok), for Nathan with the edges.
- ~04:07 window 30%: r11 (21–22) launched.
- r11 (21–22) done: 59 rows (17 edge); no slips; 22:30 note kept; 22:6 *dominō dante* left lowercase.
- Proposals: 1kgs-audit.md 517 items (862 Apply lines, all ok); items 1–445 applied (710 ok; gold rebuilt; tests OK). Edge 446–517 (72) wait for Nathan: recommend all but 447 (2:7 *quippe quī* keeps its comma, as all 9 in the audited books); with 1kgs-orig-fixes.md and baales-macron.md.
- Nathan, 2026-12-15: "Accept them". Edges 446, 448–517 applied (151 ok; 447 rejected); 1kgs-orig-fixes.md applied to text/orig/1KI.usfm (1 ok); baales-macron.md applied (10 ok; gold rebuilt for Judg, 1Sam, 1Kgs, 2Chr, Jer). Decision lines filled; tests OK (246); no doubled punctuation or \p. HUMAN.md row 118; editions.md 1 Kings audit line.

## 2 Kings

- 2026-12-15 ~14:44 UTC window 55%: flags (after ? 18, name 7, note 7, note opening 5, paren 14, trace 4), 25 packets. Brief from 1 Kings's (poetry 19:21–34, numbers, formulas consistent with 1 Kings, *quippe quī* comma). Readers: r1 1–2, r2 3–4, r3 5–6, r4 7–8, r5 9–10, r6 11–13, r7 14–15, r8 16–17, r9 18–19, r10 20–22, r11 23, r12 24–25.
- ~14:50: r1 (1–2) launched.
- r1 (1–2) done: 34 rows (6 edge); no slips; 2:7 *procul secundum eōs* = page 430/1/62, kept; numbers checked. ~14:49 window 62% (line 56%): wait to ~15:12.
- ~15:12 window 66% (others ~10%/h): r2 (3–4) launched.
- r2 (3–4) done: 50 rows (9 edge); no slips; 4:16 *mihi tuæ*, 4:35, 4:38 *pulpāmentum* as printed (433/0/24, 433/1/90, 434/0/5), kept; 4:27 *inquit; “nam* vs *inquit, “nam* needs one ruling (proposals step).
- ~15:36 window 70% (line 69%): r3 (5–6) launched.
- r3 (5–6) done: 50 rows (8 edge); no slips; 5:20 *parsit*, 6:27, 6:28 *comēssēmus* as printed, kept; 5:26 mark dropped as decided.
- ~15:52 window 73% (line 73%): r4 (7–8) launched.
- r4 (7–8) done: 34 rows (5 edge); no slips; numbers checked; 8:26 *Ambris* note kept (= 1 Kings).
- ~15:57 window 75% (line 74%): r5 (9–10) launched.
- r5 (9–10) done: 54 rows (12 edge); no slips; 9:8 *commīnctōrem*, 10:22 *æditimō*, 9:35, 10:30 *trinepōtēs* kept; 9:2 note kept.
- ~16:11 window 78% (line 78%): r6 (11–13) launched.
- r6 (11–13) done: 41 rows (8 edge); no slips; 13:14, 13:15 traces documented (draft-fixes 2–3); 12:20 *Jōzābārō*, 13:13 *Jōā*, 13:21, 11:6 as printed.
- ~16:16 window 80% (line 80%): r7 (14–15) launched.
- r7 (14–15) done: 32 rows (5 edge); no slips; 14:13 *Jōāchazī* printed (446/0/10) = settled 2 Chr 25:23 (where the Hebrew itself has Jehoahaz), kept; 15:12 *trinepōtēs* printed, = 10:30.
- ~16:21 window 82% (line 81%): r8 (16–17) launched.
- r8 (16–17) done: 34 rows (15 edge); no slips; 16:6 note kept; 17:35–38 chain of , under *præcēpit* (high): consider keeping ; at 17:37 at proposals.
- ~16:26 window 84% (line 82%; four readers left at ~2.5% each): r9 (18–19) launched.
- r9 (18–19) done: 44 rows; no slips; 18:14 *Lāchīm*, 18:21 *perforet*, 19:4 *Mīrum, nī audīvit* (= Isa 37:4), 19:29 *sēmentim* (i-stem acc.), 19:35 *subrēctum* (rule) as printed.
- ~16:31 window 87%: r10 (20–22) launched.
- r10 (20–22) done: 42 rows (10 edge); no slips; 21:18 *Manassī vītā dēfūnctō* (page 455/1/68 *Manassi*) to check.
- ~16:40 window 89%: r11 (23) launched.
- 21:18 *Manassī*: 1573 (search, OCR *Manafsi vita defuncto, & in hortis domus suæ, id est hortis Ozæ sepulto*) prints it too, against *Manasse* in its 11 other ablatives and 2 Chr 33:20: both printings agree, so Castellio's; kept.
- ~16:59 window 93%: r12 (24–25) launched (last).
- r11 (23) done: 24 rows (4 edge); no slips; 23:12 *pulverem illinc prōjectum cucurrit in torrentem*: page 457/1/55 and 1573 (search) both print *cucurrit*; ungrammatical with the object, *cūrāvit* likely meant: edge for Nathan.
- r12 (24–25) done: 31 rows (2 edge); slip 25:25 *Godolīamque* (macron; = 25:22–23).
- Proposals: 2kgs-audit.md 470 items (860 Apply lines, all ok); items 1–389 applied (668 ok; gold rebuilt; tests OK; no doubled marks). Edges 390–470 (81) wait for Nathan: recommend all; 23:12 *cucurrit* (1738 and 1573 both) and 21:18 *Manassī* left, noted in the file.
- Nathan, 2026-12-15: "Accept them". Edges 390–470 applied (192 ok); Decision filled; tests OK; no doubled marks; check: 841 already, 18 missing (superseded), 1 ok (7:16 item 116 chained siclō, → siclō then siclō; → siclō,: text = the reader's line). HUMAN.md row 120; editions.md 2 Kings audit line.

## 1 Chronicles

- 2026-12-15 ~17:35 UTC window 2% (reset 22:30): flags (after ? 5, name 182, note 27, note opening 15, paren 25, trace 2), 29 packets. Brief from 2 Kings's (poetry 12:18, 16:8–36 not harmonized with Psalms; genealogy names are phase-2 forms; 24 notes; Wikisource a witness). Readers: r1 1–2, r2 3–5, r3 6, r4 7–8, r5 9–10, r6 11–12, r7 13–16, r8 17–19, r9 20–22, r10 23–25, r11 26–27, r12 28–29.
- ~17:36: r1 (1–2) launched.
- r1 (1–2) done: 30 rows (11 edge); no slips; 2:40 printed *Seliumum*: the page (463/0/12, enlarged) prints *Seliumum*, a 1738 misprint kept in text/orig (decision 58); the edited text already has *Sellumum*. 2:50 note wording query (Vulgate ambiguous): for the proposals step.
- ~17:56 window 17% (line 9%; others ~28%/h): wait to ~18:20.
- ~18:20 window 21% (line 17%; others ~10%/h): r2 (3–5) launched.
- r2 (3–5) done: 45 rows (edge 4:2, 4:20, 4:22, 4:28–31, 4:34, 4:41, 5:13, 5:22, 5:25); 5:24 edited *Iiseis* (printed so, 466/0/16): the only consonantal initial I left in the edition (Hebrew Yishi; 4:20 *Jeseis*, 4:42 *Jesis*): *Jiseis* by the i/j rule, a slip to add at proposals. *Meredum/Maredus* (4:17–18), *Estemōæ/Asthamōa* (4:17, 4:19) printed so: Castellio's, kept.
- ~18:27 window 23% (line 19%): r3 (6) launched.
- r3 (6) done: 25 rows; no slips; 6:22 note moved before the full stop; 6:76 *quamque* printed (467/1/94), kept; 6:28 note wording (Vulgate *Vasseni*, LXX Σανί; Joel only in the Syriac and some Greek) edge: verify the source at proposals.
- ~18:44 window 25% (line 25%): r4 (7–8) launched.
- r4 (7–8) done: 22 rows; no slips; four notes moved before their punctuation; 7:32 *Japhlethum* (printed *Iaphlethum*, 468/1/101) vs 7:33 *Japhlētus*, whose decision (1Chr.forms.tsv 612) assumed 7:32 *Japhlētum*: harmonize as edge at proposals.
- ~18:48 window 27% (line 26%): r5 (9–10) launched.
- r5 (9–10) done: 28 rows; no slips; 9:2 note moved; ch. 10 punctuation as audited 1 Sam 31; 10:13 *Apollinis ōrāculum* (as 1 Sam 28:8) no note.
- ~18:52 window 29% (line 27%): r6 (11–12) launched.
- r6 (11–12) done: 43 rows (11 edge); slip 11:43 *Mathaniēnsis* (macron, as the list's other gentilics; printed *Ma-|thaniensis* 473/0/26–27); notes 11:12, 11:40 checked; 11:32/35/37 2 Sam names (*Heddais*, *Sarari*, *Pharais*): the unifier's decisions (1Chr.forms.tsv, U2 2026-11-27), not reopened.
- ~19:06 window 32% (line 31%): r7 (13–16) launched.
- r7 (13–16) done: 66 rows (10 edge); no slips; 15:24 *Sechenīās* (printed, = 3:21–22 Shecaniah), 15:13 *dēfectū vestrum*, 16:8 *nātūram*, 14:10–11 as printed; 13:1 \p kept (chapter division, as 2 Sam 14:1).
- ~19:14 window 35% (line 35%): r8 (17–19) launched.
- r8 (17–19) done: 40 rows (4 edge); slips 17:25 *quæ causa fuit* (nom.; printed *caussa* 479/0/30; = 2 Sam 7:27), 18:10 note *īdem* (= 2 Sam 8:10 note); 17:16 *stāns*, no note.
- ~19:20 window 37% (line 37%): r9 (20–22) launched.
- r9 (20–22) done: 42 rows (10 edge); no slips; 20:5 note moved.
- ~19:24 window 40% (line 38%; three readers left): r10 (23–25) launched.
- r10 (23–25) done: 29 rows (4 edge); slip 24:19 *Hōc* (abl.; printed *Hoc* 484/1/93); 23:9 *Semeis* beside 23:7, 23:10 *Simeis*: 1738 prints *Semeis* in all three (483/1/73–78); the unifier (1Chr.forms.tsv, U2) set 7 and 10 to *Simeis* and missed 9: edge at proposals.
- ~19:28 window 42%: r11 (26–27) launched.
- r11 (26–27) done: 29 rows (3 edge); no slips.
- r12 (28–29) launched (last).
- r12 (28–29) done: 34 rows (4 edge); no slips; 28:14 *operātūs* as printed.
- Proposals: 1chr-audit.md 431 items + 3 name items (432–434, Claude), 704 Apply lines ok (21:5 lines reordered to avoid an ambiguity); items 1–353 applied (537 ok; gold rebuilt; tests OK; no doubled marks). Edges 354–434 (81) wait for Nathan: recommend all.
- Nathan, 2026-12-15: "Accept them". Edges 354–434 applied (167 ok); Decision filled; tests OK; no doubled marks; check: 694 already, 11 missing (superseded). HUMAN.md row 121; editions.md 1 Chronicles audit line.

## 2 Chronicles

- 2026-12-15 ~19:48 UTC window 50% (reset 22:30): flags (after ? 5, name 22, note 20, note opening 11, paren 23, quote 1, trace 7), 36 packets. Brief from 1 Chronicles's (poetry 6:1–2, 6:40–42, 20:21; names; 20 notes; consistent with audited Kings and 1 Chronicles). Readers: r1 1–4, r2 5–6, r3 7–9, r4 10–13, r5 14–17, r6 18–19, r7 20–21, r8 22–24, r9 25–26, r10 27–29, r11 30–31, r12 32–33, r13 34–35, r14 36.
- ~19:48: r1 (1–4) launched.
- r1 (1–4) done: 38 rows (6 edge); no slips; 4:17 *Sochōtha* (7 times in 2 Chr) vs settled 1 Kgs 7:46 *Sochōt*: Castellio's forms, left.
- r2 (5–6) launched.
- r2 (5–6) done: 43 rows (5 edge); no slips; 6:37 *ad tē supplicandum* printed (496/0/50; 1 Kgs 8:47 *tibi*), left.
- ~19:57 window 55% (line 53%): r3 (7–9) launched.
- r3 (7–9) done: 39 rows (6 edge); no slips; 9:20 *Libaniæ* (printed lowercase, 499/0/46), 8:17 *ad Asiōngāber* undeclined (1 Kgs *Asiōngābre*), left.
- r4 (10–13) launched.
- r4 (10–13) done: 52 rows (6 edge); no slips; 13:9 *sacerdōs fit* (indicative in the relative, sound) and 13:11 *mātūtīnīs* (Hebrew evening; Castellio's reading) printed (502/1/78, 89), left; 1573 search inconclusive (hits capped).
- r5 (14–17) launched.
- r5 (14–17) done: 43 rows (4 edge); no slips; names left: *Gerara* (unmarked in all three places, with *Gerarēnsēs*), 16:6 *Gabam*, 17:8 *Tōbadōniam*. ~20:11 window 64% (line 57%): wait to ~20:33.
- ~20:33 window 67% (line 64%): r6 (18–19) launched.
- r6 (18–19) done: 29 rows (1 edge); no slips; ch. 18 as audited 1 Kgs 22.
- r7 (20–21) launched.
- r7 (20–21) done: 35 rows (8 edge); no slips; 20:14 *Jehīēlis* (Jeiel) = 21:2 Jehiel form, left. ~20:41 window 70% (line 65%): wait to ~20:56. Next: r8 22–24, r9 25–26, r10 27–29, r11 30–31, r12 32–33, r13 34–35, r14 36; then proposals (audit 2Chr --proposals --no-packets), apply the standing-order sections, recommend on the edges.
- ~20:57: r8 (22–24) launched.
- r8 (22–24) done: 41 rows (9 edge); no slips; 24:5 *sacerdōtēs Lēvītās* printed (512/1/69), left.
- r9 (25–26) launched.
- r9 (25–26) done: 30 rows (6 edge); no slips; 25:1 *Jōadanā* decided (2Chr.forms.tsv), left.
- ~21:03 window 75% (line 73%): r10 (27–29) launched.
- r10 (27–29) done: 53 rows (12 edge); no slips; 27:5 *penderunt* printed (= 1 Sam 6:17); 29:22 the lambs clause absent in 1738 too (518/60–64): no note added (phase 2's notes search stands).
- r11 (30–31) launched.
- r11 (30–31) done: 32 rows (8 edge); no slips; 30:24 and 31:13 documented forms.
- ~21:12 window 79% (line 76%): r12 (32–33) launched.
- r12 (32–33) done: 43 rows (9 edge); no slips; 32:17, 33:13 as printed.
- r13 (34–36, the last; r14 folded in) launched.
- r13 (34–36) done: 53 rows; no slips; 34:5 *sacrificiōrum* (printed, 524/1/101; the Hebrew "priests", *sacrificōrum* may be meant; 1573 search found neither form near *ossa*): left, for Nathan; 34:22 *Thocoathi* printed. 36:23 *populō, proficīscātur* also bears on Ezra 1:3.
- Proposals: 2chr-audit.md 530 items (885 Apply lines ok); items 1–446 applied (696 ok; gold rebuilt; tests OK; no doubled marks). Edges 447–530 (84) wait for Nathan: recommend all; 34:5 *sacrificiōrum* left for him.
- Nathan, 2026-12-15: "Accept them". Edges 447–530 applied (189 ok); Decision filled; tests OK; no doubled marks; check: 862 already, 23 missing (superseded). HUMAN.md row 122; editions.md 2 Chronicles audit line.

## Ezra

- 2026-12-15 ~21:58 UTC window 87% (reset 22:30): flags (after ? 1, name 23, note 6, note opening 4, paren 3, trace 2), 10 packets. Brief brief_ezra.md (scratchpad), from 2 Chronicles's (1:1–3 = 2 Chr 36:22–23; lists numbers; the Aramaic letters as quoted documents; 6 notes). Readers: r1 1–3, r2 4–6, r3 7–8, r4 9–10; output data/review/audit/Ezra/rN.tsv/.md. Then: audit Ezra --proposals --no-packets, apply the standing-order sections, recommend on the edges, wrap up for Nathan.
- ~21:58: r1 (1–3) launched.
- r1 (1–3) done: 30 rows (11 edge); no slips; numbers checked; 2:4 *Sephatiā* vs 2:57 *Saphatīā* (both settled forms), left.
- r2 (4–6) launched.
- r2 (4–6) done: 39 rows (7 edge: paragraphs 4:4, 4:11, 4:23, 5:3; 4:9 list commas; brackets 5:14, 6:2); no slips; traces 5:3 *eōs*, 6:13 *prætor* already in ezra1-10-draft-fixes.md; *Ēsaraddōnis* 4:2 matches 2 Kgs/Isa/Tob.
- ~22:07 window 92% (reset 22:30): r3 (7–8) launched.
- r3 (7–8) done: 23 rows (5 edge: \p 7:7, 7:12 letter, 8:35; 7:13 list commas; 8:18 brackets); no slips; numbers checked; 8:33 *Bennois* (536/1/101) vs *Bennūis* 10:30, 10:38 (Binnui): left for the unifier.
- ~22:10 window 94% (reset 22:30): r4 (9–10) launched.
- r4 (9–10) done: 25 rows (6 edge: \p 9:6, 10:9, 10:23, 10:25; 10:5 comma); no slips; names as printed left: 10:22 *Eliōnais*, 10:36 *Merēmōtus*, 10:25 *Malcīās*/*Melchīās*, 10:33 *Mattanīās* vs 10:37 *Mattenais*; asks whether the 10:15 note is too firm.
- Proposals: 117 items (89 standing + 28 edge 90–117); check 201 ok; 1–89 applied (144 ok), gold rebuilt, tests OK, doubled marks 0. 1573 search: canvas 311 *Elionais*, *Meremotus* (so kept). Edge recommendation written: accept all; 10:15 note wording left for Nathan.
- 2026-12-15 Nathan: "Accept them". Edges 90–117 applied (57 ok), Decision filled; tests OK, doubled marks 0, check 200 already + 1 missing (chained 1:9). HUMAN row 123; editions Ezra bullet (1573 canvas 311 *Elionais*, *Meremotus*).

## Nehemiah

- 2026-12-15 ~22:40 UTC window 7% (reset 03:30): flags (after ? 7, name 31, note 7, note opening 2, paren 9, trace 4), 13 packets. Brief brief_neh.md (scratchpad), from Ezra's (7:6–73 = Ezra 2, numbers against Nehemiah's Hebrew; lists 3, 7, 10–12; the prayer of 9 quoted; 7 notes). Readers in parallel (room in the fresh window): r1 1–4, r2 5–7, r3 8–9, r4 10–11, r5 12–13.
- r5 (12–13) done: 32 rows (8 edge: 12:23 colon before quōrum; 12:29 brackets kept, comma out; \p 12:40, 13:19, 13:30; 13:5 list comma; 13:21; 13:27 ? → ,); no slips; note 12:36 moved before its comma; *Semaiās* 12:6, 18 vs *Semeiā-* 12:34–42 (forms.tsv intends); asks about \p at 13:26 (no row).
- r4 (10–11) done: 28 rows (8 edge: \p 11:3, 11:7, 11:15, 11:25; 11:3 brackets kept; 11:1, 11:25 colon, 10:36, 10:37); no slips; 11:8 *Gabbaisallais* as printed (551/0/5, documented in neh1-13-edition.md); name pairs left (different men, 11 follows 1 Chr 9): *Hasūbī*/*Hassūbus*, *Samaiās*/*Semaiās*, *Malcīæ*/*Melchīās*; numbers checked; note 10:26 before its comma.
- r3 (8–9) done: 36 rows (9 edge: 8:1 drops \p, needs inline \p before *Jamque* in 7:73 and its colon → comma (r2 to coordinate); brackets kept 8:5, 8:9, 9:10, to commas 9:26; 8:13 comma; \p 9:9, 9:38); no slips; Castellio's own 9:17 *cultum* (548/1/55), 9:30 *tuō nōmine* (549/0/23), no note.
- r1 (1–4) done: 61 rows (edges: \p 1:11, 2:9 (2:8 ends at *dedit*), 2:17, 3:3, 3:6, 3:15, 3:28, 4:6, 4:21, 3:20 merged; 4:2 *inquiēbat* outside the quote; 4:4–5 prayer quoted; 4:14 comma); no slips; traces 2:12, 3:16, 4:15 documented; names left: *Sellumus* 3:12 vs *Sellum* 3:15 (different Hebrew), *Bennūis* 3:24.
- r2 (5–7) done: 42 rows (edge 6:1 brackets, 7:73 \p; high: 5:13 reply \p, list \p 7:43, 46, 57, 60 on Ezra 2's pattern, 7:7 note); no slips; 7:19 2,607 Castellio's (documented), 7:67 *trecentōs*, 7:71 *ducentās* as printed; names left: 7:15 *Bennoi*, 7:23/7:52 *Bēsai* for two names. Claude joined r2's 7:73 row with r3's 8:1 (inline \p before *Jamque*).
- Proposals: 200 items (161 standing + 39 edge 162–200); 1–161 applied (261 ok), gold rebuilt, tests OK, doubled marks 0. The 8:1 row (drop \p, inline \p before *Jamque* in 7:73) withdrawn: publish.parse requires a chapter to open with a paragraph; proposals rebuilt against HEAD's text to keep the full record (check: 257 already, 4 missing chained, 80 ok). Edge recommendation: accept all.
- 2026-12-15 Nathan: "Accept them". Edges 162–200 applied (80 ok), Decision filled; tests OK, doubled marks 0, check 335 already + 6 missing (chained), `build Neh --only site` OK. HUMAN row 124; nothing read on a page, so no editions line.

## Esther

- 2026-12-15 ~22:55 UTC window 26% (reset 03:30): flags (after ? 3, name 3, note 10, note opening 2, paren 10, quote 2, trace 2), 10 packets (174 kB). Brief brief_esth.md (the Greek additions inside the KJV verses; NRSVue Esther and Greek Esther as yardsticks; letters and prayers quoted; no verse moves). Readers in parallel: r1 1–3, r2 4–5, r3 6–8, r4 9–10.
- r4 (9–10) done: 20 rows (edge 9:12 colon → ., \p 9:16, 10:3 comma, \p at *Tum experrēctus*, brackets → commas); slip 9:30 *officiōse* → *officiōsē* (adverb); note 9:26 checked; asks about *Bibliothēcam* (lowercase?).
- r3 (6–8) done: 26 rows (5 edge: \p 6:14; 7:9 colon; 8:1 brackets kept; 8:12 letter brackets → commas, \p after the greeting and at *Itaque*; 8:13 \p where the Hebrew resumes, quote reopened); no slips; notes 6:13, 8:9, 8:12 checked; 8:17 quote flag not an error.
- r2 (4–5) done: 22 rows (6 edge: 4:17 prayer brackets → commas, *nēdum ut*, full stops; 5:1; \p 5:2; 5:4 comma after *quod* kept; 5:8; 5:11); no slips; notes checked (4:11 *trīduō*); 4:17 quote flag false; no \p possible at 5:3 (sentence runs on from 5:2).
- r1 (1–3) done: 34 rows (edge: \p 1:5, 1:21; brackets → commas 1:9–11, 3:6; the 3:13 letter in three paragraphs as Addition B); no slips; notes 3:13 checked; 3:13 letter *decimō tertiō* (Brenton: fourteenth) is as read on the page (609/0/49 *decimo tertio die mensis duodeci-*), Castellio's with the Hebrew, no note.
- Proposals: 102 items (1 slip 9:30 *officiōsē*, 82 more standing, 19 edge 84–102); item 93 (5:8) Apply line made unique (`tū rēx,`); check 259 ok; 1–83 applied (130 ok), gold rebuilt, tests OK, doubled marks 0. Edge recommendation: accept all.
- 2026-12-15 Nathan: "Accept them". Edges 84–102 applied (129 ok), Decision filled; tests OK, doubled marks 0, check 248 already + 10 missing (chained) + 1 ok, `build Esth --only site` OK. HUMAN row 125.

## Job

- 2026-12-15 23:10 UTC window 41% at 35 min after the 22:30 reset (line ~11%): Nathan "Remember to pace yourself. No more than 19% usage per hour." The Nehemiah and Esther readers ran in parallel against that rule; from here one reader at a time on the 19%/hour line. Flags (after ? 33, name 2, note 11, note opening 1, paren 2, trace 18), 42 packets (433 kB). Brief brief_job.md (verse rules, speeches quoted, stanza breaks edge). Readers planned one at a time: r1 1–4, r2 5–8, r3 9–12, r4 13–16, r5 17–20, r6 21–24, r7 25–29, r8 30–32, r9 33–36, r10 37–39, r11 40–42. First launch when under the line (~00:40).
- 02:51 UTC: readers 1–3 (chapters 1–12) launched together on Nathan's "aim for 98% before the reset" (usage 83%, reset 03:30).
- 02:56 UTC: r1 42 rows (1–4, no slips), r2 29 (5–8; slip 7:9 *cōnsūmptā*→*cōnsūmpta*; 6:14 *dēferunt* to read on leaf 622), r3 56 (9–12; 11:7 *Tunc* vs Wikisource *Tune*, to read on leaf 625). Usage 91%; nothing more this window (Nathan: "Pace yourself"). Next: r4 after the 03:30 reset, one at a time on the 19%/hour line.
- 03:46 UTC: window reset 03:30; usage 5%; r4 (13–16) launched alone.
- 03:47 UTC: read on the page (archive.org 1738, crops in sources/archive/crops/job-zoom-*): leaf 622 col 0 line 13 prints *deſerunt* (long ſ, no crossbar; *fit* above has one): phase 1 misread *deferunt*, so text/ 6:14 *dēferunt*→*dēserunt* (slip) and text/orig/ *deferunt*→*deserunt* (orig fix, job-orig-fixes.md). Leaf 625 col 0 line 38 prints *Tunc* (c clear): a 1738 misprint for *Tune* (Wikisource *Tune*; the question with *aut*), kept in text/orig/, the edited text 11:7 *Tunc*→*Tūne* (slip).
- 03:50 UTC: r4 51 rows (13–16; no slips; edge 15:34 *numāria*→*nummāria*). Usage 8%, line ~6%: r5 at ~04:20.
- 04:19 UTC: usage 8% (line ~16%); r5 (17–20) launched.
- 04:23 UTC: r5 31 rows (17–20; no slips; 5 edge). Usage 10% (line ~17%); r6 (21–24) launched.
- 04:27 UTC: r6 42 rows (21–24; no slips; 4 edge, two open questions in r6.md). Usage 12% (line ~18%); r7 (25–29) launched.
- 04:30 UTC: r7 29 rows (25–29; no slips; edge 26:2, 26:10–11, 28:9/28:23 \b, 29:10; 28:16 *ophīreō* and 28:19 æthiopicus lowercase, against *Ophīriēnsis* elsewhere). Usage 14% (line ~19%); r8 (30–32) launched.
- Capitals: the edition writes *Æthiop-* with a capital 43 times of 44 and *Ophīriēnsis*; so 28:16 *ophīreō*→*Ophīreō* and 28:19 *æthiopicus*→*Æthiopicus* go with the standing items.
- 04:34 UTC: r8 27 rows (30–32; no certain slips; edge 31:35, 32:2/32:5 apposition, 32:2 *rāmiā*→*Rāmiā*). 30:17 *īnfēstor*: the edition has *īnfest-* about 100 times, *īnfēst-* 4 (Job 30:17 and three others; W īnfestō, Gaffiot īnfēstō): an edition-wide macron call, edge. Usage 16% (line ~20%); r9 (33–36) launched.
- 04:38 UTC: r9 42 rows (33–36; no slips; edge 34:7, 35:10). Usage 18% (line ~21%); r10 (37–39) launched.
- 04:40 UTC: r10 17 rows (37–39; no slips; edge 37:22, 38:12, 38:26–27). Usage 19% (line ~22%); r11 (40–42) launched.
- 04:44 UTC: r11 26 rows (40–42; no slips; edge 41:9→41:10 \b, 41:14, 42:9, 42:12). All eleven readers done; rz (Claude: 6:14, 11:7 slips read on the page; 28:16, 28:19 capitals).
- 04:45 UTC: proposals built (396 items: 1–3 slips, 4–328 punctuation, 329–332 paragraphs, 333–396 edges; 501 Apply lines ok); 1–332 applied; tests OK, doubled marks 0, site built. Edge recommendation written (accept all but 336, 4:7 keeps its ?); job-orig-fixes.md (6:14 text/orig) pending.
- 04:50 UTC: Nathan "Accept them": edges 333–396 applied but 336 (rejected; 4:7 keeps its ?); job-orig-fixes.md applied to text/orig/ (6:14 *deserunt*). HUMAN row 126; editions bullet. Then Nathan: "Work through the whole night, pacing yourself. Accept any recommendations you propose, and proceed to the next books." and "Do not use more than 19% quota per hour."

## Psalms

- 04:51 UTC: flags (after ? 46, doubled 2, name 10, note 60, note opening 5, paren 16, trace 23), 151 packets (1.4 MB). Brief brief_ps.md (from Job's; titles \d, \ms, 60 notes). Readers one at a time on 19%/hour (Nathan 2026-12-16): r1 1–9, r2 10–18, r3 19–25, r4 26–32, r5 33–37, r6 38–44, r7 45–51, r8 52–59, r9 60–68, r10 69–73, r11 74–78, r12 79–86, r13 87–91, r14 92–100, r15 101–105, r16 106–109, r17 110–118, r18 119, r19 120–135, r20 136–143, r21 144–151.
- 05:44 UTC: usage 43% (line ~42%), drawn by other sessions (another project's orchestrators, Apocrypha); no Psalms reader yet. Recheck every ~40 min.
- 06:33 UTC: usage 57% = the line; other sessions keep pace with it. Waiting for the 08:30 reset.
- 08:35 UTC: new window, usage 3%; first Psalms reader at ~08:50 by the line.
- 08:52 UTC: usage 3%; launched Psalms r1 (Ps 1–9).
- 08:57 UTC: r1 done (62 rows; odd word 9:10 Et ibi). Usage 5%; launched r2 (Ps 10–18).
- 9:10 *Et ibi*: leaf 650 l.13 read (crop sources/archive/crops/ps-zoom-650.jpg): *Et ibi* clearly, as 1573 *Etibi*; 1750/Wikisource *tibi*. Kept, as ps1-151-draft-fixes.md already judged; no row.
- 09:03 UTC: r2 done (67 rows, no slips). Usage 8% (line ~10%); waiting ~10 min for r3.
- 09:13 UTC: usage 8%; launched r3 (Ps 19–25).
- 09:17 UTC: r3 done (56 rows; slip 20:9 Jōvā; edge 22:16 note proposed). Usage 10%; launched r4 (Ps 26–32).
- 22:16 note (r3): phase 2 left it out on purpose (notes-a.md, 'Disputed: no note (§3)'; Nathan accepted the list 2026-12-03): to recommend reject. 20:9 *Jōvā* confirmed by notes-a.md's own quotation.
- 09:21 UTC: r4 done (45 rows; orig word 28:3 impiornm to check). Usage 13%; launched r5 (Ps 33–37).
- 28:3 *impiornm* (r4): already read 8× in phase 2 (turned u), kept in orig as printed, corrected in the edited text (ps1-151-draft-fixes.md 5). Nothing to do.
- 09:24 UTC: r5 done (49 rows, no slips). Usage 14%; launched r6 (Ps 38–44).
- 09:30 UTC: r6 done (44 rows). 44:3 *suīs*→*suī* confirmed (1573 canvas 388 *suí*, 1750 *sui*): rz row.
- 09:30 UTC: usage 16% (line ~18.6%); waiting ~10 min for r7.
- 09:40 UTC: usage 17%; launched r7 (Ps 45–51).
- 09:43 UTC: r7 done (50 rows; markup slip 50:15/16 doubled backslash, the only one in text/). Usage 19%; launched r8 (Ps 52–59).
- 57:3 *ūtētur* (r8): 1573 prints *qui vtetur de cælo … vtetur Deus* too (MDZ search *vtetur*): Castellio's own; kept, no row.
- 09:47 UTC: r8 done (41 rows). Usage 21%; launched r9 (Ps 60–68).
- 09:53 UTC: r9 done (51 rows). 60:8 *Idūmum*: 1573 the same (60:8, 108:9), kept. 68:22 *Dominum (inquit)*: Castellio's 1573 Annotatio reads *Retraham & liberabo Dominum, scilicet Christum, ex morte*: deliberate, kept. No rows.
- 09:53 UTC: usage 23%; launched r10 (Ps 69–73).
- 09:57 UTC: r10 done (48 rows; 69:13 *exōrēris* macron slip). Usage 25% (line ~27.5%); waiting ~5 min for r11.
- 10:02 UTC: usage 25%; launched r11 (Ps 74–78).
- 10:06 UTC: r11 done (54 rows, no slips). Usage 27%; launched r12 (Ps 79–86).
- 10:10 UTC: r12 done (42 rows, no slips). Usage 29% (line ~31.7%); short wait.
- 10:14 UTC: usage 29%; launched r13 (Ps 87–91).
- 10:18 UTC: r13 done (33 rows, no slips). Usage 31%; launched r14 (Ps 92–100).
- 10:24 UTC: r14 done (53 rows, no slips; 95:7 mid-verse \b to check in build). Usage 34% (line ~36%); short wait.
- 10:29 UTC: usage 34%; launched r15 (Ps 101–105).
- 10:35 UTC: r15 done (55 rows; 103:5 *maxillās* edge: Gaffiot *maxilla*, edition *maxillārēs*: recommend). Usage 36%; launched r16 (Ps 106–109).
- 10:40 UTC: r16 done (54 rows, no slips). Usage 38%; launched r17 (Ps 110–118).
- 10:45 UTC: r17 done (39 rows, no slips; 115:16 and 114:2 as printed, no rows). Usage 40% (line ~42.8%); r18 is Ps 119 (larger): short wait.
- 10:51 UTC: usage 40%; launched r18 (Ps 119).
- 10:55 UTC: r18 done (48 rows; slip 119:100 intellegentiā). rz row 107:43 *intelleget*; Hos (line 718) *intelliget* left for the Hosea audit.
- 10:56 UTC: usage 42%; launched r19 (Ps 120–135).
- 11:00 UTC: r19 done (48 rows, no slips; 132:2/5 two Jacob forms as printed). Usage 44%; launched r20 (Ps 136–143).
- 11:05 UTC: r20 done (37 rows; 139:4 *meā linguā* edge, sound: recommend). Usage 46%; launched r21 (Ps 144–151).
- 11:09 UTC: r21 done (46 rows; slip 145:16 *Apertāque*). All 21 readers in. Building proposals.
- 11:25 UTC: Psalms applied: 868 standing + 153 edges (893 rejected). Doubled marks 0, tests OK, site OK. HUMAN 127, editions bullet. Next: Proverbs.

## Proverbs

- Flags: after ? 17, note 17, paren 3, trace 7; 279 colons before lowercase. 31 packets. Brief: scratchpad brief_prov.md (from brief_ps.md).
- Readers, one at a time: r1 1–5, r2 6–9, r3 10–15, r4 16–20, r5 21–25, r6 26–31.
- 11:08 UTC (by the usage clock; earlier RUN times after 11:00 ran ~15 min fast): usage 50%, at the line; waiting ~10 min.
- 11:18 UTC: usage 50%; launched Prov r1 (1–5).
- 11:22 UTC: Prov r1 done (50 rows, no slips; 1:23 *quæ vōs adflābō* = 1573, per prov1-31-draft-fixes.md: kept). Usage 52%; launched r2 (6–9).
- 11:27 UTC: Prov r2 done (41 rows; slip 7:22 *coercētur*, the only cœrc- in text/). Usage 54%; launched r3 (10–15).
- 11:31 UTC: Prov r3 done (133 rows). rz 15:19 *sæpēs* (decision 18). Open, edition-wide: sēp- left in 1CH/1KI/JOB (audited), ISA/JER/EZK/HOS (to come).
- 11:31 UTC: usage 56%; launched Prov r4 (16–20).
- 11:33 UTC: Prov r4 done (63 rows, no slips; 4B across \q lines at 17:7, 17:25, 17:26, 19:10, 20:12 edge). Usage 57%; launched r5 (21–25).
- 11:37 UTC: Prov r5 done (53 rows, no slips). Usage 59%; launched r6 (26–31).
- 11:42 UTC: Prov r6 done (69 rows, no slips). All 6 in. Building proposals.
- 11:47 UTC: Proverbs applied: 370 standing + 39 edges. Doubled 0, tests OK, site OK. HUMAN 128. Next: Ecclesiastes.
- Correction: 1KI 222 and JOB 2224 are *præsēpia* (mangers), not sæpēs; the only audited open one is 1 Chr 4:23 *sēpiumque*.

## Ecclesiastes

- Flags: after ? 4, note 2, paren 5, trace 2. 12 packets. Brief: brief_eccl.md. Readers: r1 1–6, r2 7–12.
- 11:42 UTC (usage clock): usage 62% (line ~61%); waiting ~15 min for Eccl r1.
- 11:57 UTC: usage 62%; launched Eccl r1 (1–6).
- 12:03 UTC: Eccl r1 done (53 rows). rz 2:19 *sapiēnsne* (edge; joined as 1 Sam 25:10). Separate *ne* also in ISA/JER/EZK/MIC/NAM/ZEC (9) for their audits. Usage 65%.
- 12:07 UTC: usage 65%; launched Eccl r2 (7–12).
- 12:13 UTC: Eccl r2 done (58 rows, no slips). Building proposals.
- 12:17 UTC: Ecclesiastes applied (111). Doubled 0, tests OK, site OK. HUMAN 129. Next: Song of Songs.

## Song of Songs

- Flags: after ? 5, note 2, paren 2. 8 packets. Brief: brief_song.md. One reader, 1–8.
- 12:16 UTC (usage clock): usage 68%; launched Song r1 (1–8).
- 12:24 UTC: Song applied (54). Doubled 0; quotes: ch 2 reopens at each stanza (as 18 chapters elsewhere); tests OK, site OK. HUMAN 130. Next: Isaiah.

## Isaiah

- Flags: after ? 50, doubled 3, name 12, note 7, note opening 2, paren 15, trace 12. 66 packets. Brief: brief_isa.md (adds tonight's sæp-, joined -ne, intelleg-).
- Readers, one at a time: r1 1–6, r2 7–11, r3 12–17, r4 18–24, r5 25–30, r6 31–37, r7 38–43, r8 44–49, r9 50–56, r10 57–62, r11 63–66.
- 12:26 UTC: usage 71%; launched Isa r1 (1–6).
- 12:33 UTC: Isa r1 done (73 rows; slips 4:1 sūmptū, 5:2 sæpīvit, 5:5 sæpem). Usage 74%; launched r2 (7–11).
- 12:40 UTC: Isa r2 done (62 rows; slips 9:4 umerōrumque, 8:19 vīvīsne; names 7:3, 10:9 harmonized, kept). Usage 76%; launched r3 (12–17).
- 12:45 UTC: Isa r3 done (45 rows). rz 14:9 *tītānēs* (acc. pl.). 14:32 *in eō* kept (neuter, the place). Usage 79%.
- 12:51 UTC: usage 79%; launched Isa r4 (18–24).
- 12:58 UTC: Isa r4 done (70 rows; slip 23:1 vāstātīs). 18:2 *senēs nūntiī*: 1573 *Ite ſenes nuncij* (MDZ search), as 1738: Castellio's, kept. 21:13 *Dodānim* harmonized, kept.
- 12:58 UTC: usage 82%; launched Isa r5 (25–30).
- 13:04 UTC: Isa r5 done (70 rows; slip 29:2 Leodeō; edge 30:7 nēquidquam). Usage 84%; launched r6 (31–37).
- 13:10 UTC: Isa r6 done (76 rows; slips 36:10 Jōva, 37:12 meī: 1573 *quas mei maiores euerterunt* confirms). 33:23 *mālum firmābunt suam*: 1573 canvas 501 image read by Claude prints *firmabunt ſuam* (margin *alloquitur hostium clas[sem]*): Castellio's, kept; crop sources/archive/crops/isa33-1573.jpg. For editions.md at the Isaiah record: these two 1573 readings.
- 13:10 UTC: usage 87% (line ~88.7%); waiting for the 13:30 reset before Isa r7 (38–43).
- 13:31 UTC: window reset (0%); launched Isa r7 (38–43).
- 13:38 UTC: Isa r7 done (86 rows; slip 43:13 quōque). Usage 4% (new window 13:30); waiting ~14 min for r8.
- 13:52 UTC: usage 4%; launched Isa r8 (44–49).
- 14:00 UTC: Isa r8 done (87 rows; slip 44:10 simulācrumve; edge 44:14 satā auctāque, sound: recommend). Usage 7%; short wait.
- 14:03 UTC: usage ~7%; launched Isa r9 (50–56).
- 14:10 UTC: Isa r9 done (60 rows, no slips). 51:20 *irretītī virī*: 1573 *velut irretiti viri* (canvas 512, MDZ OCR), kept; 50:2 *in silvās* kept.
- 14:10 UTC: usage 15% (line ~12%; other sessions active); waiting ~18 min for Isa r10.
- 14:27 UTC: usage 18% (line 18%); waiting ~10 min.
- 14:37 UTC: usage 19% (line ~21%); launched Isa r10 (57–62).
- 14:44 UTC: Isa r10 done (55 rows, no slips). 60:6 *Ephani*: the review's *Ephānī* has no source ('unknown: no source'): kept bare, as Song 8:11.
- STATE 14:45 UTC (for continuity): Isa r1–r10 done; r11 (63–66) next. Isa/rz.tsv has 14:9 *tītānēs*. To recommend at Isaiah's edges: accept all (44:14 *satā auctāque*, 30:7 *nēquidquam* sound); kept words (no rows): 18:2 *senēs* (1573 *ſenes*), 33:23 *suam* (1573 image canvas 501), 51:20 *virī* (1573), 50:2, 14:32, 60:6 *Ephani*, names 7:3, 10:9, 21:13. editions.md bullet for Isaiah: 1573 readings 18:2, 33:23 (image), 37:12 *mei maiores*, 51:20. HUMAN next row 131. After Isaiah: Jeremiah (sēpēs at JER 3068; separate *ne*), then Lam, Ezek (sēpītis; *ne* ×2), Dan, Hos (sēpī, sēpiam, intelliget 14:9) …
- 14:50 UTC: usage 23%; launched Isa r11 (63–66).
- 14:57 UTC: Isa r11 done (47 rows, no slips). Building proposals.
- 15:05 UTC: Isaiah applied (732). Doubled 0, tests OK, site OK. HUMAN 131, editions bullet. Next: Jeremiah.

## Jeremiah

- 15:07 UTC: flags (after ? 70, name 15, note 5, note opening 3, paren 21, trace 22). brief_jer.md. Plan 8 readers: 1-7, 8-14, 15-21, 22-28, 29-35, 36-42, 43-48, 49-52. rz to add 31:20 Pretiōsusne (joined -ne) and 49:3 sæpēs, merged with r5/r8. Usage 28%, r1 launched.
- 15:16 UTC: r1 done (124 rows, 20 edge; slip 4:18 permānet). Checked 4:11 ēvellendum (1738 *ventilandum aut euellendum*, his own) and 7:21 legite (1750 l.113909 *legite* too): both kept. Usage 32%, waiting for the line.
- 15:31 UTC: r2 done (85 rows, 14 edge; slip 12:11 regiō). Checked 10:16 cum quibus (1750 l.114326 *cum quibus rem habent Iacobei*, = 1738): kept. 10:11 note wording kept (notes.md §E.1: 1738 prints his annotation's Latin, so *ex ejus annotātiōne* is right). Usage 39% (line 38), waiting to ~15:46.
- 15:46 UTC: usage 44% (line 43) though idle since 15:31: other sessions drawing. Waiting to ~16:02.
- 16:01 UTC: usage 48% (line 47.8). Another project's orchestrator is working, about 16%/h; my readers fit only in what is left. Next check ~16:32.
- 16:32 UTC: usage 60% (line 57.6); other sessions ~24%/h. No reader fits before the 18:30 reset; next check ~18:40.
- 17:11 UTC: Nathan: "Continue now". r3 (15-21) launched ahead of the line; still one reader at a time.
- 17:20 UTC: r3 done (71 rows, 9 edge; slips 16:6 glabrandīsve, 16:7 maternōve, 16:20 Hominemne). r4 (22-28) launched. Checked: 18:20 cavent and 20:17 necāveris (1750 the same) kept; 19:11 jūstum → istum (1554 canvas 458 image *iſtum*), rz row. Tōphet/Tōpheth: to look at before applying.
- 17:27 UTC: r4 done (102 rows, 15 edge; slip 22:15 ēsset). r5 (29-35) launched.
- 17:38 UTC: r5 done (116 rows, 10 edge; slips 31:20 Pretiōsusne, 35:14/16/18 Jōnādābī). 32:38 ipse → ipsī (1554 canvas 466 image), rz. r6 (36-42) launched.
- 17:46 UTC: r6 done (95 rows, 3 edge; no slip; 38:27 audīssent kept, as printed and good sense). r7 (43-48) launched.
- 17:56 UTC: r7 done (78 rows, 8 edge; slip 46:9 Libyēsque). rz: 46:25 Minoanam (1554 image), 48:31/36 -ēnsēs; 48:6 futūræ kept (1554 image). r8 (49-52) launched.
- 18:02 UTC: r8 done (71 rows; slips 49:3 sæpēs, 49:16, 51:12). rz 49:8 Dedanēnsēs. Jeremiah applied (746 items, 1201 lines; edges 662-746 accepted). Doubled 0, tests OK, site OK. HUMAN 132, editions bullet. Next: Lamentations.

## Lamentations

- 18:03 UTC: flags (after ? 9, note 2, note opening 1, paren 1, trace 4). brief_lam.md. One reader (1-5) launched.
- 18:30 UTC: Lam r1 stopped by the 5-hour limit (resets 18:30 UTC); to be resumed by message after the reset.
- 18:33 UTC: new window 18:30-23:30, usage 3%. Back to the 19%/h line (Nathan's "Continue now" was for the earlier wait). Lam r1 to resume ~18:50.
- 18:51 UTC: usage 9% (line 6.6); another project's session draws ~21%/h by itself, so the line leaves no room. Asked Nathan whether to keep the line account-wide; holding Lam r1 till he answers or the slack opens.
- 18:57 UTC: Nathan: "Keep it account-wide". Holding; checks every 30 min.
- 19:28 UTC: usage 22% (line 18.4). Holding.
- 19:58 UTC: usage 34% (line 28); others ~24%/h. Holding; hourly checks.
- 20:57 UTC: usage 61% (line 46.6); others still drawing. Holding until the 23:30 window.
- 21:58 UTC: usage 78% (line 66). Holding until the 23:30 window.
- 23:03 UTC: Nathan: "Continue now. Aim to use up to 98% of the quota before the reset." (ends at the 23:30 reset). Lam r1 resumed.
- 23:07 UTC: Lamentations applied (75 items, 111 Apply lines ok; 6 edges accepted; doubled marks 0; tests OK; site OK; HUMAN 133). 4:11 Adsūmpsit kept (1554 Aſſumpſit). Ezekiel r1 (ch 1–6) running.
- 23:12 UTC: Ezek r1 done (55 rows; slip 3:8 fron tem, a recorded draft fix never applied; 13:8 in quit the same, for rz). Usage 93%: a reader (~5%) would hit the limit, so Ezek r2 waits for the 23:30 reset; then back to 19%/h.
- 23:23 UTC: Nathan: "Continue now. ... Aim for 99% usage." (ends at the 23:30 reset). Ezek r2 (ch 7–12) launched; if the limit stops it, resume it after the reset.
- 23:31 UTC: new window (23:30). Ezek r2 done (64 rows). 8:2 kept (1554 canvas 490 the same); 8:11 suumquemque → suum quemque (1554 canvas 491 image ſuum quemq;). Ezek r3 (ch 13–18) launched; back to 19%/h.
- 23:39 UTC: Ezek r3 done (100 rows; slips incl. 13:8 in quit, 13:18 vō bis). Usage 17% ten minutes into the window (line ~3): holding; hourly checks.
- 00:41 UTC: usage 42% (line 22); the other project ~25%/h. Holding; hourly checks.
- 01:41 UTC: usage 58% (line 41); others ~16%/h. Holding; hourly checks.
- 02:41 UTC: usage 82% (line 60); others ~24%/h. Holding until the 04:30 window.
- 04:31 UTC: new window, usage 0%. Ezek r4 (ch 19–24) launched.
- 04:47 UTC: Ezek r4 done (110 rows); 22:15 sordibus, 24:4 offās, 24:6 sorte raised to high in rz (ſ read as f; 1738 page to check for text/orig). Usage 14% (line 5): holding; hourly checks.
- 05:44 UTC: usage 25% (line 23.4); others ~11%/h. Holding; check at ~06:25.
- 06:24 UTC: usage 42% (line 36); others ~25%/h again. Holding; hourly checks.
- 07:24 UTC: usage 65% (line 55); others ~23%/h. Holding until the 09:30 window.
- 09:31 UTC: new window, usage 0%. Ezek r5 (ch 25–30) launched.
- 09:40 UTC: Ezek r5 done (85 rows); 30:24 sauciōrum raised to high; 35:8 fauciīs to add after r6.
- 10:21 UTC: usage 17% (line 16). Holding; check at ~11:00.
- 11:01 UTC: usage 30% (line 28.8); others ~19%/h. Holding; hourly checks.
- 12:01 UTC: usage 32% (line 47.8). Ezek r6 (ch 31–36) launched.
- 12:10 UTC: Ezek r6 done (83 rows). 33:25 epulābiminī (1554 image), 36:36 cōnseram (1554 image), 35:15 fīās high in rz.
- 12:11 UTC: usage 36% (line 51). Ezek r7 (ch 37–42) launched.
- 12:24 UTC: Ezek r7 done (79 rows). rz: genitive domūs (8:10, 18:15, 29:21, 35:15), 38:5 Libyēs; rz.tsv rebuilt after a csv-writer truncation (all 12 rows restored). Usage 40% (line 54). Ezek r8 (ch 43–48) launched.
- 12:32 UTC: Ezek r8 done (75 rows); rz 46:14 tertiā. Ezekiel applied (654 items, 1034 Apply lines ok; 77 edges accepted; doubled marks 0; tests OK; site OK; HUMAN 134; editions bullet).

## Daniel

- 12:32 UTC: audit Dan (capital 2, note 8, note opening 1, paren 10, spacing 1, trace 2; 12 packets); brief_dan.md. Usage 43% (line 58). Dan r1 (ch 1–3) launched.
- 12:39 UTC: Dan r1 done (68 rows); rz 1:6 Āzarīās. Usage 46% (line 60.8). Dan r2 (ch 4–7) launched.
- 12:48 UTC: Dan r2 done (76 rows); rz 7:25 et dīmidium (1554 OCR). Usage 49% (line 63). Dan r3 (ch 8–12) launched.
- 12:56 UTC: Dan r3 done (74 rows); rz 11:36 omnem deum. Daniel applied (219 items, 439 Apply lines ok; 33 edges accepted; doubled 0; tests OK; site OK; HUMAN 135; editions bullet).

## Hosea

- 12:57 UTC: audit Hos (after ? 4, note 3, paren 4, trace 3; 14 packets); brief_hos.md. Usage 53% (line 66). Hos r1 (ch 1–14) launched.
- 13:06 UTC: Hos r1 done (111 rows). Hosea applied (111 items, 170 Apply lines ok; 8 edges accepted; doubled 0; tests OK; site OK; HUMAN 136). 13:14 and 14:2 notes: Versiōnēs antīquæ → Græcē est (Vulgate differs); 14:2 by hos-audit-note14-2.md.

## Joel, Amos, Obadiah, Jonah

- 13:07 UTC: audits run (Joel name 1, note 1, paren 1, trace 1; Amos after ? 7, name 1, note 1, paren 1; Obad after ? 1, name 1, paren 1; Jonah note 1, paren 1); briefs brief_joel/amos/obad/jonah.md. Usage 63% (line 69). One reader for Joel, Obadiah, Jonah launched.
- 13:17 UTC: Joel (51 items, 89 ok), Obadiah (12, 18 ok), Jonah (26, 50 ok) applied; edges 4, 1, 4 accepted; doubled 0; tests OK; site OK; HUMAN 137. Joel 2:16 subrumes kept (1554 ſubrumes).
- 13:18 UTC: usage 71% (line 72). Amos waits; check at ~13:45.
- 13:44 UTC: usage 77% (line 80.75). Amos r1 (ch 1–9) launched.
- 13:53 UTC: Amos r1 done (81 rows). Amos applied (81 items, 132 ok; 12 edges accepted; doubled 0; tests OK; site OK; HUMAN 138).

## Micah to Malachi

- 13:55 UTC: audits run (Mic after ? 6, name 2, paren 2; Nah after ? 5, paren 1, trace 3; Hab after ? 5; Zeph after ? 2; Hag after ? 1, note 2, trace 1; Zech after ? 4, note 2, note opening 1, paren 13, trace 1; Mal after ? 12, doubled 1, note 1, paren 1, trace 1); briefs written. Usage 84% (line 85): readers wait for the 14:30 window.
- 14:31 UTC: new window, usage 0%. Reader for Micah, Nahum, Habakkuk launched.
- 14:44 UTC: Micah (55 items, 87 ok), Nahum (30, 50 ok), Habakkuk (25, 44 ok) applied; edges 3, 3, 2 accepted; Mic 6:16 Ambriāna in rz; doubled 0; tests OK; site OK; HUMAN 139.
- 14:44 UTC: usage 12% (line ~5). Holding; check at ~15:35.
- 15:40 UTC: usage 28% (line 22). Holding; hourly checks.
- 16:41 UTC: usage 58% (line 41; other sessions on the account). Holding; hourly checks.
- 17:41 UTC: usage 72% (line 60; other sessions). Holding until the 19:30 reset.
- 19:29 UTC: Nathan: "Continue now". Reader for Zephaniah, Haggai and Malachi launched.
- 19:40 UTC: Zephaniah (37 items, 77 ok), Haggai (25, 55 ok), Malachi (43, 79 ok) applied; edges 4, 2, 8 accepted; Hag 2:7 and Mal 2:16 notes cut in rz; doubled 0; tests OK; site OK; HUMAN 140.
- 19:41 UTC: new window (from 19:30), usage 14% (line ~4). Zechariah's reader waits; check at ~20:40.
- 20:40 UTC: usage 43% (line 22; other sessions). Zechariah waits; hourly checks.
- 21:40 UTC: usage 59% (line 41; other sessions). Zechariah waits for the 00:30 reset.
- 21:52 UTC (2 Maccabees session): merging main's 1 Maccabees work, the audit's HUMAN rows were renumbered: Lamentations 133 → 143, Ezekiel 134 → 144, Jeremiah 132 → 145 (1 Maccabees holds 133–134; 4 Esdras 132; final -i 141; 2 Maccabees 142). The next free decision number is 146.

## Second pass: length-only homographs

- 2026-12-17: `pipeline/quantity.py` extended with §6's pairs (*hic*, *occidō*, *cædō*, *jacēre*, *sōlum*, *lātus*, *mālus*, *līber*, *comedit*, the first persons plural); tests 18, all pass. 147 candidates in 47 books, read by Claude: 33 changes in 19 books (`data/review/<osis>-quantity.md`, 33 Apply lines ok), waiting for Nathan (decision 146 on acceptance). 1 Maccabees' three *Hoc audītō* (10:2, 10:77, 11:23) left to its workstation.
- 2026-12-17: Nathan: "Apply these changes". 33 Apply lines applied (decision 146; Decision lines filled), gold rebuilt for the 19 books, tests OK, `build … --only site` OK. The finder now gives 116: the 114 left as they are, and Matthew 11:19 *Vēnit, comēdit* and Proverbs 25:11 *māla* flagged the other way, as expected.
- 00:31 UTC: new window, usage 0%. Reader for Zechariah launched.
- 00:43 UTC: Zechariah (145 items, 236 ok) applied; edges 11 accepted; 1:3 Apply made unique, 5:3 sōlum dropped (solum, soil); doubled 0; tests OK; site OK; HUMAN 147. The Old Testament's audit is done.
- 00:43 UTC: Apocrypha begun: 3 Esdras flags (name 4, note 6, note opening 2, paren 12, trace 1), brief written. Usage 12% (line ~4): reader waits.
- 01:25 UTC: usage 27% (line 17; other sessions). 3 Esdras waits; hourly checks.
- 02:25 UTC: usage 47% (line 36; other sessions). 3 Esdras waits for the 05:30 reset.
- 05:30 UTC: new window, usage 0%. Reader for 3 Esdras launched.
- 05:43 UTC: 3 Esdras (35 items, 44 ok) applied; edges 21 accepted (new note 5:52); 1554 canvas 277 has 1502 and 7347 (kept, editions.md); doubled 0; tests OK; site OK; HUMAN 148.
- 05:44 UTC: Tobit flags (name 3, note 5, note opening 1, paren 13, trace 7), brief written (decision 93's parentheses kept). Usage 20% (line ~4): reader waits.
- 06:45 UTC: usage 48% (line 24; other sessions). Tobit waits for the 10:30 reset.
- 10:30 UTC: new window, usage 0%. Reader for Tobit launched.
- 10:43 UTC: Tobit (82 items, 99 ok) applied; edges 7 accepted; rz 2:1 apparāvissem (its dropped \p restored, tob-audit-p2-1.md); adp-assimilation.md 17 forms in 13 books applied (Num 22:25 adpressit changed in error and restored, decision 89); doubled 0; tests OK; site OK; HUMAN 149.
- 10:46 UTC: usage 17% (line ~5). Judith next; check at ~11:50.
- 11:47 UTC: usage 44% (line 24; other sessions). Judith flags (note 2, paren 7, trace 4), brief written; reader waits for the 15:30 reset.
- 15:29 UTC: Nathan: "Continue now". Judith reader launched (5-hour window at 97%, resetting 15:30).
- 15:50 UTC: Judith done: 39 items (34 high, 5 edge, all accepted), applied; 1:1 count 103 → 128; checks 0, tests OK, site built. HUMAN row 151.
- 15:52 UTC: usage 10% (line 7%). Wisdom flags (note 2, paren 5, trace 2), brief written; reader waits for the line (about 16:15).
- 16:04 UTC: usage 34% (line 11%; other sessions). Wisdom's reader waits until about 17:30.
- 17:30 UTC: usage 82% (line 38%; other sessions). Wisdom's reader waits for the 20:30 reset.
- 20:25 UTC: Nathan: "Continue now". Wisdom reader launched (window at 93%, resetting 20:30).
- 20:50 UTC: Wisdom done: 24 items (8 high + 19:2 Claude's, 15 edge, all accepted), applied; 19:2 eōsdem from 1554 canvas 395; checks 0, tests OK, site built. HUMAN row 153.
- 20:58 UTC: Wisdom committed to the log; Sirach flags (after ? 2, name 1, note 2, paren 60, trace 14), one brief for three readers in turn (0–17, 18–34, 35–51). Usage 6% at 20:35.
- 21:05 UTC: usage 23% (line 11%; other sessions). Sirach reader 1 waits until about 22:00.
- 22:00 UTC: usage 47% (line 28%; other sessions). Sirach reader 1 waits until about 23:15.
- 23:15 UTC: usage 67% (line 52%; other sessions). Sirach reader 1 waits until about 00:20.
- 00:20 UTC: usage 88% (line 73%; other sessions). Sirach reader 1 waits for the 01:30 reset.
- 01:27 UTC: Nathan: "Continue now". Sirach reader 1 (0–17) launched.
- 01:37 UTC: Sirach reader 1 done (8 rows; 1:1 count 234 → 266); Claude's rows 8:4 lignīs and 11:11 labōret, 1554 canvases 399 and 401 seen. Usage 5%; reader 2 (18–34) at about 02:02.
- 02:02 UTC: usage 13% (line 10%). Reader 2 at about 02:27.
- 02:27 UTC: usage 18% (line 18%). Reader 2 at about 02:43.
- 02:36 UTC: Nathan: "Continue now". Sirach reader 2 (18–34) launched.
- 02:46 UTC: Sirach reader 2 done (19 rows: 16 slips, 3 edge; 30:10 īnfrendeās kept, the collateral īnfrendeō; fidēj- unmarked in 12 settled places, for Nathan). Usage 29% (line 24%); reader 3 (35–51) at about 03:17.
- 03:17 UTC: usage 43% (line 34%; other sessions). Reader 3 at about 04:02.
- 04:02 UTC: usage 62% (line 48%; other sessions). Reader 3 at about 05:02, else after the 06:30 reset.
- 05:03 UTC: hold; usage 80% (line 67%; other sessions). Sirach reader 3 after the 06:30 reset.
- 06:31 UTC: window reset (usage 0%); Sirach reader 3 (chapters 35–51) launched.
- 06:55 UTC: Sirach done: sir-audit.md 33 items applied (7 edges accepted); 36:28 cōnsīdentī checked on 1554 canvas 413. HUMAN row 154. Next: Letter of Jeremiah and Baruch.
- 06:40 UTC: Letter of Jeremiah and Baruch prepared (flags: EpJer after ? 3, note 2; Bar after ? 1, note 3, paren 2, trace 1; brief_epjer_bar.md, one reader). Hold: usage 11% at 06:38 (window 06:30–11:30; other sessions). Launch when the line allows.
- 07:19 UTC: hold; usage 21% (line 16%; other sessions). Check again at about 08:20.
- 12:53 UTC: Nathan: "Continue"; Letter of Jeremiah and Baruch reader launched.
- 13:00 UTC: Letter of Jeremiah and Baruch done: epjer-audit.md 4, bar-audit.md 11 items applied (13 edges accepted). Next: Susanna and Bel.
- 13:01 UTC: Susanna and Bel prepared (flags: Sus note 2, paren 1; Bel note 1, paren 3; brief_sus_bel.md, one reader). Hold: usage 8% at 13:01 (window 12:50–17:50). Launch at about 13:35.
- 13:32 UTC: hold; usage 14% (line 13%). Launch at about 13:55.
- 13:55 UTC: usage 14% (line 21%); Susanna and Bel reader launched.
- 14:00 UTC: Susanna and Bel done: sus-audit.md 12, bel-audit.md 12 items applied (5 edges accepted). Next: 4 Esdras.
- 14:01 UTC: 4 Esdras prepared (flags: after ? 2, note 8, paren 10, trace 12; brief_2esd.md, two readers 1–8, 9–16); usage 17% at 14:01 (line 22%); reader 1 launched.
- 14:10 UTC: 4 Esdras reader 1 done (24 rows: 14 high, 10 edge; 1:40 Aggæī kept, decided in phase 2). Usage 20% (line 25%); reader 2 (9–16) launched.
- 14:21 UTC: 4 Esdras done: 2esd-audit.md 41 items applied (19 edges accepted); 14:31 sorte seen on 1573 canvas 658. Next: 1 Maccabees.
- 14:21 UTC: 1 Maccabees prepared (flags: name 15, note 7, note opening 1, paren 13, trace 14; brief_1macc.md, two readers 1–8, 9–16); usage 24% at 14:22 (line 29%); reader 1 launched.
- 14:36 UTC: 1 Maccabees reader 1 done (19 rows); 1:7 adsectātōrēs seen on 1573 canvas 669 (1554 hOCR canvas 575 the same); 4:10 memores este kept (1573 hOCR). Hold: usage 30% (line 33%). Reader 2 at about 14:52.
- 14:51 UTC: usage 30% (line 35%); 1 Maccabees reader 2 (9–16) launched.
- 15:01 UTC: 1 Maccabees done: 1macc-audit.md 29 items applied (16 edges accepted); 9:36 Medaba ingreſsi kept (1573 hOCR canvas 679). Next: 2 Maccabees, the last book.
- 15:01 UTC: 2 Maccabees prepared (flags: name 5, note 4, note opening 1, paren 18, trace 24; brief_2macc.md, two readers 1–7, 8–15); usage 34% at 15:02 (line 42%); reader 1 launched.
- 15:10 UTC: 2 Maccabees reader 1 done (21 rows: 11 high, 10 edge). Usage 38% (line 45%); reader 2 (8–15) launched.
- 15:20 UTC: 2 Maccabees done: 2macc-audit.md 43 items applied (18 edges accepted); 8:6 and 10:35 kept (1573/1554 hOCR). The Apocrypha's audit complete.
