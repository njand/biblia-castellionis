# The final audit: a plan

Proposed 2026-12-09 from Nathan's request: go back over the whole Bible and check the edited text against the
original languages and the NRSV; fix what is a slip; decide for every real difference whether it needs a footnote;
check that every footnote stands at its word or clause and is accurate and in style; and correct the punctuation,
spelling, macrons, capitals and paragraphs met on the way. Revised the same day to Nathan's answers (§0). Nothing is
begun.

## 0. Nathan's answers (2026-12-09)

1. **The text changes only for a slip**: a clear misprint, typo or OCR misreading, or a spelling (including an obvious
   misspelling). "Paraphrasing does not meet the bar." Any other difference may deserve a footnote saying how the text
   differs from modern scholarship.
2. **The NRSV (NRSVue) is the primary yardstick**: "it incorporates recent scholarship." The Hebrew and Greek are
   read beside it to explain each difference.
3. **The New Testament too**: a final audit against the NRSV, catching what slipped past earlier.
4. **100% comprehensive**: "Read every verse of every book. Fix anything that you have high confidence in. Present
   only edge cases to me."
5. **Punctuation, capitals and paragraphs in the same pass**: "we are already reading everything." The paragraph
   breaks are judged too, "based on the Latin text and modern printing practices."
6. **The New Testament first, then the Old Testament.**

These stand as Nathan's acceptance of the high-confidence changes the audit finds (point 4): each still goes into a
review file with its evidence and Apply lines, its Decision line quoting this order, and is applied with
`review apply`, so the settled text still changes only through recorded proposals.

## 1. Scope

- **The settled text**, `text/*.usfm`: the New Testament, then Genesis–Malachi; about 1,190 chapters, 31,222 verse
  rows, 423 footnotes. The Greek parts inside the Old Testament (Esther's and Proverbs' additions, Daniel 3's prayer and
  song, Psalm 151) are read against the NRSVue's own Greek-based text and the Septuagint.
- **Every verse is read by a reader**, not only the flagged ones. The tools (§3.1) speed the reading; they never
  replace it.
- **Not the printed text** (`text/orig/`) for meaning, punctuation or paragraphs: it keeps the page. Where a word
  proves misread, the page image decides and both texts are corrected in the same pass.
- **Not the Apocrypha** now (not settled); the audit's checks become part of their phase 2.

## 2. What a reader decides, verse by verse

**Meaning**, against the NRSVue, with the Hebrew or Greek beside it:

| Kind | What it is | Remedy |
|---|---|---|
| **S, slip** | a misprint, typo or OCR misreading in our text or the base edition, shown by the page, another printing (1573/1556 NT; 1750, 1726 OT) or the plain sense; a misspelling | fix by an Apply line, the evidence quoted |
| **R, reading** | Castellio's text means something the NRSVue doesn't: another version followed, the Hebrew or Greek read otherwise, a clause added or left out, a sense the NRSVue's scholarship rejects | a footnote, if it matters to the story or teaching (the present policy, `brief.md`) and none is there; the note says how modern scholarship reads it, in the fixed formulas |
| **P, paraphrase** | his wording, the same sense | nothing |

The line between S and R: a word is a slip only if the evidence shows Castellio didn't mean it (the page, another
printing, a word that makes no sense in Latin). A word that makes sense but differs from the NRSVue is his reading (R
or P), never changed in the text.

**Footnotes**, every one: at its word or clause (moved if not); accurate against the NRSVue and the sources; in the
fixed formulas and the notes' Latin style; still needed.

**Form**: spelling (the approved rules, Gaffiot), macrons, capitals, punctuation and quotation marks by the model style
(§3.2), and the paragraph breaks (§3.2).

**Confidence.** Each finding is marked *high* (applied) or *edge* (to Nathan). High: a slip the evidence proves; a
form the rules decide; a note whose need, place and wording follow the policy and an existing formula. Edge: anything
resting on judgment the rules don't settle: a new kind of note, a reading that could be a slip or Castellio's
choice, a paragraph change that breaks with the BSB and with the Latin's own divisions at once, a punctuation case
the model doesn't cover.

## 3. How it runs

### 3.1 Tools first (Claude, before any reader)

Scripts in `pipeline/`, their output in `data/review/audit/<book>-flags.md`, one section per chapter, for the readers:

**Built (2026-12-09)**: `python -m pipeline audit [BOOK…]` (`pipeline/audit.py`; every settled book in about 30 s) does
1 and 3 and writes the reading packets, `build/audit/<osis>/<CC>.md`: per verse the edited Latin with its notes in
`[[…]]` and its `\p`/`\q` markers where they fall, the printed text, and the parallels (NT: TR, SBLGNT, BSB, Vulgate;
OT: WLC, LXX, BSB, Vulgate). The NRSVue is read online by the reader, once per chapter, and never stored. First run,
whole Bible: 266 trace flags (sorted 2026-12-09 by a Sonnet reader, `data/review/audit/trace-triage.tsv`: 263 intended,
3 unsure, no slips. Almost all are the base editions' own misprints, which the printed text keeps as printed
(decision 58) and the edited text already corrects, each documented in a `*-draft-fixes.md` or readers' file: Ps
*impictas*, *eolumba*, Lam *fumus*, Ezek *peccacommisistis*, Mark 5:3 *vincere*. The 3 unsure, to check on the page:
Exod 33:1 *lactc*, Ps 28:3 *impiornm*, Ps 111:10 *quicnmque*. Claude's first reading of a sample as misreadings left
in `text/orig/` was wrong), 160 harmonized names (decision 88; one line per chapter), 17 quotation-mark flags (real: Gen
1:26, 6:21, 9:27 and others never close), 515 lowercase words after `?`/`!` (style rule 2.5), 559 parentheses,
420 notes listed with their anchor words, 73 note openings outside the usual formulas, 9 doubled words. Still to
build: 2 (forms), 4 (meaning by alignment), 5 (parallel passages).

**No new OCR.** The audit works from what the project already holds: `text/orig/` is the page as read (every OT line
read on 1738's page by readers; every NT word paired to 1573's OCR, the doubtful ones read on the page), and
`data/witnesses/` keeps the aligned OCR of seven other printings. A slip shows as a difference between edited and
printed that no rule or decision explains, and the witnesses and the sense decide most. A page image is opened only
where `text/orig/` is itself in doubt and the witnesses disagree: expected to be a few dozen places, not pages
re-read. The weaker side is the NT, whose printed text was built from the settled words, so a slip made before
2026-11-13 could have passed into both; there the Greek and the NRSVue are the check, not the trace.

1. **Edited against printed**: every word of `text/` traced to its word in `text/orig/` through the approved spelling
   rules, the macrons and the recorded decisions (`data/decisions/`). What doesn't trace is a slip candidate. This is
   the check most likely to find typos introduced in editing.
2. **Forms**: `latin macron-check`; the ablative check (*-a* beside a word that can only be ablative, after an
   ablative-only preposition; *-ā* in the nominative); each name's forms across books; spelling rules not applied
   where they should be; look-alike words (`distinct.tsv`).
3. **Marks**: quotation marks balanced and nested; capitals after `?` and `!`; parentheses; footnote anchors.
4. **Meaning by alignment** (from `pipeline/notes.py`, `otnotes.py`): the SBLGNT's apparatus and the BSB's notes naming
   a version; numerals against the Hebrew; verses much shorter or longer than the original; Castellio's *G.…H.* marks;
   added: negations (οὐ/μή, לֹא/אַל, with no Latin *nōn*/*nē*, and the reverse), and proper names in one text and not the
   other.
5. **Parallel passages**, the Latin compared verse by verse: the Synoptic Gospels first; later Samuel–Kings with
   Chronicles, 2 Sam 22 with Ps 18, Ps 14 with 53, Isa 36–39 with 2 Kgs 18–20, Jer 52 with 2 Kgs 24–25, Ezra 2 with
   Neh 7.

### 3.2 The style rules, before the pilot

**Approved 2026-12-09** (decision 91; Nathan: "I want to fully update punctuation to modern Latin edition standards. You are already reading every verse anyway, so let's just add these standards to your output."): `docs/style-rules.md`, modern
critical editions' punctuation throughout, commas included (syntactic, Teubner practice); exclamation marks where
the Latin exclaims; paragraphs by the Latin, Castellio's own breaks, the NRSVue, and the BSB to settle a tie. The
readers write each verse's punctuation in the same pass. The draft's plan follows.

The readers need one model, written down with examples, or 15,000 colons and a thousand paragraph breaks will be
judged a thousand ways. Claude drafts, for Nathan's approval (the one step that waits on him):

- **Punctuation and capitals** (`docs/punctuation-plan.md` steps 1–3): the model edition's practice; the colon's
  kinds (before speech, explanation or a list: kept; between independent clauses: semicolon or full stop; message
  formulas); capitals after `?` and `!`; commas only where the syntax needs a pause. Each rule with examples from the
  text.
- **Paragraphs**: the present breaks follow the BSB (`layout` column). The rule: a break where the Latin turns (a new
  scene, speaker, argument or day; Castellio's own sentence and his printing's paragraphs as evidence, 1573's for the
  NT); the NRSVue's and the BSB's breaks as modern practice; no break inside one of Castellio's sentences; a long run
  of speech broken where the argument turns. With examples.

These go into `brief.md`, so later books and the Apocrypha follow them.

### 3.3 The pilot: Mark

One reader, Mark 1–16, every verse, as §2, with the tools' flags and the style rules. Claude checks every finding.
The pilot settles: what the tools miss; how many chapters a reader does well in one run; what a book costs in quota
(paced as `pace-subagents`: one reader at a time over the window); the findings' format; and how often a finding is
an edge case. Nathan sees Mark's results and its edge cases before the rest begins.

### 3.4 The full pass

The New Testament, Matthew to Revelation (Mark done), then the Old Testament, Genesis to Malachi. Per book:

1. The tools' flags.
2. Readers in blocks of chapters (the size the pilot sets), the NRSVue read online for each chapter (decision 3:
   never stored or copied into the repo). Each writes `data/review/audit/<book>/rN.md` and the rows for the layout
   and forms files: every finding with its verse, kind, confidence, the Latin, the NRSVue and the Hebrew or Greek
   where they bear on it, and the remedy (an Apply line, or a note's text).
3. Claude checks every finding against its evidence (page images for wording), and writes
   `data/review/<book>-audit.md`: the high-confidence changes in sections by kind, each with its Decision line (§0,
   point 4), checked by `review check`; the edge cases in their own section for Nathan.
4. `review apply` for the high-confidence sections; gold rebuilt; the book built and looked at; the edge cases added
   to `HUMAN.md`.

### 3.5 Last

Cross-book checks: names, the notes' formulas and wording, the parallel passages, the front matter's account of the
notes and of the punctuation (`text/FRT.usfm`); a full build; every format looked at.

## 4. Size

About 1,190 chapters, every verse read. A guess until the pilot measures it: six to ten chapters a reader run, so
120–200 runs, each checked by Claude, over several weeks at the pace the usage window allows.

### 4.1 Cost, measured in the pilot (2026-12-09)

Mark 1 (one reader, 45 verses): 155k tokens, about 6% of the 5-hour window. Mark 2–4 (one reader, 104 verses):
200k tokens, the window 54% → 77% (that figure includes the orchestrating session, then at 260k tokens of context,
re-read on every step). Cut the same day:
- the packets keep only what a reader uses: the USFM span (it holds the Latin), the SBLGNT with only the TR's
  differing words (NT), the Hebrew without its accents and the LXX (OT), 1738's paragraph starts, and the other
  printings only for traced verses (Mark 1–4: 168 KB → 65 KB);
- the brief is self-contained, with a rule card and an example row, so a reader no longer reads `brief.md`, this
  plan, the style rules and an earlier reader's files (about 52 KB → 8 KB), and is told to work in few tool calls;
- the audit is run from a fresh session, whose own context stays small, checking the readers' rows by script.

**Sonnet test** (2026-12-09, Nathan's request): one Sonnet reader on Mark 1 under the lean brief
(`data/review/audit/Mark/sonnet-r1.*`, kept out of `--proposals`): 96k tokens, 6 tool calls, 74 s, the window
91% → 92% (an upper bound: the gauge reads whole points and counts every session on the account; from here on a reader's own token count is the cost figure). Against Opus's r1 (old brief, 24 rows): Sonnet wrote 12 rows, all on verses
Opus also changed; 9 identical (the 1:13 soft hyphen, commas at 7, 9, 17, 31, the merged paragraphs at 25, 26, 38,
43). Where they differ, Opus applied rule 2.4 correctly and Sonnet did not: 1:10 Sonnet put a comma before *et*
joining two objects of *vīdit*; 1:44 kept *et,* with no ground; 1:41 kept the comma between subject and verb
(*miseritus, illum*). Sonnet missed ten comma rows Opus found (1:5, 15, 16, 19, 20, 21, 29, 32, 34, 45), and gave
the two edge cases (1:1 *Deī Fīliī*, 1:24 *Heu! Quid*) as open questions in its `.md` but no row. It invented no
slip. One finding Opus did not make: a note at 1:41, *ὀργισθείς* ‘īrātus’ (the SBLGNT's reading; the TR's
*σπλαγχνισθείς* is Castellio's *miseritus*), on what is said of Christ; a fair candidate under the note rule, but
its formula *Cōdicēs antīquiōrēs habent* overstates the witness (Codex Bezae and a few Latin ones): an edge case.

**Opus, Mark 5–7** (2026-12-09, after the 22:00 reset; the lean brief, as Sonnet had): 148,685 tokens, 11 tool
calls, 344 s, for 136 verses: about 50k tokens a chapter, 1.1k a verse (Sonnet on Mark 1: 96k, 2.1k a verse); the
window 0% → 4% (an upper bound, other sessions included), so about 1.3% a chapter against 6–8% before the cuts.
68 rows (22, 31, 15), 52 high and 16 edge; no slips; two new notes, both edge (6:20 *πολλὰ ἠπόρει*, 7:19
*καθαρίζων*). The script took them into `mark-audit.md` (144 verses, 224 Apply lines, all matching).

**Opus, Mark 8–10**: 149,555 tokens, 11 tool calls, 323 s, for 140 verses (about 50k a chapter again); the window
5% → 8% (upper bound). 70 rows (18, 28, 24), 56 high and 14 edge; no slips, no new notes (10:25's checked); six
phrases the TR alone has bracketed under decision 52 (8:26 high; 9:24 twice, 9:38, 9:45, 10:29 edge, the reader
asking how short a phrase may go unbracketed). `mark-audit.md`: 214 verses, 339 Apply lines, all matching.

**Opus, Mark 11–13**: 144,048 tokens, 12 tool calls, 325 s, for 114 verses; the window 9% → 12% (upper bound).
74 rows (23, 22, 29), 57 high and 17 edge; no slips, no new notes (12:29's checked); five TR-only phrases
bracketed, all edge (11:10, 12:30, 13:8, 13:11, 13:33), four more raised without rows. `mark-audit.md`: 288
verses, 462 Apply lines, all matching.

**Opus, Mark 14–16**: 139,990 tokens, 10 tool calls, 273 s, for 139 verses; the window 12% → 14% (upper bound).
73 rows (38, 22, 13), edge rows on three paragraphs and six punctuation calls; no slips, no new notes.
`mark-audit.md`: 361 verses, 578 Apply lines, all matching after one fix by hand (14:21, two Apply lines on the
same *illī,*: the later one lengthened to *illī, numquam*).

**Mark, the whole pilot under the lean brief** (5–16, 529 verses, four Opus readers): 582k tokens, about 48k a
chapter and 1.1k a verse; the window 0% → 14% for twelve chapters with this session's own steps (about 1.2% a
chapter, an upper bound). So a block of three or four chapters a reader holds, at about 4% of the window a block.

## 5. Next

1. ~~Claude drafts the style rules (§3.2) for Nathan's approval, and builds the tools (§3.1) meanwhile.~~ Done
   2026-12-09: rules approved (decision 91), tools built (`pipeline audit`).
2. The pilot on Mark (§3.3).
3. The New Testament, then the Old.
4. The second pass (§6): length-only homographs, on the finder's candidates.

## 6. Second pass: length-only homographs (2026-12-17)

The first pass traced every edited word to the printed one. A macron cannot fail that trace: *hoc* and *hōc* both
trace to 1738's *hoc*, so the readers had no flag at *ab hoc diē* (Haggai 2:18–19, found after the audit,
`data/review/hoc-ablative.md`), and they read for what was flagged. The second pass does not reread the books. A
finder picks the verses where a word could be one form or another by its length alone, and a reader checks only
those verses.

    python -m pipeline.quantity [BOOK…]   → data/review/audit/<osis>-quantity.md (a count per book)

What it looks for (`pipeline/quantity.py`, tests in `pipeline/tests/test_quantity.py`):

- ***hoc* / *hōc*.** *hoc* after an ablative preposition (not *cum*, which may be the conjunction), or before an
  ablative noun or adjective: a word in -ō, -ā, -ē or -e whose stem the settled text also has in another case
  (*diē*: *diem*; *audītō*: *audītus*), not a verb (*faciō*: *faciunt*), an adverb (*certō*) or an i-stem neuter
  (*omne*: *omnia*). *hōc* after an accusative preposition or before *est, erat, fuit, sit, esse*.
- **Perfect or present** (*venit / vēnit, fugit / fūgit, legit / lēgit, emit / ēmit, fodit / fōdit* and their
  compounds): the present in a verse with perfects and no presents, and the perfect in a verse with presents
  (-ant, -ent, -unt, not imperfects or futures) and no perfects.
- **Fourth declension** (*frūctus / frūctūs*; the stems from the -ūs forms the settled text has): -us beside an
  accusative plural or after an accusative preposition; -ūs after an ablative preposition or beside a nominative in
  -us. Names and capitalized words are left (*Jēsūs*), and so is a following genitive.
- **The pairs added the same day** (the settled text's counts, each word once): *hic / hīc* (197 / 253): *hic* before
  *ego, tū, nōs, vōs* or beside a verb of being here, *hīc* before a masculine noun it could agree with;
  *occidō / occīdō* (fall, set / kill; every form but *occidēns* and *occiduus*): the short stem with no sun or moon in
  the verse, the long one with them; *cadō / cædō* (*cecidit / cecīdit* 21 / 1, and their other forms): the short
  stem after an accusative that is no preposition's object, the long one with none; *jacere / jacēre* (3 / 0): *jacere*
  with no object before it; *solum / sōlum* (25 / 146): *sōlum* after a genitive (*terræ, templī*), a preposition or
  *nātāle*, *solum* after *nōn, nec, mē, tē* or before *sed*; *latus / lātus* (65 / 1): *lātus* without *esse*,
  *latus* beside a measure; *malus / mālus* (*malum / mālum* 173 / 2): the short forms beside *pūnic-, aure-, arbor-*,
  and every long noun form not beside *pūnic-*; *liber / līber* (14 / 9): *liber* beside *esse* or *servus*. The tense
  check took *comedit* (8 / 15 *comēdit*) and the first persons plural (*venimus / vēnimus* 0 / 14, *fugimus, legimus,
  ēmimus* and compounds). *edit / ēdit* (0 / 10) was left out: every *ēdit* is *ēdere*'s present (puts forth), and the
  tense check would misread it.

Most candidates are right: the finder picks a context, the reader reads the sentence. A historical present
(*Banaiās … venit, et … imperat*; 1 Samuel 15:12–13 *māne surgit … venit*), *hoc* as the object of an ablative absolute
(*Hoc illā … faciente*), *hoc* with an instrumental ablative beside it (*hoc animō reputāns*), *post mē venit* (John 1:27,
present in the Greek) and *Vōs, domus Aharōnis* (Psalms 115 and 135, a collective vocative) stay as they are.

**Size.** 147 candidates in 47 books on 2026-12-17 (24 *hoc*, 48 tense, 28 fourth declension, 16 *cadō / cædō*,
9 *solum*, 9 *malus*, 8 *occidō*, 2 *jacere*, 2 *hic*, 1 *liber*; the first three kinds after rules that cut a first run
of 430 to 95). Claude read them all the same day, with the verse before each.

**What came of it.** 33 changes in 19 books (`data/review/<osis>-quantity.md`, each with its reason and an exact
**Apply** line against `text/<USFM>.usfm`, checked by `review check`), applied on Nathan's word (decision 146, 2026-12-17): *hōc* 3 (Tobit 2:4, Bel 37,
Ezekiel 45:16), the perfect 11 (*fūgit, effūgit, vēnit, supervēnit, subvēnit, comēdit*), *frūctūs, tribūs* 4,
*solum* (ground) 7, *occīd- / occid-* 5, *cecīdit / ceciderō* 2, Daniel 12:5 *Hīc ego*, Proverbs 25:11 *Aurea māla*,
1 John 5:19 *jacēre*. 1 Maccabees' three (10:2, 10:77, 11:23 *Hoc audītō*) are listed for the other workstation, not
written. Candidates left as they are need no line; the per-book candidate lists (`data/review/audit/<osis>-quantity.md`)
keep them.

**What reads it.** Per book, `data/review/<osis>-quantity.md`: for each change, the verse, the word, the reason (the
construction) and an exact **Apply** line; applied like the audit's other files, by `review apply` once Nathan accepts.

The *-a / -ā* ablative of the first declension (*eā, quā, suā*) is already the first pass's form check.
