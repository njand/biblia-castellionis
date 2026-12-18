# 2 Maccabees, phase 2: status

- **2026-12-17** Printed text approved (decision 142): `text/orig/2MA.usfm`. Draft `text/draft/2MA.usfm` (from the read lines; 7:7
  numbered at *Hoc pacto*, `../2macc1-15-draft-fixes.md` 1). Parallels: the Clementine Vulgate, Brenton, the WEB.
- **2026-12-17** Maps written by Claude (`maps.md`): all three checked against 1738's numbering through `parallel.aligned`.
- Next: `propose 2Macc 1-15`; verse readers (prose, ~558 verses: three readers by chapter blocks, one at a time); a notes reader;
  merge; draft fixes; previews; a proofreader; the edition summary `../2macc1-15-edition.md`.
- Pace: 19%/hour, all sessions; one agent at a time; check usage before each launch (memory `pace-subagents`).
- Don't touch any 1 Maccabees file (another workstation).
- **2026-12-17 13:15Z** `propose 2Macc 1-15` run (`../2macc1-15-chNN.md`, `text/draft/2MA.preview.usfm`). `BRIEF.md` and `merge.py`
  written (r1 1–4, r2 5–8, r3 9–12, r4 13–15). Usage 66% at 13:10Z with the window resetting at 14:30Z: r1 waits for the reset.
- **2026-12-17 13:40Z** Nathan: "Continue working now". Usage 73% with 50m to the reset (last hour: 73% + a reader stays under ~95%): r1 (1–4) launched.
- **2026-12-17 13:55Z** r1 (1–4) done: 159 layout rows, 78 forms, merge --partial clean (`r1.md`). Its seven misprints checked in
  1750 and written as draft fixes 2–8 (Apply lines ok; to apply once all rows are merged). For the edition: the two letters
  (1:1–2:19 in 1738's ids; the brief's 2:19–32 was the WEB's numbering, the preface is 1738's 2:20–33) unquoted, each salutation
  opening its letter; a paragraph added at 2:25 inside the preface; 3:37's stop made a comma before Heliodorus's quoted answer;
  Jeremiah 2:1–3, 2:7–8 and Moses 2:11 unquoted (accusative and infinitive); *Onīās* (no dictionary marks it); *Cælēsyria* against
  3 Esdras's *Cœlēsyria* (to decide); connecting relatives after a colon made new sentences (1:12, 1:20, 1:31, 4:19, 4:48).
  Usage 84% at 13:55Z (r1 cost ~11%): r2 waits for the 14:30Z reset.
- **2026-12-17 ~14:00Z** Nathan: "Do one more reader." r2 (5–8) launched at 84% (his order, before the reset).
- **2026-12-17 ~14:20Z** r2 (5–8) done: 136 layout rows, 45 forms, merge --partial clean (295 rows so far; `r2.md`). Its misprints
  are draft fixes 9–25 (8:8 *hominum* → *hominem* new, the Greek and 1750). To decide at the edition: *Cœlēsyria* (1738 *Coele-* 8:8,
  *Caele-* 3–4) one form; 8:19 *Sennacheribum* against the settled *Senacheribus*; 5:3 *āere* (air), the preview's *ære* from the
  ae rule: search the book for *aer-* forms; *fustigio*/*fustigium* kept (1750 the same); paragraphs added at 5:27, 7:26, 8:16, the
  WEB's 6:24 moved to 6:23; Eleazar 6:24–28 quoted from *Neque enim*.
- **2026-12-17 14:45Z** Nathan: "Yes, go on" (r3, r4 under the pace). New window (resets 19:30Z) already at 22% at 0h46 (line ~14%, other sessions): r3 waits until about 15:40Z.
- **2026-12-17 16:09Z** Usage 42% at 1h39m (line ~31%); other sessions alone ran ~22%/hour since 14:30Z (this one idle). r3 still held.
- **2026-12-17 16:44Z** Usage 59% at 2h14m (line ~42%); the other sessions ran ~29%/hour. r3 held to the 19:30Z reset.
18:20Z Nathan: "Do the next run now". Usage 76% with 1h10m left; r3 (9-12) launched (est. lands under ~90%). Sleep bwafgrioa stopped.
18:34Z r3 done: 151 layout, 71 forms rows; merge --partial no problems (446/194). Misprints 9:2, 9:29, 11:34 checked in 1750 text.txt → draft fixes 26-28. Open: letters as own paragraphs?, capitals in addresses (Esther keeps RĒX MAGNUS), Sositheo/Dositheus 12:24, Zacchaeo vs Zachæus, Coelesyria (1738 Coele- at 8:8, 10:11), Chasleu/Casleu, Machabæ- macrons, Philomētor, 11:31 ūtī (search book).
19:12Z Nathan: "Start r4 now". Usage 84% with 55m left; r4 (13-15) launched.
19:26Z r4 done: 112 layout, 63 forms; merge --partial no problems, 558 layout / 257 forms (every verse). Misprints checked in 1750 → draft fixes 31-37; verse starts 13:2 and 14:14 inside a word → draft fixes 29-30 (by hand) and data/review/2macc-orig-fixes.md (printed text; page not yet seen). Open (r4): Nicanor/Eupator -ōr- vs -or- oblique, Sennacheribi, Razis, Berroeam, 8:23 datā tesserā, 13:15 watchword, 13:9 vs 13:10 paragraph, 14:11 and 14:34 paragraphs.
19:31Z Draft fixes 2-37 applied (34 Apply lines); 13:2 and 14:14 verse starts moved by hand in the draft and r4's rows (fixes 29-30). The fixes' word changes carried into r1-r4 rows (8:33 'in patria' and 2:18 corrected by hand after a case-blind match). merge.py loop to r1-r4; full merge: no problems, 558 layout / 257 forms; --write → data/decisions/2Macc.layout.tsv, .forms.tsv. propose 2Macc 1-15 rebuilt preview and ch files: 558 layout lines applied; one quote flag, 7:6 ‘Et suis propitiabitur.’ inside the speech (meant). Next: names-forms (Coelesyria, Sennacheribus, Sositheo, Zacchaeo, Chasleu/Casleu, Machabae-, Nicanor/Eupator -or-, Philometor, Razis, Berroeam), ūtī search, notes reader, proofreader.
19:36Z New window (1%). names-forms.tsv: 37 rows (Nicanor and Eupator obliques short per Gaffiot; Māchabæ- long a; Zacchæō) + 8:23 datā tesserā; names kept in Castellio's spelling per book (Cælē-/Cœlēsyria, Chasleu/Casleu, Sennacherib-, Berrœam, Zacchæo), as 2 Sam/2 Kings/2 Chr names readers did. Merged (558/296), preview rebuilt. ūtī search: only 2:8 utī (the conjunction, right). Nathan asks whether utī should be uti like mihi: brief.md's short-final list has mihi tibi sibi ubi ibi only; 24 settled utī in 11 books (Gaffiot ŭtī). Put to Nathan. Notes reader launched (notes-brief.md).
19:48Z Notes reader done: notes.md, 4 notes (1:1 head note, 4:40 tyranno, 12:24 Sositheo = Castellio's own in 1573/1554, 12:36 Gorgianis); 3 footnotes Castellio's (1573/1554), none proposed; 7:7 numbered in 1573; title Māchabæōrum / Liber Secundus; 14:9 start for Nathan (1573 at His omnibus perspectis). docs/editions.md section added. review check 4 ok.
21:19Z Decision 141 (final -i): sīcuti short, ibīque long, utī/velutī long; 111 settled Apply lines applied, gold rebuilt; brief.md rule rewritten; macronize SHORT_FINAL + sicuti (tests OK). 2MA preview rebuilt: sīcuti ×2, 2:8 utī kept.
2026-12-18 03:50Z Nathan: "Finish 2 Maccabees phase 2". Usage 78% with 1h44m left (line ~62%): proofreaders wait for the 05:30Z reset. PROOF.md written (p1 1–8, p2 9–15). The audit's second-pass finder run on the preview (`quantity.md`, no gold yet): 7 candidates, all real (5:3 mōtūs, 6:12 cāsūs, 6:31 and 7:7 Hōc pactō, 7:37 cruciātūs, 9:22 ex hōc morbō, 14:46 hōc modō) → names-forms.tsv; merge --partial clean (558/303). 13:2 and 14:14 seen on the page (leaves 1149 line 31, 1151 line 6, not 1148/1150): the margin's 2 and 14 at those lines' starts, the verses beginning *et cum eo* and *Tum extranei* (`../2macc-orig-fixes.md`). 1 Maccabees' head note already tells the Josephus history: this book's head note to be shortened.
2026-12-18 ~04:00Z 14:9 (notes §G 3): leaf 1150, column 2, page image: the margin's *9* stands beside *bens   Nam eorum, quos dixi, im-*, and *His omnibus perspectis* opens a line with no number. So 1738 itself sets the boundary at *Nam eōrum* (not a number beside the wrong line, as 13:2 and 14:14). **Kept** under decision 90, as 4:35 and 6:22 where 1573 also differs (§G 4); 1573's place recorded in the edition summary.

2026-12-18 ~06:00Z p1 (1–8) and p2 (9–15) done: 58 forms + 4 layout rows (Onias bare, 13 rows; chapter 11's letters their own paragraphs). Draft fixes 38–40 (exseruit, adjudicabat, adjuturos) applied, carried into r1–r3 rows. Rules added (decision 30): contemtionem, adparuisse, octogintaquinque, trigintaquinque, vicesimoquinto, vicesimaquinta; 12:1's forms row split in two. merge --write 558/347; propose rebuilt; notes check 4 ok; tests OK. Edition summary ../2macc1-15-edition.md written; waiting on Nathan.
2026-12-18 ~06:40Z Nathan: "Yes, as recommended" (decision 150). Notes applied (4), title set, preview → text/2MA.usfm, draft and preview removed; text/orig 13:2 and 14:14 moved by hand; ledger 2Macc.1–15 settled (rows added; Sus.1, Bel.1 corrected); gold 2Macc 558; tests OK; site built (2Macc). HUMAN 150, CLAUDE.md, docs/editions.md updated. Not committed.
