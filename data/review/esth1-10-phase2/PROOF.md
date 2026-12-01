# Esther 1–10, phase 2: the proofreader's brief (2026-11-30)

You are the independent proofreader (PLAN.md §4): one reader drafted this, and you have not seen the reasoning. Read **every
verse of the preview** `text/draft/EST.preview.usfm` as a reader of the finished edition would, against 1738's printed text
(`text/orig/EST.usfm`, approved), the KJV, the BSB (with its `layout`/`marks` columns), the Hebrew and the Clementine Vulgate
(`sources/parallel/{kjv,bsb,wlc,vulgate}/Esth.tsv`; the Vulgate's 10:4–16:24 are the additions) and, for the additions,
Brenton's Greek (`sources/parallel/lxx/files/43-ESGgrcbrent.usfm`). First read `CLAUDE.md`, `brief.md` and, for the standard
of report, `../neh1-13-phase2/p1.md` and `p2.md`.

**Form your own view first.** Until your list of finds is written, do not open `forms.py`, `layout.py`, `notes.md`, `STATUS.md`
here, `data/decisions/Esth.*`, `../esth1-10-edition.md` or the `../esth1-10-ch*.md` items. Then compare with the decision files
and say where you still disagree, and why.

Castellio's Esther holds the Greek additions inside the KJV verses (3:13, 4:1, 4:17, 5:1–4, 8:12–13, 10:3), by Nathan's
decision: their place is not in question, their text, macrons, quotation marks and paragraphs are.

Check:
1. **Words**: the preview against the printed text word by word, by script. Every difference must be an approved rule
   (`data/rules/orthography.tsv`, decision 89 in `brief.md`) or a listed fix (`../esth1-10-draft-fixes.md` §1–4; §5 is Nathan's,
   not applied). Report any omission, unexplained change, wrong u/v or i/j, and any word that is not Latin or makes no sense
   in its sentence (a long *s* read as *f* was found: *defertos* → *desertos*). Say also where two spellings of one word stand
   in the book, and any word the rules should have reached and did not (prefixes, -mpt-, compounds).
2. **Macrons**: every word's quantities in context, above all case endings (-a/-ā, -is/-īs, -e/-ē, -us/-ūs), *hic/hīc*, *hoc/hōc*,
   *quo/quō*, *eo/eō*, *idem/īdem*, tense pairs (*venit/vēnit*), imperatives in -ā/-ē/-ī, *sōlī/solī*, gerundives, datives of
   names. `python -m pipeline latin macron WORD` decides (Gaffiot stems; never copy its text). Parse each long sentence of the
   additions. The same word must be marked the same way throughout, and as in the settled books (`text/*.usfm`) unless you
   say why. Don't trust a settled form blindly. Names: decision 52's order in `brief.md`; settled forms in `text/*.usfm`.
3. **Layout**: quotation marks (balanced; reported speech unmarked; “…” with ‘…’ inside; a speech in several paragraphs is
   reopened with “ at each, as 2 Chr 33:13), paragraphs at Castellio's sentence starts, capitals, punctuation.
4. **Omissions against the Hebrew** in the Hebrew verses, and sense against the BSB and the Vulgate: list departures in what
   happens or who does it (names, numbers, negations, subjects), for the notes, with the Hebrew.

**Write only** in `data/review/esth1-10-phase2/`: `p1-forms.tsv` (`id form note`; an id `Esth.4.17#2` marks only the second copy of
the word in its verse), `p1-layout.tsv` (`id marks text note`; the text is the draft's own words as in `text/draft/EST.usfm`,
unmarked, the whole verse), notes ending `(proofreader p1, 2026-11-30)`, and `p1.md`: what you would correct, with evidence;
what you looked at and left; spelling gaps; sense departures; anything for Nathan. Create all three even if empty but for the
header. Edit nothing else, run no `propose`, `versify`, `review apply` or `gold` (they rewrite shared files), make no commit.
Cite only what you saw (a file, a tool's output); if a tool returns nothing, say so. Never send the project's text or names
to an outside service.
