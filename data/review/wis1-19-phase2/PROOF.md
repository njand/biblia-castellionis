# Wisdom 1–19, phase 2: the proofreader's brief (2026-12-12)

**Read `../jdt1-16-phase2/PROOF.md` and what it points to (`../tob1-14-phase2/PROOF.md`, `../1esd1-9-phase2/PROOF.md`) first:
everything there applies**, with `Wis`, `text/draft/WIS.preview.usfm`, `text/orig/WIS.usfm`, `data/decisions/Wis.layout.tsv` /
`Wis.forms.tsv`, `data/orig/Wis.pages.tsv`, `../wis1-19-chNN.md`, `../wis1-19-transcription.md`, `../wis1-19-draft-fixes.md` (§1–2,
applied) and `../wis-orig-fixes.md` (items 2 and 5 applied to the draft) in their places, and your files `p1-layout.tsv`,
`p1-forms.tsv`, `p1.md` beside this file (scratch outside the repo; dates on notes 2026-12-12). Repo:
`C:\Users\nathanjamesanderson\Documents\biblia-castellionis`; set `PYTHONIOENCODING=utf-8`. Layout rows you write override the merged
ones (`merge.py` reads `p1-layout.tsv` after the readers' and Claude's `claude-layout.tsv`); run `python data/review/wis1-19-phase2/merge.py` (no `--write`) to check
your rows' words match the draft.

Wisdom's specifics:
- **1738's own numbering** (434 verses; decision 90). Parallels: the Vulgate, the Greek (Brenton) and the WEB
  (`sources/parallel/<vulgate|lxx|web>/Wis.tsv`, under 1738's ids by `pipeline.parallel.aligned(key, 'Wis')`; `maps.md` here).
  Wikisource (`data/witnesses/wikisource/Wis.tsv`) and 1750 have it.
- **Read `STATUS.md` here first** (every call so far). Castellio's 22 *L.*/*G.* marks are dropped (§1): check none is left and no word
  went with one.
- **Four verse readers** (r1 1–5, r2 6–10, r3 11–15, r4 16–19; `r1.md`–`r4.md`, Claude's `final-layout.tsv`): the whole book is verse
  on the WEB's lines. Check their conventions agree across the seams: line breaks (`\q1` at a sentence or period's start, `\q2`
  continuing), stanza breaks, the speeches (2:1–19, 5:4–13, 9:1–19, “ reopening after a stanza break inside one), *siquidem* and *nam*
  joints, semicolons at main joints, the lower-case false god (*deus*), the capitals of *Deus*, *Dominus*, *Sapientia* (is wisdom
  personified capitalised anywhere? it should be consistent: say what the readers did and recommend one way).
- **Macrons**: the readers corrected about 150 preview marks (final *-a* ablatives left short, nominatives marked long; adverbs in
  *-ē*): read every verse for more. *permātūrē* (14:15) and *invīsissima* (15:18) are unknown to the lexicon: check.
- **u/v and long ſ**: look for any vowel u made v or consonant made vowel, and any *f* that should be *s* (19:12 *sontes* was one):
  read each doubtful word against the sense, the Vulgate and the Greek, and against the line sheets
  (`sources/archive/crops/sheets/lines/Wis1-19.voted-NNN.jpg`, rows numbered as `data/witnesses/read-1738/Wis1-19.voted.tsv`) when the
  sense alone doesn't settle it.
- Notes are decided separately (`notes.md`); leave them. The preview's `\mt1` title is Claude's (leave it).

| id | chapters |
|---|---|
| p1 | all |
