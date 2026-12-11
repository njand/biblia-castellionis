# 3 Esdras 1–9, phase 2: status and calls (2026-12-10)

Printed text approved by Nathan 2026-12-10 ("Approve, phase 2"), `text/orig/1ES.usfm`.

## Done

- **Maps** (`maps.md`): `1Esd` rows in `lxx.map.tsv` (42 shifts) and `web.map.tsv` (41); every Greek verse lands on a 1738 verse,
  no crossings; 27–28 1738 verses have no source verse of their own (mostly chapter 8: 99 verses to the Greek's 96).
- **propose** → `data/review/1esd1-9-chNN.md`, `text/draft/1ES.preview.usfm` (451 verses; 291 unknown words, mostly names; no BSB,
  so no quotation marks or paragraphs from it). **notes** → `data/review/1esd-notes-candidates.md`.
- **Draft fixes** (`../1esd1-9-draft-fixes.md`, all applied): §1 5:14 *Ab Adonicane*; §2 1:10 *Semeias*, 2:15 *deportata* (r1);
  §3 4:1 *siluit* (r2); §4 5:5 *Saraiae*, 5:8 *Reesaia*, 8:2 *Saraiam*, 5:47 *postulant*, 6:29 *adjuventur*, 6:11 and 8:39 *sumus*,
  6:16 *captivum* (r3; the last three phase 1 misreadings, checked on the sheets).
- **Printed text corrected** (`../1esd-orig-fixes.md`, applied to `text/orig/1ES.usfm`): 6:11, 8:39 *sumus*; 6:16 *captiuum*. Read lines
  and reader files corrected the same way.
- **Draft fixes §5** (r4): eleven names with the i/j rule misapplied (8:2 *Zaraiam* … 9:48 *Maeanaia*), 8:30 *Jonathae*.
- **Verse readers**: r1 (1–2: 89 layout, 32 forms), r2 (3–4: 87, 19), r3 (5–6: 107, 145), r4 (7–9: 168, 138). Merged by `merge.py`
  into `data/decisions/1Esd.layout.tsv` (451 rows) and `1Esd.forms.tsv` (334), the layout rows first brought to the draft fixes'
  words; `propose` re-run: 25 “, 2 ‘; unknown words down from 291 to 90.
- **Notes** (`notes-brief.md`, `notes.md`, 2026-12-11): six proposed, Decision lines blank (1:1 head note on *G. L.* and his 3:7
  annotation; 1:38; 2:12 Sasbasar; 5:9 the list's parallels; 8:5 and 9:50 his margins); `review check` 6 ok against the preview.
- **Proofread** (`PROOF.md`, `p1.md`, 2026-12-11): 4 layout rows (“ reopened at 4:28, 6:13, 8:16, 8:83), 15 forms. Draft fixes §6
  (8:37 *Jeuel*, 9:34–35 *Juel*) applied, kept by `macronize.JV_KEEP_NAMES`; 8:36 *Astatho* kept by `data/rules/exceptions.tsv`;
  *Cœlēsyria* joined (`macronize.ligatures` now excepts coel- beside coep-, coet-); r4's *Jevēl*/*Ivēl* rows dropped. Merged
  (451 layout, 342 forms), `propose` re-run: 29 “, 2 ‘, balanced. Settled books' *ineunte vērē* → `../vere-ablative.md`.

## For the proofreader

- **Paragraphs inside a speech** (propose's quotation check): 4:28, 6:13, 8:16, 8:83 open a paragraph inside a quotation with no
  opening mark (r3, r4 followed each other). The settled convention (Ezekiel 4:9, `ezek1-48-phase2/BRIEF.md`) reopens with “ at a
  paragraph inside a speech: fix each.
- r4's preview errors: *æ* where 1738 prints a and e apart in names (*Gamæl*, *Azæl*, *Mæl* …), 8:36 *Adstatho*, 9:35 *Edēs*;
  check the forms rows took them all.
- Rule 2.4 applied strictly in the series (r3, r4): verses left dense or ending with no mark (8:63, 8:66, 8:69, 8:78); read them.

## Calls (Claude, under "Approved for now")

- r1–r3's conventions accepted: *Dominus* (God) capital throughout though 1738 prints it lower case in places; *domine*/*domino* for
  the king lower case; adjectives of names capital; Cyrus's edict 2:3–7 nested ‘…’; letters quoted as the settled Ezra; reported
  speech unquoted; no verse in the book; the lists prose, one entry per sentence, paragraphed as Ezra 2.
- My correction of the record: the *eodem r currat* place is **4:34**, not 4:15 (r2); fixed in the transcription, draft fixes,
  brief, CLAUDE.md.

## For Nathan (edition summary)

- **Sasbasar in three forms** (decision 88: one form per name): *Abassaro* 2:12, *Sannabassaro* 2:15, *Sanabassar-* 6:18, 6:20.
  1738 and 1750 agree on each. Kept as printed for now.
- **Arabic numerals in the lists** (5:17–41 and later): kept as 1738 prints them (Ezra 2 has words); an edition-wide call.
