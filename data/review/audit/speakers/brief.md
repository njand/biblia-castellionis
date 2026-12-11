# A paragraph at each change of speaker: readers' brief

Nathan's ruling 1 (2026-12-11): in dialogue, a new paragraph begins at every change of speaker, inside a verse too
(`docs/style-rules.md` §2.7). `find_speakers.py` found, in each paragraph of the edited text, every quotation that
opens a new sentence after an earlier quotation in the same paragraph has closed. It wrote a break at the start of
that sentence. You judge each candidate.

## Input

`<Book>-candidates.tsv`, with columns `id where old new before after`:
- `where` is `start` (a `\p` before the verse's `\v`) or `mid` (a `\p` inside the verse);
- `old` → `new` is the replacement;
- `before` and `after` are about 160 characters of text on each side of the break.

Read more of the chapter in `text/<USFM>.usfm` whenever the context doesn't show who speaks. For example, Matthew is
`MAT.usfm`; the codes are in `pipeline/books.py`.

## The test

- **yes**: the quotation after the break is spoken by someone other than the last quotation before it. The break
  sits at the start of the sentence that brings the new speaker in, such as *Et Jēsūs: “…”*, *Cui ille respondit:
  “…”*, *Tum illī: “…”*. If *inquit* comes after the new speech's first words, the break sits at the speech itself:
  *“Etiam, Domine,” inquiunt.* Narrative between the two speeches stays with the speech before when it tells what
  follows from it (*Itaque apertī sunt eōrum oculī.*), but opens the new paragraph when it is the new speaker
  coming in: a sentence whose subject is the new speaker, leading into the speech (*At Jēsūs eōs adgressus, tetigit.
  “Surgite,” inquit*: the break before *At Jēsūs*). A direct quotation from a crowd or group counts as a speaker,
  and a different group's speech after it is a change.
- **no**: the same speaker goes on, as in *“…?” inquit. “An nōndum intellegitis…”*, or *“A.” Et rursus ait: “B.”*
  said by the same person. Also no when it isn't a dialogue between two speakers: a quotation of Scripture inside a
  speech, a cry of a crowd that the narrator only reports, or a letter.
- **move**: the speaker changes, but the break belongs elsewhere. Usually that is earlier, at a narrative sentence
  that begins the new speaker's action and runs into the speech, as in *Tum Jēsūs, conversus, ait: “…”*. Give a
  corrected `old` and `new`. `old` must occur exactly once in that verse, and `new` must be `old` with ` \p ` inserted,
  or `\v N` → `\p \v N` for a verse start. The id must be the verse the break falls in.

Never break inside one of Castellio's sentences. Don't change any word or punctuation.

## Output

Write `<Book>-verdicts.tsv` with the header `id	verdict	old	new	note`, one row per candidate in the same order.
For yes, copy old and new as they are. For move, give the corrected ones. For no, leave old and new empty. The note
names the two speakers, such as `Jesus → Peter`, in at most 12 words.
