# 4 Esdras, phase 2: status

- **2026-12-15** Printed text approved (decision 119): `text/orig/2ES.usfm`. Draft `text/draft/2ES.usfm` (from the read lines,
  BSB paragraphs: none for this book). Parallels: only the WEB (`sources/parallel/web/2Esd.tsv`); the Clementine Vulgate here and
  Brenton lack 4 Esdras.
- **Next, in order** (models: `../sir1-51-phase2/` and `../epjer-bar-phase2/`, their briefs):
  1. Maps reader: the WEB's 2 Esdras to 1738's ids (`web.map.tsv` rows after Bel; chapter 7's 36–105 unaligned, its 106–140 →
     1738's 36–70; the readers' numbering notes in `../2esd1-16-readers/STATUS.md`); `=` rows for vulgate/lxx not needed (no text).
  2. `propose 2Esd 1-16`, then verse readers (layout and forms, prose; ~872 verses: three or four readers by chapter blocks),
     merge, previews; a notes reader beside them (the 34 footnotes: Castellio's margins? 1554/1573; the 8:3–4 gap; head note on
     what 4 Esdras is in his Bible); a proofreader; the edition summary `../2esd1-16-edition.md`.
- Pace: 19%/hour, all sessions; up to ~98% when the others are on hold or near the reset (memory `pace-subagents`).
- **2026-12-15** Maps written by the maps reader (`maps.md`; `web.map.tsv` rows after Bel): checked through `parallel.aligned('web',
  '2Esd')`, 863 of 872 verses with WEB text, the nine without (3:34, 9:14, 9:18, 10:60, 11:14, 14:20, 14:46, 15:61, 16:19) inside
  the verse before. `propose 2Esd 1-16` run. Five verse readers (`BRIEF.md`, r1–r5 by chapter blocks) and a notes reader
  (`notes-brief.md`) launched; `merge.py` adapted from the Letter/Baruch one. Then: merge, draft fixes, previews, proofreader.
- **2026-12-15, paced** Six agents at once broke the 19%/hour line (Nathan asked why; the "on hold" exception was the last window's).
  r2–r5 and the notes reader told to save and stop: r2, r3, r4 wrote no rows (their `.md` say where to resume: 5:1, 8:1, 11:1); r5
  none either, its chapter 14 calls in `r5.md`, among them **14:14/15 *tem|poribus*, a word split by 1738's verse numeral, and 14:17
  *falso, Iamiam*** (to check against 1750 for the draft fixes). r1 (1–4) runs on alone; the rest resume one at a time under the line.
  The notes reader paused too, nothing proposed: its findings so far and "Where I stopped" are in `notes.md` (4 Esdras at about 1573
  canvases 645–659, 1554 canvases 553–565; the *Octauius Augustus* footnote's only hit 1573 canvas 745, unverified).
- **2026-12-15** r1 (1–4) done: 177 layout rows, 49 forms, `merge.py --partial` clean (`r1.md`). For the proofreader and Claude:
  4:52 left open (r2's 5:1 must reopen with “); 1–2's oracles after *Haec dicit Dominus* unquoted as Jeremiah's, 2:34–41 quoted (or
  unquoted as the author's voice: to weigh); paragraph at 1:37 (1738's one indent) not the WEB's 1:38; 1:9–11 one question;
  **2:18 r1's *Ēsājam* against the settled *Ēsāiam* (7×, never *-j-*): make it *Ēsāiam***; 3:4 *Dominator* / 4:38 *dominator* kept as
  printed (one form to choose). Draft fixes for `../2esd1-16-draft-fixes.md`: 1:2 *He is* → *Helis* (1750), 3:1 *incubili* → *in
  cubili*, 3:35 *re liquorum* → *reliquorum*, *inve nietur* → *invenietur*; u/v left in the preview: 3:23 and 5:47 *interuallo*, 11:20
  *interualla*, 4:41 *vuluae* (a rule gap: the orthography rules have no row for them).
  Usage 65% at 2h28m (line ~47%): r2 waits until about 15:55Z.
- **2026-12-16** r2 (5–7) done after resuming: 184 layout rows, 29 forms, merge clean (361 rows so far). Its five misprints are draft
  fixes 10–14. For the proofreader and the summary: 7:26 paragraph added (not in the WEB); 6:49 the WEB's break folded into the fifth
  day; 7:14 full stop (1750 *reposita.*); 5:52 and 6:33–34 left unquoted as indirect; 5:37 *produc* kept (old imperative, 1750 the
  same); 6:42 *aquis* (1750 *aquas*) kept; **7:40 *Sennacheribi* against the settled *Senacheribus* (20×): to decide**; 5:16
  *Salathiel dux populi* (WEB *Phaltiel*; 3:1 Ezra is *Salathiel*) for the notes reader. r2 cost ~14% of the window (211k tokens).

## r3 (8–10) done, 2026-12-16 ~07:45Z
167 layout and 28 forms rows; merge --partial clean (528). Seven misprints added to the draft fixes (15–21). To decide at the edition: paragraphs added at 8:6, 8:26, 10:50; 8:2's At ego: paragraph inside the verse; 8:20's heading outside the prayer's quotation; 9:30–31 and 10:14 unquoted; 9:20's broken sentence (note?); 9:32 comparuit kept (1750 comparauit); 9:38 disscissis for the rules; ad- rule may need adparuisti. r5: 14:3 adparvi → adparui.

## r4 (11–13) done, 2026-12-16 ~08:10Z
155 layout and 38 forms rows; merge --partial clean (683). Four misprints added (22–25). For the edition: the lion's speech 11:38–46 one quotation (not nested as the WEB); \p inside 12:3, 13:13, 12:45, 13:20; paragraphs added 12:22, 12:31, 13:25, 13:39; 12:41 ? → comma; 13:20 comma → full stop; 11:31 adsectabant kept; 12:32 ventus and 13:3 illum hominem for the notes reader; Arsareth unmarked.

## r5 (14–16) done, 2026-12-16 ~08:25Z
189 layout and 53 forms rows; merge --partial clean (872 layout, 196 forms). Six misprints added (26–31; 27 two Apply lines). For the edition: 15–16 unquoted as oracle, (inquit Dominus,) brackets to commas; 14:22 sancto spiritu lower case (capital?); ! at 16:1, 16:17; many paragraphs added in 16; 16:42–45, 16:58–63 kept prose; 16:35 absumtis has no rule (absumptis); 14:44 204 books for the notes reader. After the fixes, rows 14:3, 14:14–15, 15:41, 16:25 need the same change.

## Merged and fixed, 2026-12-16 (Claude)
- Notes reader done: 8 notes (1:1 head note with the Admonitio, 5:16, 9:20, 12:13–15, 12:32, 13:3, 14:44, 16:51), the 34 footnotes all Castellio's margins (1573), 8:3–4 numbered in 1573 (recommend numbering them in the edited text, keep 1738's skip in text/orig/: to Nathan), title `\mt1 Esdræ` / `\mt2 Liber Quārtus`; docs/editions.md section added.
- Draft fix 32 added (2:18 *Esajam* → *Esaiam*, the draft's i/j pass); r1-forms 2:18 set to *Ēsāiam*.
- All 32 draft fixes applied to text/draft/2ES.usfm (33 Apply lines ok; the draft before is not kept in the repo).
- claude-layout.tsv: 27 rows, the readers' rows with the fixed words (6:56, 9:26, 14:17, 15:48 already right in the readers' rows). names-forms.tsv: 1:1 *Liber* (short i).
- merge.py --write: 2Esd.layout.tsv 872 rows, 2Esd.forms.tsv 197. propose 2Esd 1-16 rebuilt the preview and ch files: 872 layout lines applied; quotation flags 4:14, 4:15, 4:35 (‘…’ inside the angel's speech, meant), 4:41/4:43 (Ezra's reply inside the verse, meant), 4:52 (left open, 5:1 reopens: meant).
- Next: a proofreader on the preview; then 2esd1-16-edition.md.

## p1 (1–8) done, p2 (9–16) started, 2026-12-16 ~08:25Z
p1: 27 forms rows and 1 layout row (4:38 *Dominator*); draft fix 33 (7:54 *injucundis*) added and applied, its row in claude-layout.tsv; 11 rules added to orthography.tsv under decision 30's standing rule (promtuaria, intelligendi, intelligitur, negligitur, adpareatque, eumdemque, adpellandus, absumtis, adparuisti, adparui, disscissis). 7:40 *Senacheribī*: r2's forms row set to the single n, but a forms row cannot change the spelling (the preview keeps *Sennacheribi*): to Nathan in the edition summary with an Apply line, as Sirach 48:19. Merged (872 layout, 224 forms) and the preview rebuilt.

## p2 (9–16) done, 2026-12-16 (Claude)
24 forms and 2 layout rows; no misprints missed. 8 more rules added (adprobaveris, adspectusque, adparebatque, adspexitque, eamdemque, meipsam, temetipsam, temetipso; settled Ezekiel 22:3 temetipsam and 29:3 temetipso stay as settled: to Nathan). 12:1–2's stray `\p` in text/orig/ checked on leaf 1087 (no indent): proposed in ../2esd-orig-fixes.md, to apply by hand. Merged (872 layout, 248 forms), preview rebuilt. Next: the edition summary.
