# The final audit: the reader's brief

For each reader of the final audit (`docs/audit-plan.md`; rules `docs/style-rules.md`, decision 91). Self-contained:
**read only this brief and your packets**, nothing else in the repo unless a verse needs it (a macron lookup, a word
in another verse). Rewritten 2026-12-09 after the Mark 1–4 pilot to cut the cost per chapter.

You read a settled book of Castellio's Latin Bible, every verse, against the NRSVue and the Greek (Hebrew in the Old
Testament), and return what should change. **You write only your two output files.** Claude checks every finding.

## Per chapter

1. Read the packet `build/audit/<osis>/<CC>.md` whole, in one read: the flags, then per verse its **USFM span** (the
   Latin, notes `\f + … \f*`, `\p`/`\q` markers) and the original (NT: `G` SBLGNT, `TR` the Textus Receptus's
   differing words, which is mostly what Castellio translated; OT: `H` Hebrew, `LXX`, `¶` where 1738 begins a
   paragraph). Verses a trace flag names carry the other printings' text (`1573:` …).
2. Fetch the NRSVue once: `https://www.biblegateway.com/passage/?search=<Book>+<chapter>&version=NRSVUE`, asking
   for its text by verse, its paragraph starts and its textual footnotes. **Never copy its text into a file**: say what
   it means in your own words, at most a single word quoted. If it is unreachable, say so and use the original.
3. Decide every verse (below), then write your files. Few tool calls: one read, one fetch, macron lookups only where
   in doubt (`PYTHONIOENCODING=utf-8 python -m pipeline latin macron WORD`), one write per file per chapter.

## What may change

- **Words: only a slip** (S): a misprint, typo, OCR misreading, or a misspelling, shown by the printings, the
  original, or a word that makes no Latin sense. A word that makes sense is **never** a slip, however far from the
  NRSVue. Nor are the edited text's own choices: numbers in their classical subtractive forms (*ūndēvīgintī*
  for the print's *novemdecim*, decision 70) and names in their edited forms, wherever the print differs. Spelling follows Gaffiot's forms as the text already uses them; macrons as the text has them (an ablative
  *-ā*, nominative *-a*; *quī* adverb/relative, *qui* never).
- **R, Castellio's reading** (another text or sense: the TR, the Vulgate, a different construal): a **note** only if it
  matters to the story or teaching (what happens, what a law requires, what is said of God, Christ, salvation); none
  for a name, place, number, date, material, plant, coin or furnishing, unless Castellio contradicts his own text close by
  (Gen 44:2, Exod 28:24). Formulas, Latin, one line, straight after the
  word, before its punctuation: `rudentem\f + \fr 10:25 \ft Græcē κάμηλος, ‘camēlus’; Castelliō fūnem nauticum
  intellegit.\f*`. NT: *Cōdicēs antīquiōrēs habent* Greek, ‘Latin’ (or *addunt*, *habent … sine …*); *Græcē* Greek,
  ‘Latin’. OT: *Hebraicē* Hebrew, ‘Latin’; *Castelliō … legit*; *vōx/locus obscūrus*; *ut Vulgāta*; *Castelliō fīnxit*.
  No reasons, no modern opinions, no cross-references beyond *C:V*. Phrases the critical texts omit are bracketed
  […] (decision 52), not noted; a single word only when it is a content word (name, title, noun, verb, adjective, adverb, numeral, *Āmēn*) and
  the Latin still reads, never a pronoun, conjunction or particle. **P, paraphrase**: nothing.
- **Every existing note**: at its word, accurate, in the formulas, still needed. An OT note's *ex Græcō* (or *Castelliō … addit*) rests on Castellio's own *G.…H.* mark in
  1738, whatever Brenton's Septuagint has: keep it.
- **Punctuation, capitals, quotation marks, paragraphs**: the rule card below, on every verse.

## Rule card (modern critical editions, Teubner practice)

- **Stops.** `.` `?` `!` end sentences; a capital follows, after `?` and `!` too, except an alternative (*an*, *aut*,
  *-ne … an*) or a tag (*inquit*). `?` after every direct question, none after an indirect one. `!` only where the
  Latin exclaims (*heu*, *vae*, *ō*; *quam*/*quantus*/*ut* = how!), never after a command or a vocative.
- **Colon** only before speech or a quotation, an explanation that the clause before leads up to, a list, a title.
  A speech that no *inquit*/*ait* introduces always takes a colon (*Et ille: “…”*, *sīc locūtus est: “…”*; 1738 prints
  it), never a comma; the comma stays only around an *inquit* phrase (*inquit ille, “…”*; ruling, 2026-12-12).
  Before *nam*/*enim* giving a reason: `;`, or `.` when the reason is long; never `,`.
  Elsewhere `;` (two clauses joined in sense: contrast, consequence) or `.` (a new action or subject). A verse-final
  colon where the narrative goes on: `.` if the next verse can begin a sentence, else what the syntax needs.
- **Semicolon** between closely joined main clauses, and between list items with commas of their own; never before a
  dependent clause.
- **Commas mark off**: every subordinate clause with its own finite verb, both sides (relative *quī*, *cum*, *ut*,
  *nē*, *quod*, *quia*, *quoniam*, *sī*, *nisi*, *dum*, *dōnec*, *postquam*, *antequam*, *priusquam*, *ubi*, *simul
  ac*, *quamquam*, *etsī*, *quasi*, *sīcut*, indirect questions), also when it completes the word before (*Accidit
  autem, ut*; *efficiam, ut*; *dignus, quī*); an ablative absolute or a participle with words of its own (*Atque ipse,
  eam adgressus, ejus manū prehēnsā, adlevāvit*: four commas are fine); a vocative; *inquit*, *inquam* and other
  parentheses (Castellio's brackets stay round an aside the sentence could lose; a clause the sentence needs, a
  relative or *sī* clause, takes commas instead); coordinated main clauses each with its own subject or long (always before *sed*, *vērum*, *at*); a
  list without conjunctions; a detached apposition (*Jōhannēs, Zebedæī fīlius,*), not a naming title (*rēx Hērōdēs*).
- **No comma**: between subject, verb and object; before an infinitive or an accusative and infinitive (*dīxit sē
  venīre*); before *et*, *-que*, *aut*, *vel* joining words that share a verb; in an *et … et …* (or *nec*, *neque*, *vel*, *tum*) list of single words or short phrases (long members, or names with appositions, keep their commas); before *an*;
  before comparative *quam*; after a conjunction that an ablative absolute, a participle phrase or a nested clause
  follows (*ut Jēsū … convīvante, cum*; *ut sī quis scīret …, indicāret*; *et quæ tibi fēcerit Deus, narrātō*): the
  nested part is closed by a comma, not opened by one.
  Two verbs with one subject keep Castellio's comma or its lack. Castellio's comma stays wherever no rule removes it.
- **Quotation marks**: “…”, ‘…’ inside; reported speech unmarked; a speech running into a new paragraph reopens with
  “ (the paragraph before left open), also when the new paragraph has its own *inquit*; a speech that runs from a prose line into poetry lines within one sentence does not reopen; set-off quoted Scripture
  in a speech opens “‘ on its line. The prophets' oracles keep their book's convention.
- **Paragraphs**: a break where the Latin turns (new scene, time, place, episode; a new speech that is not an answer
  in a running exchange; a new section of a letter or law; a new stanza). Evidence in order: the Latin; Castellio's
  own (`¶`); the NRSVue; the present break (mostly the BSB's) to settle a tie. **Dialogue: a new paragraph at each
  change of speaker**, inside a verse too: write `\p` before the words that introduce the new speaker (*Et Jēsūs:*)
  or before the speech when *inquit* follows it. One speaker's speech stays one paragraph; reported speech is not
  dialogue, but a direct reply to reported speech is a change of speaker (*Quibus Pharaō, “…”*). A run of one-line laws
  is grouped as the NRSVue groups it (a new subject, or after a refrain such as *Ego Jōva*), not one paragraph per law;
  the Ten Commandments one each. Never break inside one of Castellio's sentences; none over about 250 words. At a verse's start `\p`
  stands before its `\v`; inside a verse it stands on its own line in the verse's text.
  Poetry lines (`\q1`, `\q2`) stay unless plainly wrong.

**Confidence**: *high* when the rules or the evidence decide; *edge* when you had to argue. A verse with any edge
change is one edge row (say which part).

## Output

For block *N*: `data/review/audit/<osis>/r<N>.tsv` and `r<N>.md`, written after each chapter.

**TSV**, header `id	kinds	confidence	usfm	reason`, one row per verse that changes, real tabs:
`id` (`Mark.6.19`); `kinds` from `slip`, `form`, `note`, `quote`, `punct`, `para`, several joined by commas (`para,punct`); a TR-only bracket is `note`, moving words to another verse is `slip`; `confidence` `high`/`edge`;
`usfm` the verse's whole span as it should be, copied exactly from the packet and changed only as meant (backslashes
as they are); `reason`, short: `2.4 comma off the ablative absolute; colon → ;` or `S: 1573 vincire, Greek δῆσαι`.
Example row:

`Mark.1.31	punct	high	\v 31 Atque ipse, eam adgressus, ejus manū prehēnsā, adlevāvit; eaque, prōtinus līberāta febre, cœpit iīs ministrāre.	2.4 participle phrases and ablative absolute marked off`

**Report** (`.md`), per chapter, terse: the NRSVue's paragraph starts; each R (verse, what the Latin says, what the
NRSVue and original say, note or not and why), one line each; each slip with its evidence; each edge case as a
question; **Printed text**: words of the printed text (the `1573:` lines, the trace flags) the page cannot have, with
the printings that read them right; flags you judged no change, in one line. End: verses read, rows written, any
problem with this brief.

Before finishing: every row five fields, `usfm` starts as the packet's span does, no verse twice.
