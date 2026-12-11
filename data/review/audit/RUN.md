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
