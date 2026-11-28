# Ezra phase 2: where it stands

Begun 2026-11-27, straight after phase 1 (Nathan, 2026-11-18: take a new book all the way through stage 5 before
asking; the printed text waits for his approval, `../ezra1-10-transcription.md`).

Done:
- `../ezra1-10-draft-fixes.md` §1–2 (6:13 *prætor*, 8:34 *ad numerum*; Castellio's *G. … H.* at 8:5 and 8:10) applied
  to `text/draft/EZR.usfm`; the draft's unknown words with an internal u/v or i/j looked at (none wrong).
- `python -m pipeline propose Ezra 1-10` → `../ezra1-10-ch01.md` … `-ch10.md` and `text/draft/EZR.preview.usfm`
  (before any reader's calls): 280 items, 309 words unknown to every source (names).
- `python -m pipeline notes Ezra` → `../ezra-notes-candidates.md`.
- Brief: `BRIEF.md`; `merge.py` adapted from 2 Chronicles'.

| id | chapters | state |
|---|---|---|
| r1 | 1–3 | done: 13 layout, 29 forms; Cyrus' edict 1:2–4 nested as 2 Chr 36:23; ¶ 1:5 (1738), 2:36, 2:59, 2:64 (the list split); 3:11 the song reported, no poetry; draft fixes *benjamiticarum* 1:5, *Cariathjarimo* 2:25 (§3); asks: the ablative *-ā* on the list's names (names reader), 2:5 *Ārā* (Arah), 2:62 *hī, inquam,*, 2:70 *plēbeiī* |
| r2 | 4–7 | done: 42 layout, 36 forms; the letters quoted (4:11–16, 4:18–22, 5:7–17 with the elders' answer nested 5:11–16, 6:3–5, 6:6–12, 7:12–26); 7:27–28 a prose paragraph; ¶ 4:3, 6:6, 6:15 (for 6:16), 7:21; stops at 7:10 and a space at 6:2 mended (1738's slips); rule gaps *adfecisset*, *Adplicuerat* (rows added); asks: ¶ 6:6 or 6:12, 7:21 or 7:25; *dēditītiōrum* (Gaffiot *dēditīcius*); notes: *Chananæa* for וּכְעֶנֶת 4:10–11, 7:12; 6:3; 4:22 |
| r3 | 8–10 | done: 23 layout, 17 forms; Ezra's prayer 9:6–15 quoted (reopened at 9:10), Shecaniah 10:2–4, Ezra 10:10–11, the assembly 10:12–14; ¶ moved to sentence starts 8:23, 9:4, 10:5, added 9:10, 10:10; 10:27 comma → stop before *A Benai*; draft fixes *adjutoribus* 10:15, *Uel* 10:34, *liberos* 10:44 (§3); asks: 9:9 *Deum nostrum nōn relīquerimus* (Hebrew: God has not forsaken us; 1573 the same: notes), 10:28 *Benai* (Bebai; 1573 the same), *dēditīti-* |
| names | 1–10 | done: 268 forms rows; the ablative *-ā* on all 36 first-declension names in the lists (as 1–2 Kings and 2 Chronicles; six unmarked in the settled Numbers and Genesis, slips); draft fixes proposed 10:28 *Bebai*, 10:22 *Elioenais* (both also in 1573: §4 left for Nathan, not applied); *Eliōēnais, Zathoē, Cērōe* not *œ*; 154 rows on the Hebrew alone; noticed 2 Kgs 17:6 *Mediā* (Gaffiot *Mēdia*) |
| notes | 1–10 | done (`notes.md`, `notes-1554.md`, `docs/editions.md` § Ezra in 1554 and 1573): notes proposed 9:9 (*nōn relīquerimus*), 10:15 (*præfectīs*, near the bar); left out 7:12 with 4:10–11 (*Chananæa*), 5:4, 6:3; 1554's two annotations *IN ESDRAM* (6:2, 7:6) = 1738's two asterisks; both footnotes 1554's margins; asks 5:3 *ad eos* (1554, 1573, 1750) |
| p1 | 1–5 | done: 1 forms row (5:13 *hōc*); no word or layout errors; rule gap *depromsit* (row added, r1's 1:8 row respelled *dēprōmpsit*) |
| p2 | 6–10 | done: 3 forms rows (6:22 *septemdiālia*, 7:22 *corōs*, 8:27 *crātērēs*); no word or layout errors; 10:22 *Elionais* unmarked while §4 is open (if kept: *Eliōnais*); 10:1 *convenit* historic present; Luke 16:7 *cōrōs* (also 2 Chronicles p1) |

Merged 2026-11-27 (after r1–r3): rule rows *adfecisset, adplicuerat, adpellatos, adpendi, adpendissent, adpensa,
adsciscere, adscisceremus, adsciverant* (decision 37's family); draft fixes §3 applied (5 Apply lines); `merge.py` made
to accept a fix a reader had already written; `merge.py --write` (78 layout, 82 forms); `propose` rerun (13 “, 2 ‘,
balanced; 302 words unknown, nearly all names). Next: the names reader.

Names merged 2026-11-27: §4 not applied (Castellio's printing; Nathan's); `merge.py` carries §3 only; `merge.py --write`
(78 layout, 349 forms); `pipeline/macronize.py` `JV_KEEP_NAMES = {"Uel"}` so the j/v step keeps the name *Uel* (10:34)
with its capital (test added; tests pass; 2 Chronicles' propose unchanged); `propose` rerun (unknown 50).

After p1 and p2 (2026-11-27): rule row *depromsit → deprompsit*; `merge.py --write` (78 layout, 353 forms); `propose` rerun.

Summary for Nathan written 2026-11-27: `../ezra1-10-edition.md` (gate 2, 9 points); settled-book slips in `../settled-fixes-ezra.md` (8 Apply lines); tests pass; ledger in-review; HUMAN.md updated. Phase 2 through stage 5.
