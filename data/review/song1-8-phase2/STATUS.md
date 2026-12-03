# Song of Songs phase 2: where it stands

Begun 2026-12-03, after phase 1's approval and commit (Nathan: "Continue with phase 2 of the Song of Songs.").

Done:
- `ocrdraft.modern` fixed: a word found in Wikisource's Song (which keeps u for v: *suauiare*) no longer comes out
  as *suavjare* (`jv` read the i after the new v as consonantal). The draft rebuilt (`draft --from-ocr`) and versified
  again (the same 19 edits; checks passed): only the seven `vj` words changed. Tests pass.
- `python -m pipeline propose Song 1-8` → `../song1-8-ch01.md` … `-ch08.md`, `text/draft/SNG.preview.usfm` (117 items);
  `python -m pipeline notes Song` → `../song-notes-candidates.md` (7:9 the BSB's versions note; 5:10 the numeral).
- `BRIEF.md` for the verse readers; `notes-brief.md` for the notes reader.

| id | chapters | state |
|---|---|---|
| r1 | 1–4 | done (2026-12-03; 61 layout, 39 forms; 2:10–13 quoted as one speech round *(inquit adloquens me meus amicus)*, *Surge* capital; 3:3 *“Quem meus amat animus vidistisne?”* quoted with no speech verb (1573 *Quem*; Prov 23:35, Eccl 4:8); adjectives from names capitalized (*Hierosolymitanae*, *Cedariana*, *Cypria* …: 1738 lower case, 1573 and the settled text capital; *Cypria* maybe the henna plant); forms *Amānī* (Amanus, not Haman's *Āmānī*), 3:11 *prōdīte* (prōdeō), *māla*/*mālī* (apples), 1:4 and 3:11 *sua*; no stanza break at 1:17 and 2:10 where his sentence runs on; gap *adspirat*; `r1.md`) |
| r2 | 5–8 | done (2026-12-03; 56 layout, 33 forms; only 5:2 quoted (*vox auditur pulsantis*), 5:9, 6:1, 7:8, 8:1 not; stanza breaks inside 5:1 (*comedite*, lower case after a colon), 6:13 (*Quid*), 8:5 (*Sub malo*); none at 7:9, 8:3 where his sentence runs on; 7:5 *vinctae.* a full stop (1573; 7:6 *Quam*); place adjectives capital (*Hesebonia*, *Libaniae*, *Jovano*), *cupido*, *orcus* lower case as 1738 (1573 capitals); forms 6:9 *ūna*, 8:3 ablatives, 8:9 *foris* (door), 8:13 *sedēs*, *mālās*/*mālī* (cheeks, apples); `r2.md`) |
| notes | 1–8 | done (2026-12-03; `notes.md`: **7:9** kind A (the old versions' "lips and teeth"), **7:5** kind B (*rēgiæ purpuræ fistulīs vīnctæ* with the Vulgate, no captive king); 8:6 *jōvānō* near the bar, recommended out (Apply line ready); 1554 has no annotations on the Song; 1738's eight footnotes are 1554's margins (t) is 6:12's, u) 7:9's, z) at 8:12's *mille*); 1738's chapter summaries come from 1573, not 1554. **For Nathan**: 1554 prints Castellio's own speaker labels in the margin (*Sulamitha*, *Solomo*, *Amica*, *S.*, *A.*, *F.*), a paragraph at each change; 1573 keeps them in chapter 1 only, 1738 none (`notes.md` §F); `docs/editions.md` section added) |
| p1 | 1–8 (proofreader) | done (2026-12-03; 2 layout (2:17 as 8:14; 5:1 no stanza break), 8 forms (*mālus* 2:3, *dextrā* 2:6, *solum* 3:10, *mālæ* 4:3, *Tirsā*, *Hierosolymā* 6:4, *lūnā* 6:10, *vīllīs* 7:11); found 1:13 *fertum* a long s, doubted 8:7 *fit*: both seen by Claude as *ſ* (`../song-orig-fixes.md`), read lines and draft corrected, carried into the rows by `merge.py`; `p1.md`) |

**Draft fix, 2026-12-03**: the readers found twelve u-for-v words in the draft (2:8 *aduenientis*, 2:9, 2:17, 8:14
*ceruino*, 2:15 *paruulas*, 4:4, 4:9, 7:4 *ceruic-*, 7:2 *aceruus*, 7:7 *vvis* (1738 *vuis*), 8:6 *feruor*, 8:10
*inuentrix*): Wikisource's Song keeps u, and a word found there skipped `modern`'s rules for a u that is always a
consonant. Those rules are now `ocrdraft._consonant_u`, applied to found words too, with *fer-* and an initial *uu*
added; tests pass. The draft rebuilt and versified again (checks passed): exactly those twelve words changed, carried
into the readers' rows by `merge.py`'s `CLAUDE`. **Merged** (`merge.py --write`): 117 layout rows, 72 forms rows in
`data/decisions/Song.layout.tsv`, `Song.forms.tsv`. Spelling gaps scanned against decision 89's keys: one, *adspirat →
aspirat*, added as a word rule. `propose` rerun: 117 items `ok`, the two notes `ok`, quotation marks balanced (2:10,
3:3, 5:2). Proofreader p1 launched (`PROOF.md`).

**p1 merged** (117 layout, 80 forms), `propose` rerun: 117 items `ok`, both notes `ok`, quotation marks balanced. Every
other *f*-word of the read lines whose *s*-form is known checked: none. **Edition summary written**: `../song1-8-edition.md`
(7 points); ledger Song.1–8 `in-review`. Phase 2 waits on Nathan.

**Settled 2026-12-03** (Nathan: "Yes, as recommended", to `../song1-8-edition.md`): `../song-orig-fixes.md` applied to `text/orig/SNG.usfm`; `text/SNG.usfm` built from a copy of the preview: Castellio's 1554 speaker labels set as `\sp` lines (`speakers.py`: 30 labels from `notes.md` §F, a stanza break before one replaced by it; 5:2 and 6:13 change speaker inside the verse; 7:10 and 8:8 where the page probably places them), then `notes.md`'s two notes (7:9, 7:5), titled *Canticum canticōrum*. The build reads `\sp` (`publish.parse`, the site and EPUB as `p.sp`, the PDF as `\Loquens`, above the numeral at a chapter's start, the text file as a line of its own; the gold keeps a label inside a verse among its marks); the front matter's *Ratiō* says so under `\zsong`. Gold rebuilt; ledger settled; `text/draft/SNG.usfm` and its preview removed (the scripts here no longer run: they read the draft). The site and PDF build.
