# Sirach 0–51, phase 2: the proofreaders' brief (2026-12-13)

**Read `../wis1-19-phase2/PROOF.md` and what it points to (`../jdt1-16-phase2/PROOF.md`, `../tob1-14-phase2/PROOF.md`,
`../1esd1-9-phase2/PROOF.md`) first: everything there applies**, with `Sir`, `text/draft/SIR.preview.usfm`, `text/orig/SIR.usfm`,
`data/decisions/Sir.layout.tsv` / `Sir.forms.tsv`, `data/orig/Sir.pages.tsv`, `../sir0-51-chNN.md`, `../sir1-51-transcription.md`,
`../sir1-51-draft-fixes.md` (§1–5, applied) and `../sir-orig-fixes.md` in their places, and your own files `pN-layout.tsv`,
`pN-forms.tsv`, `pN.md` beside this file (N your number below; scratch outside the repo; dates 2026-12-13). Repo:
`C:\Users\nathanjamesanderson\Documents\biblia-castellionis`; set `PYTHONIOENCODING=utf-8`. Layout rows you write override the merged
ones (`merge.py` reads `pN-layout.tsv` after the readers'); run `python data/review/sir1-51-phase2/merge.py --partial` (never
`--write`) to check your rows' words match the draft. **Write your files as you go** (after each chapter or two), so nothing is lost if
you stop; the quota window may end while you work.

Sirach's specifics:
- **1738's own numbering** (1,570 verses, the translator's preface as chapter 0, verses 1–9, prose; 24:0 and 51:0 headings `d`;
  decisions 90, 107). Parallels: the Vulgate, the Greek (Brenton) and the WEB (`sources/parallel/<vulgate|lxx|web>/Sir.tsv`, under
  1738's ids by `pipeline.parallel.aligned(key, 'Sir')`; `maps.md` here; the WEB map was corrected at 8, 11, 13, 29). No Wikisource;
  1750 has it (`data/witnesses/ocr-1750/Sir.tsv`).
- **Read `STATUS.md` here first** (every call so far), then the `rN.md` of the readers whose chapters you have. Castellio's 507
  *L.*/*G.*/*H.* marks are dropped (§1, §3): check none is left and no word went with one.
- **Eight verse readers** (r1 0–6, r2 7–12, r3 13–18, r4 19–24, r5 25–30, r6 31–37, r7 38–43, r8 44–51): chapters 1–51 are verse on
  the WEB's lines. Check their conventions agree across the seams in your half: `\q1`/`\q2`, stanza breaks, the speeches (24:5–31,
  24:41–47, 39:19–36, 51:27–28 quoted; Sirach's own teaching not), “ reopening after a stanza break, *nam*/*enim* joints, semicolons,
  `?` → `!` for *quam*/*quantus* exclamations, the capitals of *Deus*, *Dominus*, *Sapientia* (personified wisdom: say what the readers
  did and recommend one way for the whole book).
- **Book-wide items from STATUS**: (a) *nē* + perfect subjunctive *-eris* / future perfect *-erīs*: make the macron consistent with the
  settled books' practice (grep `text/*.usfm` for *nē … -eris*); (b) *Īdēm* → *Īdem* where masculine (29:6), *ĭdem* neuter at 44:24
  (r8); (c) 27:30 *Inlūsiō* capital lost to the *ill-* → *inl-* rule?; (d) 39:20 *Quid hoc, quōrsum hoc?* against 39:25 *Quid hoc?
  Quōrsum hoc?*: what 1738 prints (`text/orig/SIR.usfm`); (e) 49:3 *dexteritāte* (the rule that shortened it is fixed: confirm the
  preview); (f) 50:31–32 *Etiam atque etiam.*: 1554 and 1573 set it on a line of its own (notes reader); recommend.
- **Macrons**: the readers corrected about 370 preview marks; read every verse for more (final *-a* ablatives, *-ē* adverbs, *-ī*
  genitives, enclitics). Words unknown to the lexicon (`python -m pipeline latin macron WORD`): check and say.
- **u/v and long ſ**: any vowel u made v or consonant made vowel, any *f* that should be *s* (29:15 *adseret* was one): read each
  doubtful word against the sense, the Vulgate and the Greek, and the page (`sources/archive/crops/1738-page-0LLL.jpg`, leaf from
  `data/orig/Sir.pages.tsv`; crop with ffmpeg) when the sense alone doesn't settle it. A misreading in the printed text goes into
  `pN.md` under "For `sir-orig-fixes.md`" with the page evidence; don't edit `text/orig/`.
- Names: `r8.md` has a names table; check the forms agree book-wide (48:19 *Sennacheribus* against settled 2 Kings *Senacheribus*;
  44:16 *Nōē* against Genesis *Nōa*; *Sīrachī*, *Oniae*): recommend, don't decide.
- Notes are decided separately (`notes.md`); leave them. The preview's `\mt1` title is Claude's (leave it).
- Edit nothing but your three files.

| id | chapters |
|---|---|
| p1 | 0–25 |
| p2 | 26–51 |

Final message: rows written, the main corrections by kind, the calls for Claude (with your recommendation), in a few lines.
