# 1 Chronicles 1–29, phase 2: the proofreaders' brief (2026-11-25)

Follow 2 Kings' four proofreaders (`../2kgs1-25-phase2/p1.md`–`p4.md`, and `PROOF.md` there). Read **every verse of
your chapters in the preview** `text/draft/1CH.preview.usfm` as a reader of the finished edition would. `propose`
built it from three things: the draft, the approved spelling rules, and the merged calls in
`data/decisions/1Chr.layout.tsv` and `1Chr.forms.tsv`.

Read it against these four:
- the BSB (`sources/parallel/bsb/1Chr.tsv`, with its layout);
- the Vulgate;
- the Hebrew (wlc);
- 1738's printed text (`text/orig/1CH.usfm`).

For the rules, read `BRIEF.md` beside this file, and also `CLAUDE.md` and `brief.md`.

Check:
- **Words**: compare the preview's words with 1738's word by word. Every difference must be either an approved
  spelling rule (`data/rules/orthography.tsv`) or a listed draft fix (`data/review/1chr1-29-draft-fixes.md`). Report
  any omission, misreading or unexplained change.
- **Macrons**: check every word's quantities in context (case, tense, *hīc*/*hic*, *vēnit*/*venit* …) with
  `python -m pipeline latin macron WORD`. Names go as settled in `names.md` here.
- **Layout**: quotation marks (balanced, reported speech unmarked, *X: words, inquit* with a comma); paragraphs (at
  Castellio's sentence starts and 1738's indents, split near 250 words); poetry; capitals; punctuation.

**What you write.** Write ONLY these three files:
- `data/review/1chr1-29-phase2/pN-layout.tsv`, in the decision file's columns (`id marks text note`). A layout row
  replaces the merged row for its verse, so copy the merged row's text and change only what you correct.
- `pN-forms.tsv`, in the decision file's columns (`id form note`).
- `pN.md`: a short report of what you corrected, the spelling gaps that need a rule, and what you left and why.

Start each note in the two TSV files with `proofread:` and end it with `(proofreader pN, 2026-11-25)`. Write as you go.

Never edit the decision files, the rules, the draft, the preview or `text/`. Never run `propose`: it rewrites shared
files.

1 Chronicles specifics:
- The draft fixes (`../1chr1-29-draft-fixes.md`) took out 1738's slips.
- The verse readers' reports `r1.md`–`r10.md` and `names.md` say what was decided and what was left open.
- 1738's chapter 13 begins at KJV 12:39 (`BRIEF.md`).
- Spelling follows the settled books (decisions 86 and 87: *adsistō*, *adsector*, *adstruō*, *adstringō* keep *ad-*;
  *īnfestus* has a short *e*).

Proofreaders: p1 1–6, p2 7–12, p3 13–20, p4 21–29.
