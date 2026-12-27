# Brief: quoting God's words in the prophets

Nathan's rule (2026-12-27, decision 161; `data/review/oracle-quotes.md`, read it, and see chapters 1–4 of `text/MAL.usfm` for the finished
pilot): God's words given directly are quoted. You propose the quotation marks for your chapters. **Write only your own part file**; never edit `text/`,
`text/orig/`, another reader's file or anything else, and commit nothing.

## The rule
1. God's direct words take “…”, whether a tag (*inquit Jōva*, *ait Jōva*) or a formula (*sīc dīcit Jōva:*) marks them, or only the first person
   does. The formula stays outside; the quotation after its colon begins with a capital (*Jōva: quod* → *Jōva: “Quod*).
2. A tag *inquit Jōva* closes and reopens: *“Nōn mihi acceptī estis,” inquit armipotēns Jōva; “nec mihi…”*. At the end of a speech it only closes.
3. The prophet's own words, narrative, headings (*Ōrāculum…*) and frames stay unquoted. Decide speaker changes from the Latin, then the BSB
   (`sources/parallel/bsb/<Osis>.tsv`, and WEB in `sources/parallel/web/`). An oracle that speaks *of* God in the third person throughout is the prophet's.
   Where God is speaking and names himself in the third person, he is still speaking.
4. Speech inside God's words is ‘…’; so marks already in the text as “…” inside a newly opened quotation become ‘…’ (and any ‘…’ inside them “…”).
5. God speaking *to* the prophet (*homō, dīc…*) is one “…” quotation, and the message he is told to deliver is ‘…’ inside it: *“Ī, et dīc: ‘Sīc dīcit
   Dominus Jōva: ego…’”*. No third level for the words after that inner formula; a tag at the nested level closes and reopens the ‘…’. Where the
   text now closes a charge at its colon and leaves the message unquoted, open ‘ for the message and move the closing ” to its end.
6. Indirect speech (accusative and infinitive, indirect question, *quod/ut* clauses) takes no marks, even where the English quotes it.
7. Paragraphs: if a quotation runs on past a `\p` (not `\m`, the unindented line after verse), it reopens there with “ (and ‘ if that is open). Nothing at `\q` lines or `\b`. Prefer
   closing where a tag or formula ends the speech anyway. Everything opened is closed by the end of the speech; a speech may cross a chapter.
8. Only quotation marks, the punctuation touching them, and a capital at a speech's start may change. Never a word, macron, verse number, paragraph
   or line. Commas and stops go inside the closing mark as in the pilot; `;` stays outside after a tag. A footnote `\f …\f*` stays right after its
   word, before the comma and closing mark. Leave quotations that are already right.

## Your file: `data/review/oracle-quotes/<Osis>-<first>-<last>.md` (chapters)
```
# <Book> A–B: God's words quoted

## Clear
**Decision:** pending
1. **1:2** short reason (a few words)
   **Apply:** `Isa.1.2` la: `old text` → `new text`

## Doubtful
**Decision:** pending
40. **5:3** who speaks: the evidence each way; what you recommend
   **Apply:** …

## Notes
- the state at your first and last verse (is a quotation open? which level?), anything odd seen
```
Item numbers run on through the file. *Clear* holds what the rule and the BSB agree on. *Doubtful* is only for real doubts about where a speech begins or ends;
its Apply lines must be complete enough that both sections applied together balance. If a doubtful item were refused, say in it what else would change.
`old text` must occur exactly once in that verse (whitespace is flexible; line markers such as `\q2` count as text, so keep `old` within one line). Lines apply in
order, each against the result of those before it. Use short `old` strings.

## Check
`python data/review/oracle-quotes/check.py data/review/oracle-quotes/<file>.md` (set `PYTHONUTF8=1`): every line matches once, no letters changed, and the marks nest
across your chapters. Fix until clean, and explain any remaining warning in Notes. Read each verse yourself, not by pattern alone. A helper script in the
session's temp folder is fine for writing Apply lines, but judge every speech by reading.

Work through your chapters in order and **save your file after every few chapters**, so nothing is lost if you are stopped. Do not start other agents.
Your final message: under 120 words, with counts (clear, doubtful), check result and the open state at your edges.
