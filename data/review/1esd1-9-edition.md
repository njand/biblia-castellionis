# 3 Esdras 1–9, phase 2: the edition

*2026-12-11. Decision 85's phase 2 (PLAN.md §4) for the Apocrypha's first book in Castellio's order (decision 93), after phase 1's
approval 2026-12-10 (`1esd1-9-transcription.md`, decision 90). Gate 2: the book settled → `text/1ES.usfm`. The work: `1esd1-9-phase2/`
(`STATUS.md` every decision and call; `MAPS-BRIEF.md`, `maps.md`; `BRIEF.md` and the verse readers' `r1.md`–`r4.md`; `notes-brief.md`,
`notes.md`; `PROOF.md`, `p1.md`; `merge.py`), `1esd1-9-draft-fixes.md` (§1–6), `1esd-orig-fixes.md`, `vere-ablative.md`.*

## State

- **The edition** (`text/draft/1ES.preview.usfm` until settled; `data/decisions/1Esd.layout.tsv` 451 rows, `1Esd.forms.tsv` 342):
  1738's own numbering (451 verses; the Greek has 448; decision 90, not versified), prose throughout with paragraphs by the sense and
  1738's indents (62 `\p`). Speech quoted with *inquit* outside; the edicts and letters quoted as the settled Ezra's (Cyrus's edict 2:3–7
  nested ‘…’), with a paragraph inside a speech reopening “ (Ezekiel 4:9's convention:
  4:28, 6:13, 8:16, 8:83); 29 quotations, 2 inner, balanced. Decision 91's punctuation rules applied.
- **Castellio's *G. L.*** (1:1) and 1738's two footnotes (8:5, 9:50) are not in the verses; the printed text keeps neither (as Daniel
  13:1); the head note (below) and two notes give them.
- **Names**: Castellio follows the Greek's forms here (*Sisinnēs*, *Sathrabūzanēs*, *Attharatēs*, *Idythūne*, *Ascasarethī* …), kept
  as printed with their macrons from the Greek; where he spells a name as 2 Chronicles, Ezra or Nehemiah do, the preview has their
  macrons (the proofreader checked every one).
- **Numbering maps**: Brenton's Septuagint (42 shifts) and the WEB (41) mapped to 1738's ids (`maps.md`), so the site can show them
  beside the Latin. The Vulgate source has no 3 Esdras.
- **Proofread** (p1, all nine chapters): the preview's words match 1738's word for word, every difference an approved rule or a listed
  fix; 4 layout rows, 15 forms (case *vēre*, *magistrātus*, *magnificentia*, *tribūs*, *Tharā*, a repeated *ea*; *ūllā*, *exōrnārunt*;
  names *Idythūne*, *Obdīā*, *Zorobabelī*, *Jonathæ*; *Jeūēl*, *Jūēl*); the four readers' conventions agree.

## Calls made (for Nathan's later reading)

1. **The edited text** (`1esd1-9-draft-fixes.md`, decision 30's standing rule): 5:14 *Ab Adonicane* (1738's misprint *Ad*; 1750
   *Ab*); 4:1 *siluit*; 5:47 *postulant*; 4:34 *recurrat* for 1738's *r currat*; and some twenty names whose i or
   u the draft's j/v rule made a consonant (*Semeias*, *Saraia*, *Banaias*, *Jeuel*, *Juel* …), back to 1738's vowels.
2. **The printed text** (`1esd-orig-fixes.md`): three phase 1 misreadings found in phase 2 and checked on the sheets: 6:11, 8:39
   *sumus* (long ſ read as f), 6:16 *captiuum*.
3. **Code** (`pipeline/`): `macronize.ligatures` now joins *coel-* (*Cœlēsyria*, 1738's ligature, seven times; no settled word
   begins so); `JV_KEEP_NAMES` gains *Jeuel*, *Juel*; `ledger` lists a book with only a draft. An exception keeps 8:36 *Astatho* from
   the stem rule *astat → adstat*. Tests pass.
4. **The readers' calls** (`1esd1-9-phase2/STATUS.md`, all accepted): *Dominus* (God) capital throughout, though 1738 prints it lower
   case in places; *domine*/*domino* for the king lower case; adjectives of names capital; Cyrus's edict 2:3–7 nested ‘…’; reported
   speech unquoted; no verse in the book; the lists prose, one entry per sentence, paragraphed as Ezra 2.
5. **Edition history** (`docs/editions.md`, "3 Esdras in 1738" and "in 1554 and 1573"): *G. L.* at 1:1 in all three printings; his
   one annotation (3:7), judging the Greek a translation of a lost Hebrew; 1738's footnotes are his margins; 1573 prints an
   *Argumentum in tertium librum Esdræ*; 1554 and 1573 place the book after Nehemiah, before Tobit. From MDZ's OCR, no page image seen.

## For Nathan

1. **Six notes** (`1esd1-9-phase2/notes.md`; each with its Latin, its evidence and an Apply line checked against the preview):
   1:1 the head note (*G. L.*: extant in Greek and Latin, not Hebrew; his judgment of a lost Hebrew original); 1:38 Joachaz taken
   *into* Egypt, as 2 Chronicles 36:4, against the Greek; 2:12 *Abassarō* = *Sannabassarus* = *Sanabassarus* = Ezra's *Sasbasar*;
   5:9 the list's parallels in Ezra 2 and Nehemiah 7 (as the notes settled there); 8:5 his date added from Ezra 7:9 (his margin; the
   weakest); 9:50 his correction from Nehemiah 8:9, *Attharatēs* being Nehemiah. **Recommended: accept all six.**
2. **Sasbasar's three forms**: keep *Abassarō* (2:12; 1554 prints it too), *Sannabassarō* (2:15), *Sanabassar-* (6:18, 6:20) as
   printed, with the 2:12 note, or make them one form (decision 88)? **Recommended: keep them, with the note.**
3. **The Arabic numerals** in the lists (5:17–41, chapter 8): Castellio prints figures here (1573 and 1738 alike), mixed with numbers in
   words; the settled Ezra and Nehemiah have none. **Recommended: keep them as printed** (they are his, and the book is his translation
   of a different text, not Ezra's list).
4. **1573's *Argumentum***, which 1738 omits: **recommended: leave it to the front matter for now**, as Tobit's preface (decision 93).
5. **Three settled verses** (`vere-ablative.md`): *ineunte vērē* → *vēre* (the ablative of *vēr*, "spring") at 1 Chronicles 20:1, 1 Kings
   20:22, 20:26, as 2 Samuel 11:1 and 2 Chronicles 36:10 already have it. **Recommended: accept.**
6. **Settle 3 Esdras** (the notes applied, title `\mt1 Esdræ` / `\mt2 Liber Tertius`, `\h Esdræ III`, `\toc1 Esdræ Liber Tertius`;
   gold rebuilt; the draft and preview removed; ledger `settled`)? **Recommended.**

**Decision:** all six items as recommended (Nathan, 2026-12-11: "Yes, as recommended"): the six notes accepted, Sasbasar's forms
kept with the 2:12 note, the numerals kept, the *Argumentum* left to the front matter, *vēre* corrected in the three settled verses,
the book settled → `text/1ES.usfm`.
