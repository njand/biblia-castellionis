# Nehemiah phase 2: where it stands

Begun 2026-11-27, straight after phase 1 (the printed text waits for Nathan's approval, `../neh1-13-transcription.md`).

Done:
- `../neh1-13-draft-fixes.md` §1–3 applied to `text/draft/NEH.usfm` (four slips, four accents, the mark at 9:7, *adjuvi*,
  *adjuto*).
- `python -m pipeline propose Neh 1-13` → `../neh1-13-ch01.md` … `-ch13.md`, `text/draft/NEH.preview.usfm` (406 items,
  499 words unknown, nearly all names); `python -m pipeline notes Neh` → `../neh-notes-candidates.md`.
- Briefs: `BRIEF.md`; `merge.py` adapted from Ezra's.

| id | chapters | state |
|---|---|---|
| r1 | 1–3 | done: 16 layout, 57 forms; Nehemiah's prayer 1:5–11 one quotation; the king's dialogue quoted 2:2–8; 1:3, 2:17–20 reported; *Eram autem rēgis prægustātor.* kept at the end of 1:11's paragraph (or ¶); ¶ 1:4, 3:13, 3:20; rule gap *contemtione* (row added); asks: 3:13 *Hanum* vs 3:30 *Hanun*; notes: 1:1 no superscription, 3:20 *ad montem* ("earnestly"), 3:8 *Haracaimi*, 3:13 *fimāriam* |
| r2 | 4–7 | done: 33 layout, 128 forms (96 names, mostly Ezra 2's forms in 7:7–65; *Tōbiās* short *i* as Ezra); speech quoted 4:2, 4:3, 5:2–5, 5:8, 5:9–11, 5:13, 6:6–7; the short prayers unquoted as the BSB; ¶ 4:16, 5:6, 6:10, 7:39, 7:61, 7:66; 7:73b no ¶ (as the settled moved chapters); 5:13 stop added (1738's slip); asks: 4:2's parenthesis inside the quotation; 7:4–38 258 words (split at 7:8?); notes: 6:9, 4:13, 7:19, 7:43 |
| r3 | 8–9 | done: 19 layout, 50 forms; 8:6, 8:9–10 (the aside outside the marks) quoted; the Levites 9:5b–6 (poetry: 9:5b two lines, 9:6 the BSB's seven), Ezra's prayer 9:7–38 quoted from *“Tū Jōva Deus es,” inquit Esdrās, “quī …* (prose, ¶ 9:7, 9:16, 9:22, 9:32); ¶ 8:8, 8:16; rule gap *intelligeretur* (rows added for the book's three *intellig-*); asks: the prayer as prose though the BSB sets 9:6–37 as verse; 9:22–31 254 words (split at 9:27?); `\p` or `\m` at 9:7 |
| r4 | 10–13 | done: 19 layout, 141 forms (110 names from Ezra, the settled books, 2 Chronicles); ¶ 10:32, 11:10, 12:22 (optional), 12:31; 13:17–18, 13:26–27 quoted; the covenant 10:28–39 unquoted (reported, then "we"); asks: quote the covenant?, ¶ 12:31 or 12:38, 11:30's stops in the list; notes: 10:26 Hanan, 12:36 Gilalai, 13:28 "the Horonite", 11:14 *Gedolimi*, 12:39 *Meam* |
| names | 1–13 | done: 178 forms rows (99 on the Hebrew alone, 42 *-ias* nominatives in *-ās*, 22 genitives in *-ī*); draft fix proposed 3:13 *Hanun* (1573 *Hanum* too: §4, Nathan's, not applied); Brenton's Nehemiah found in `lxx/Ezra.tsv` (2 Esdras 11–23); asks: Hebrew-only marks, *Ananīās* (Acts) or *Ananiās*, *Gesemus*/*Gosemus* and other pairs, the genealogies' genitive *-ī*; noticed Gen 46:5 *Bersaba* (ablative short) |
| notes | 1–13 | done (`notes.md`, `notes-1554.md`, `docs/editions.md` § Nehemiah in 1554 and 1573): one note proposed, 1:1 (the Hebrew's superscription, which 1554 printed as a heading and the edition drops: needed most if the title is *Esdræ Liber Secundus*); left out 6:9, 10:32 (*quadrantēs*), 9:17, 7:19; 1554's two annotations *IN NEHEMIAM* (4:12, 4:23), 1738's one asterisk at 4:12; the nine footnotes all 1554 margins; 9:7 *L. inquit Esdras, H.* in 1554 and 1573 (the Greek and the NRSVue's "And Ezra said" at 9:6); asks: 7:43 *ex Cadmiele* (1738 alone; 1554, 1573, 1750 *et*) |
| p1 | 1–6 | done: 2 forms rows (2:11 *vēnī*, 4:1 *magnā*); no word or layout errors; rule gaps *adsidente, adscenderit, contemtui, concio* (rows added; r2's 4:4 row respelled *contemptuī*); 5:7 *fœnus* left (settled Lev 25:36 *fēnus*); settled: *cōnciō* 1 Cor 14:5, 14:23, Acts 19:32 against *cōnti-* |
| p2 | 7–13 | done: 10 forms rows (8:1 *convēnit*, 8:9 *īdem*, 10:37 *frūctūs*, *exceptītia* ×2, 11:23 *quōque*, 12:43 *āctaque, ācta*, 13:15 *fīcūs*, 13:24 *ūtī*), 1 layout (13:29 *Lēvīticumque*); 5:18 *quōque* (row added by Claude in p2-forms); rule gaps *adferremus, adscituros* (rows added); asks: *plēbeiī* (7:73, Ezra 2:70, 2 Chr 24:10) against *plēbejōrum* (10:34): one form *plēbejī*? |

Merged 2026-11-27 (after r1–r4): rule rows *contemtione*, *intelligere, intelligentes, intelligeretur*; `merge.py --write` (87 layout, 376 forms); `propose` rerun (34 “, balanced; 262 words unknown). Next: the names reader and the notes reader (together), then two proofreaders.
Names merged 2026-11-27: §4 not applied; `merge.py --write` (87 layout, 553 forms); `propose` rerun (unknown 92).

After p1 and p2 (2026-11-27): rule rows *adsidente, adscenderit, contemtui, concio, adferremus, adscituros*; r2's 4:4 row respelled; `merge.py --write` (88 layout, 564 forms); `propose` rerun; 406 items `ok`; tests pass.

Summary for Nathan written 2026-11-27: `../neh1-13-edition.md` (gate 2, 9 points); settled-book slips `../settled-fixes-neh.md`; ledger in-review; HUMAN.md updated. Phase 2 through stage 5.
