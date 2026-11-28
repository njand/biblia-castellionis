# Samuel and Kings: notes under decision 88's bar (settled books)

*2026-11-28, on Nathan's "Commit, then start the notes pass".* 1 and 2 Samuel and 1 and 2 Kings were settled
(2026-11-20 to 11-23) under the old, strict bar: 5, 9, 3 and 1 notes. 1 Chronicles was then settled (2026-11-28)
under the wider bar Nathan set in decision 88, and he said the same bar reaches back to these books. One reader per
book, one at a time: `1sam.md`, `2sam.md`, `1kgs.md`, `2kgs.md` here.

## The bar

Read `../ot-notes-process.md` §2 whole; its last two paragraphs are the new bar:
- **Decision 88** (2026-11-27): "I don't want to leave out any name whatsoever. I just don't want to bother with truly
  trivial minor names in lists that don't have anything to do with anything. But if there are obvious contradictions
  or it could lead to confusion in any way, please do add a note." A note where Castellio's text drops a name the
  Hebrew gives (or both moderns give), where it contradicts itself or another book over who is who, or where a
  reader could be confused about who or where.
- **2026-11-28**: contradictions **the Hebrew itself** has get notes too: Castellio follows the Hebrew and the moderns
  print it without a note, but it contradicts another book over who is who (a father, a count of sons, another name
  for the same man, another man credited with the same deed). Persons and matters the story knows; clans and towns in
  lists stay out.
- Names read as ordinary words with the Vulgate or the KJV, the moderns divided: no note. A count a list does not
  reach because the Hebrew list is short: one note for the passage. A pure number difference between parallel
  passages: none, unless it sets up a contradiction over who is who or could confuse (say why for each left out).
- **Citations of other books**: the edition's titles shortened (`../ot-notes-process.md` §2): *Gen.*, *Exod.*,
  *Lēv.*, *Num.*, *Deut.*, *Jōs.*, *Jūd.*, *Rūth.*, *Sam. I*, *Sam. II*, *Rēg. I*, *Rēg. II*, *Paral. I*, *Esdr. I*,
  *Jer.*, *Hagg.*, *Matth.*; a verse of the same book cited alone, *(23:19)*.

## The model

1 Chronicles, done exactly this way: `../1chr1-29-phase2/notes-a2.md` and `notes-b2.md`. **Follow their form**:
header, sources read, §B1 (Castellio's text against the Hebrew or both moderns), §B2 (contradictions the Hebrew
itself has), §C (considered and left out, with Apply lines ready for the places near the bar), §D (checks),
Questions. Every **Decision:** line blank. Read the 24 notes as printed in `text/1CH.usfm` (`\f + \fr`): **where a
1 Chronicles note points at a passage of your book** (e.g. *Sam. II 21:19*, *Sam. II 24:1*, *Sam. I 16:10–11*,
*Rēg. II 23:30*), consider the matching note at that passage, so the reader of either book is told.

## What already exists for your book

- Its settled text `text/<USFM>.usfm` with its notes (`\f + \fr`), and its edition summary
  `../<book>-edition.md` (point 2 and its Decision: what was accepted and left out, and why).
- Its earlier notes readers' files: 1 Samuel `../1sam-notes-a.md`, `-b.md`, `../1sam-notes-1554-a.md`, `-b.md`;
  2 Samuel, 1 Kings, 2 Kings `../<book>-phase2/notes-a.md`, `notes-b.md`, `notes-1554-*.md`; the candidates
  `../<osis>-notes-candidates.md`. **Reuse their evidence**: their left-out lists (§C, §F) are where most new notes
  will come from. Don't redo the 1554 page reading unless a new candidate needs it.
- The parallel texts `sources/parallel/<key>/<osis>.tsv` (list the folder for the keys: WLC, BSB, KJV, Vulgate, LXX),
  and the NRSVue's footnotes on Bible Gateway via WebFetch (read, don't store), e.g.
  `https://www.biblegateway.com/passage/?search=2+Samuel+21&version=NRSVUE`.
- Names were unified across the Bible on 2026-11-27 (`../1chr1-29-phase2/unify1–3.md`, `screen1–3.md`): a name spelled
  the same in two books is no contradiction; quote names as the settled texts now have them.

## Rules

- **The book is settled.** Write only your own file here. Never write to `text/`. Apply lines are proposals against
  `text/<USFM>.usfm`, in the one-line form `**Apply:** \`1Sam.16.10\` la: \`old\` → \`new\`` (or `**Apply** (only if
  accepted against the recommendation): …` for §C), each old string unique in its verse. Check them all with
  `python -m pipeline review apply data/review/samkgs-notes88/<file> --all --write --to <a scratch copy of
  text/<USFM>.usfm>` (all must be `ok`) and report it; never against the real file.
- Check the macrons of all your Latin with `python -m pipeline latin macron-check --text FILE`
  (`PYTHONIOENCODING=utf-8`). Never copy Gaffiot's text.
- Cite only evidence you actually saw (a file, a page, a tool's output); if a tool or page returns nothing, say so.
- Python 3.12; Git Bash `curl` fails TLS to MDZ (PowerShell `Invoke-WebRequest` if a 1554 page is needed).
- Report at the end in a few lines: the notes proposed by verse and kind, those left out near the bar, the Apply
  check, and any question for Nathan.
