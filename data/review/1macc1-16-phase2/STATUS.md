# 1 Maccabees, phase 2: status

- **2026-12-16** Printed text approved (decision 133): `text/orig/1MA.usfm`. Draft `text/draft/1MA.usfm` (from the read lines).
  Parallels: the Clementine Vulgate, Brenton's Greek and the WEB (`sources/parallel/<key>/1Macc.tsv`). Models: `../2esd1-16-phase2/`
  and `../sir1-51-phase2/` (their briefs, merge.py, STATUS).
- **Pacing** (Nathan, 2026-12-16): one agent at a time, except to fill a 5-hour window to ~99% just before its reset.
- **Maps done** (23:00Z; `maps.md`): 1Macc rows in vulgate/lxx/web.map.tsv (the web stub replaced), monotonic; each source drops only
  the wrath sentence (Vulgate 1:67, Greek/WEB 1:64); 1738 verses with no source verse of their own: 1:32, 4:15, 4:24, 5:69, 6:46,
  11:12, 11:67, 11:70, 15:12, 16:12 (+ 1:4, 1:47, 1:52, 12:54, 13:53 for Brenton/WEB). For Claude: 15:11–12 (Castellio's order
  reversed; mapped monotonic, his 12 empty) and 11:12. Maps reader ≈17% of the 5-hour window.
- `propose 1Macc 1-16` run (`../1macc1-16-chNN.md`, `text/draft/1MA.preview.usfm`); `notes 1Macc` → `../1macc-notes-candidates.md`.
  Briefs written: `BRIEF.md` (verse readers), `notes-brief.md`; `merge.py` after 4 Esdras's.
- **r1 (1–3) done**: 194 layout, 75 forms rows, merge clean (`r1.md`). Prose throughout (the verse-like passages recast by Castellio
  as prose); 1:42–52 decree and several speeches unquoted as reported speech. Draft fixes proposed: 2:1 *Matthathias* →
  *Mattathias* (1750), 3:44 *con venit* → *convenit*: then its 2:1 layout/forms and 3:44 forms rows need the fixed words. To decide:
  2:65 *Simeon* (1738 and 1750, the Greek's Συμεών) against *Simon* elsewhere; 3:37 *adsumta* has no rule; names *Jonathān*,
  *Phīnees*, *Lȳsiās*, *Jōhannēs* as the settled books (not the brief's).
- **r2 (4–6) done**: 193 layout, 83 forms rows, merge clean (`r2.md`). Prose; the Gileadites' letter 5:10–13 quoted in the
  paragraph; four paragraphs inside a verse (4:51, 5:8, 5:39, 5:44). Draft fix: 5:8 *occupavit.Deinde* → *occupavit. Deinde*. To
  decide: 5:52–53 stop → comma; 6:32–33 *Bethzacharīam* (the *-īās* rule on a place); 5:15 *Ptolemajenses* (draft j) against 12:48
  *Ptolemaenses*; 4:57 *hostia* for *ostia*. Rule gaps: 6:53 *consumserant*, 6:43 *belluis* (*bēlluīs* half applied).
- **r3 (7–9) done** (~03:30Z): 155 layout, 81 forms rows, merge clean (`r3.md`). The Romans' decree 8:23–32 quoted, its own
  paragraph (Ezra 4:11 style), reopened at 8:31; paragraph added at 8:12 (over 250 words). Draft fixes: 7:5 *adpetebet* →
  *adpetebat*, 8:23 *ab ei* → *ab eis*, 9:9 *inquinnt* → *inquiunt* (then its 9:9 layout row), 8:30 *detraxerintue* →
  *detraxerintve* (u/v pass). To decide: 7:41 *Sennacheribo* (settled *Senacheribus*); 9:36–37 *Iambris*/*Iambrinos* (I not J);
  7:45 *Gasera* / 9:52 *Gazara*. Preview macrons corrected by forms rows: *Nīcānoris*, 9:45 *palūs*, 9:35 *sua*.
- **Letters ruled by Claude** (03:30Z; sent to r4, in r5's prompt): a letter longer than three or four verses opens a paragraph of its
  own after its frame (Ezra 4:11–22, r3's 8:23); a short one stays in the frame's paragraph (r2's 5:10–13; 3 Esdras 2:17).
- **Notes reader done** (~03:45Z; `notes.md`, 7 items, `review check` ok against the preview): 1:1 head note (the *Admonitio*;
  the Josephus history before 1 Macc in 1554/1573, not in 1738), 8:8 (*Lycaoniam, Myliada, Lydiam*, Livy 38.39 *Milyada*; reading and
  margin in 1554 and 1573), 10:30 (*transiordaninæ* added from Josephus), 12:50, 13:54, 8:5, 1:64 (the wrath sentence his omission).
  All 11 footnotes Castellio's margins (1554, 1573); 1738 drops a 12th (9:62 *Bethalaga vocat Iosephus*). Title proposed `\mt1
  Machabæōrum` / `\mt2 Liber Prior` (*Māchabæōrum*? Gaffiot long a: to decide). For Nathan: the head note's Josephus sentence; 1:64;
  *Prior* or *Prīmus*. `docs/editions.md` section "1 Maccabees in 1554 and 1573" added.
- **Draft fixes 1–8** (chapters 1–9, `../1macc1-16-draft-fixes.md`) applied to `text/draft/1MA.usfm` (03:55Z, all ok);
  `claude-layout.tsv` 8 rows with the fixed words; r1-forms 2:1 *Mattathīās*, r3-forms 7:41 *Senacheribō*. 2:65 *Simeon* kept (for Nathan).
- **r4 (10–11) done** (~04:05Z): 164 layout, 68 forms rows, merge clean (706 so far; `r4.md`). Letters by the rule: 10:18–20,
  10:52–54, 10:70–73 in their frames; 10:25b–45 (\p inside 10:25; reopened at 10:34, 36, 38) and 11:30–37 (11:32–37 nested ‘…’) their
  own. To decide: addresses' capitals (r4 kept *REX DEMETRIUS* as Esther; r3 made 8:23 *QVOD* → *Quod*: one treatment); the comma
  after a subject following a participle phrase (r3 7:19, r4 10:49 …: kept); *Ēmalchum*. Draft fixes in `r4.md` (to add as 9–):
  10:49 *ugna*, *fugerun*; 10:68 *dolorc*; 11:6 *consalu arunt*; 11:9 *v*, *elocare*; 11:14 *empestate*; 11:49 *dexreram* →
  *dexteram* (1750; or *dextram* as 11:62, 66); 10:14 *deserverant* (u/v slip); 11:71 *Ionathanenses* ×2 (i/j slip). Rule gap: 11:56 *belluas*.
- **Draft fixes 9–16** (r4's, chapters 10–11) applied (04:10Z, 10 Apply lines ok); `claude-layout.tsv` 8 more rows.
- **p1 (1–8) done** (~04:25Z; `p1.md`): 21 forms rows, no layout rows, no misprints missed; merge clean (904/403). Agrees with the
  readers' edge calls. For Claude: rule gaps *adprobantes* 1:44, *adpropinquaret* 3:16 (→ app-), 3:23 *irruit* (settled mixed),
  *adsumta*, *consumserant*, *belluis*, 5:19 *prælio* (book's only præ-); 2:65 *Simōn* recommended (Nathan's); *Gasera*/*Gazara*
  kept; 5:15 *Ptolemāiēnsēs* by a forms row; initial I missed: 9:36–37 *Iambris*, *Iambrinos*, ch. 12 *Ionathanemque*,
  *Ionathanenses* (→ J, draft fix or rule); r5/p2 to match *Mattathīā*, *Mōdīnī*, *Jamnīam*, *Bethsūram*, *Nūmēnium*; the title's
  *Māchabæōrum* against the text's unmarked *Machabæus*.
- **r5 (12–16) done** (~04:35Z; `r5.md`): 222 layout, 89 forms rows; merge clean, all 928 verses. Long letters their own
  paragraphs (12:6–18, 13:36–40, 14:20–23, 14:27–45 reopened 14:35, 15:2–9, 15:16–21), 12:20–23 in its frame; the decree closed at
  14:45; 15:11–12 in Castellio's order; 14:4–15 prose. To decide: 13:36 *REX DEMETRIUS* capitals vs 8:23 *Quod*; 12:48 *Ptolemāēnsēs*
  vs 5:15; 14:29 *Jaribi* vs 2:1 *Joaribo*; 14:23 frame outside the nested decree. Draft fixes in `r5.md` (as 17–).
- **Draft fixes 17–21** (r5's) applied (04:40Z, 6 ok); `claude-layout.tsv` 6 more rows; merge clean (928 layout, 416 forms).
- **p2 cut off** by the 5-hour limit (~05:00Z) before saving anything; resumed from its transcript at 08:02Z after the reset.
- **Rules** (08:10Z, decision 30's standing rule, `data/rules/orthography.tsv`): adpellari, adpetens, adpetere, adpetebat,
  adpositiciorum, adprobantes, adpropinquaret → app- (decisions 37/89); consumserant → consumpserant; belluis, belluas → belu-
  (decision 42). Not rules: 3:23 *irruit* stays (the classical survey's stem *irrui-* assim, 108 : 19); 5:19 *prælio* as printed
  (the settled books keep *prælium* 5× beside *prœlium*).
- **Participle comma** (08:20Z, Claude): the comma closes a participle phrase standing before its subject, not the subject from
  its verb, as the audited 2 Chr 13:19 and 1 Sam 16:21 (accepted under the audit's standing order): 14 rows in `claude-layout.tsv`
  (7:19, 7:39, 7:47, 9:11, 10:49, 10:78, 10:86, 11:47, 11:51, 11:60, 12:52, 13:41, 13:47, 16:6); 16:22 left. Told p2.
- **p2 (9–16) done** (~08:40Z; `p2.md`): 14 forms, 8 layout rows; draft fixes 22–24 (10:30 *transiordaninae*, 15:32
  *suppellectile*, 9:36–37 *Iambris*/*Iambrinos*) applied with their `claude-layout.tsv` rows. Recommends ordinary case for the
  senders' headings (Claude keeps the capitals; a question for Nathan); *Gaza*/*Gazara*, *Joaribo*/*Jaribi*, *Ptolemāiēnsēs*/
  *Ptolemāēnsēs* kept as printed.
- **Merged** (`merge.py --write`: `data/decisions/1Macc.layout.tsv` 928, `.forms.tsv` 435) and `propose 1Macc 1-16` rerun (176
  paragraphs; 10:25's quotation flag a false alarm: `layout_of` gives the paragraph inside 10:25 to 10:26). `notes.md` items 2, 3,
  4, 6 re-anchored (7 ok). **Edition summary written** (`../1macc1-16-edition.md`); waits on Nathan.
- **Address capitals** (Claude): kept as the readers set them. 1738 prints the senders' headings in capitals (10:18 *REX ALEXANDER*,
  10:25 the whole salutation, 11:30, 11:32 *REX* alone, 13:36), as the settled Esther's *RĒX MAGNUS ARTAXERXĒS*; 8:23 *QVOD* is the
  decree's opening word, set as an opening word (*Quod*). Two different things, not a clash.
- **Title and name**: `names-forms.tsv` *Māchabæus* ×6 (Gaffiot *Māchăbæī*; no settled book has the name); the title to be
  `\mt1 Māchabæōrum` / `\mt2 Liber Prior`.
- **Launched**: p2 (9–16; 04:40Z). **Then**: Claude merges (`merge.py --write`), reruns `propose 1Macc 1-16`, rules for the spelling
  gaps, decides the open calls, writes `../1macc1-16-edition.md`.
- **Launched** (done): p1 (1–8; ~04:00Z, `PROOF.md`, the window at 68%); p2 (9–16) after r4 and r5.
- **Launched**: r5 (12–16; 03:31Z, the window at 62%). r3 (7–9; ~03:16Z), then r4 (10–11) and the notes reader (~03:20Z) beside it: Nathan, 2026-12-17, use the rest of the
  week's quota before its 07:00Z reset, with workers that save as they go.
- **Next, in order**: r5 when a worker finishes; verse readers by chapter blocks (`BRIEF.md`, after 4 Esdras's), one at a time;
  the notes reader (`notes-brief.md`); merge, draft fixes (`../1macc1-16-draft-fixes.md`), previews; proofreaders p1–p2; the edition
  summary `../1macc1-16-edition.md`.

- **Settled** (2026-12-17, Nathan: "Yes, as recommended", decision 134): notes 1–7 and 2:65 *Simōn* applied to the preview, the title
  set (`\mt1 Māchabæōrum` / `\mt2 Liber Prior`), the preview moved to `text/1MA.usfm` (the draft and `text/draft/` removed); gold
  rebuilt (928 verses); ledger `settled`; tests OK; the site builds (16 chapters, the notes shown). HUMAN.md and CLAUDE.md updated.
