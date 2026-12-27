# Punctuation, capitals and paragraphs: the rules for the audit

**Approved 2026-12-09** (decision 91; Nathan: "I want to fully update punctuation to modern Latin edition standards.
You are already reading every verse anyway, so let's just add these standards to your output."). Drafted the same
day (`docs/audit-plan.md` §3.2) from `docs/punctuation-plan.md` steps 1–3. The audit's readers apply them to every
verse in the same pass as the rest of the audit; `brief.md` (Layout) points here.

The model is the way modern critical editions of Latin prose are punctuated (Teubner, Oxford, Loeb): marks by the
syntax and the sense, as a modern reader expects them, not the printer's habits of the sixteenth to eighteenth
centuries. Where those editions differ among themselves, the syntactic (Teubner) practice is taken, because it can
be applied the same way by every reader. The words never change for punctuation's sake, and nothing in the printed text (`text/orig/`) changes.

## 1. What the text has now

Counted 2026-12-09 in the settled text (`data/gold/`): 12,906 colons, 1,148 semicolons, 39 exclamation marks. The
colons by what follows them:

| After the colon | Count | Example |
|---|---|---|
| a lowercase word | 6,520 | Mark 6:19 *eumque interficere volēbat: sed nōn poterat.* |
| nothing (the verse ends) | 3,279 | Mark 1:23 *quī sīc exclāmāvit:* (speech follows in 1:24); Mark 5:21 *convēnit ad eum frequēns hominum multitūdō:* (the story goes on) |
| a quotation mark | 2,863 | Mark 1:7 *pūblicē docēbat: “Venit quīdam post mē…* |
| a capital | 244 | Mark 15:26 *titulō: RĒX JŪDÆŌRUM.* |

Castellio's colon is the printers' all-purpose stop, between a comma and a full stop. A modern reader takes a colon
to announce what follows (speech, an explanation, a list), so most of the 6,520 colons before a lowercase word and
many of the verse-final ones read wrongly today.

## 2. The rules

The readers work from a compact card of these rules in `data/review/audit/reader-brief.md`: a change here is made
there too, in the same turn.

### 2.1 Full stop, question mark, exclamation mark

- **A sentence ends with `.` `?` or `!`**, and the next begins with a capital (2.5).
- **Question mark** after every direct question, including one in reported speech set as direct (*“Quid vīs?”*).
  An indirect question takes none (*rogāvit quid vellet.*).
- **Exclamation mark** only where the Latin exclaims: after an interjection that stands as a sentence or opens one
  (*heu*, *vae*, *ō* with an exclamation), and after an exclamation introduced by *quam*, *quantus*, *ut* (how!).
  Not after a command, a vocative, or a solemn statement: those keep the full stop. (The NRSVue's `!` is a guide to
  where English exclaims, not a rule for the Latin.)

### 2.2 Colon

Kept where it announces what follows:

- **before direct speech** or a quotation: Mark 1:7 *pūblicē docēbat: “Venit quīdam…”*; also at a verse's end when the
  speech opens the next verse (Mark 1:23 *sīc exclāmāvit:*). Always the colon, never a comma, whether or not *inquit*/*ait*
  follows inside the speech (*Et ille: “…”*, Exod 3:7 *Jōva sīc loquitur: “…”*, Exod 5:2 *Quibus Pharaō: “Quis est iste
  Jōva,” inquit, “…”*; Nathan's rulings, decisions 101 and 161, `data/review/speech-colons.md`); commas stand only around
  the *inquit* phrase itself (*inquit ille, “…”*). Speech that is the object of a later verb keeps the comma (1 Kgs 18:39
  *et, “Jōva Deus est,” dīcunt*);
- **before an explanation, a reason or a result** that the clause before leads up to: Mark 2:9 *Utrum facilius est:
  dīcere sīderātō…*; Mark 6:16 *eum esse: ex mortuīs surrēxisse* (the second clause says what the first meant).
  Not before a reason given by *nam* or *enim*, where the conjunction carries the logic: a semicolon, or a full stop
  when the reason is long or starts a new line of thought; never a comma (1 John 5:18 *eum nōn peccāre; nam ex Deō
  nātus sē ipsum servat*; Nathan's ruling 3, 2026-12-11);
- **before a list**, and **before a title or inscription**: Mark 15:26 *titulō: RĒX JŪDÆŌRUM.*

Changed everywhere else:

- **between clauses that could stand as sentences**, the second not explaining the first: a full stop where the
  sense pauses fully (a new action, a new subject), a semicolon where the two belong together (a contrast, a
  consequence, two halves of one event). Mark 6:19 *eumque interficere volēbat: sed nōn poterat* → *volēbat; sed nōn
  poterat*; Mark 6:28 *ac puellæ trādidit: quod puella porrō suæ mātrī dedit* → *trādidit. Quod puella…*; Mark 15:20
  *ipsīusque vestīmentīs induunt: tum crucī fīgendum ēdūcunt* → *induunt; tum…*.
- **at a verse's end where the narrative goes on** without speech: a full stop if the next verse can begin a
  sentence, else a comma or semicolon by the syntax. Mark 5:21 *frequēns hominum multitūdō:* → *multitūdō.* (5:22
  begins *Et ecce…*). A verse whose sentence runs on into the next (a relative, a participle, *ut*) keeps the mark the
  syntax needs (comma), whatever the verse division.
- **within a list of clauses** joined by the sense (Gen 46:12's sons *…Phārēs et Zara: sed Ēr et Ōnān…*): semicolon.

### 2.3 Semicolon

Between clauses closely joined in sense (a contrast, a result, a series of parallel clauses), and between items of a
list that have commas of their own. Not before a clause that depends on the one before (a relative, *ut*, *cum*,
*quia*): that takes a comma.

### 2.4 Comma

Commas follow the syntax (the modern editions' practice), not Castellio's pauses. Every verse's commas are made to
agree with the rules below; Castellio's comma is kept wherever a rule allows it.

**A comma marks off:**

- **every subordinate clause** with its own finite verb, before and after it (unless a stronger mark or the
  sentence's end stands there): relative clauses (*quī*, *quod*, *ubi* = where…), and those opened by *cum*, *ut*,
  *nē*, *quod*, *quia*, *quoniam*, *quandō*, *sī*, *nisi*, *dum*, *dōnec*, *postquam*, *antequam*, *priusquam*,
  *ubi*, *simul ac*, *quamquam*, *etsī*, *tametsī*, *licet*, *quasi*, *tamquam*, *sīcut*, *quemadmodum*, and
  indirect questions (*rogāvit, quid vellet*). Mark 2:26 *ut Deī domum ingressus …, comēderit*. This holds where
  the clause completes the word before it, too (the pilot's question, Mark 1): *Accidit autem, ut*; *efficiam, ut*;
  *nōn sim dignus, quī*;
- **an ablative absolute** and **a participle with words of its own** (*Jēsūs, advocātīs suīs discipulīs, inquit*;
  *Illī, ingentī metū perculsī, dīcere*); a bare participle or a two-word ablative absolute fused with its clause
  (*mē invītō*, *hīs dictīs* at a clause's head) may stand without;
- **a vocative** (*“Simōn, dormīs?”*), and **a parenthetical word or clause** (*inquit*, *inquam*, *ut ait*, *opīnor*),
  on both sides;
- **coordinated main clauses**, each with its own verb, before *et*, *atque*, *ac*, *sed*, *at*, *nam*, *enim*-clauses,
  *aut*, *vel*, *neque*, *-que* when it joins a clause (*fēcit, eratque*); always before *sed*, *vērum*, *at* (a
  contrast), and before *nōn … sed*;
- **items of a series** without a conjunction (*aurum, tūs, myrrham*); the items of a series *A, B et C* take none
  before *et* (Latin has no serial comma), and *-que* none;
- **apposition** that stands apart (*Jōhannēs, Zebedæī fīlius,*), but not a title that names (*rēx Hērōdēs*).

**No comma:**

- between a subject and its verb, a verb and its object or complement, a preposition's phrase and what it modifies;
- before an infinitive, an accusative and infinitive, or an indirect command's infinitive that is the verb's object
  (*dīxit sē venīre*; *jussit eōs discēdere*);
- before *et*, *-que*, *aut*, *vel* joining two words or phrases that share one verb (*Petrus et Jōhannēs*,
  *panem et piscēs*);
- before *quam* of a comparison (*maior quam tū*), unless a clause with its own verb follows it;
- after a conjunction that an ablative absolute, a participle phrase or a clause nested inside it follows: the phrase
  or clause is closed by a comma, not opened by one (*Accidit autem, ut Jēsū in illīus ædibus convīvante, cum…*; Mark
  2:15, the pilot; *mandātum, ut sī quis scīret ubinam is esset, indicāret*, John 11:57; *et quæ tibi fēcerit Deus,
  narrātō*, Luke 8:39; Nathan's ruling 5A, 2026-12-11);
- in a list joined by *et … et …*, *nec … nec …*, *neque … neque …*, *vel … vel …* or *tum … tum …* whose members are
  single words or short phrases (Castellio's polysyndeton: *et Andrēam et Philippum et Bartholomæum*, Mark 3:18;
  *nec impudīcī nec deastricolæ nec adulterī*, 1 Cor 6:10). Where the members are long phrases or clauses, or names
  with appositions, Castellio's commas stay (*et animīs ā malā cōnscientiā ablūtīs, et corporibus aquā pūrā lōtīs*,
  Heb 10:22; *et Appiæ cārissimæ, et Archippō commīlitōnī nostrō*, Phlm 2). Nathan's ruling 4B, 2026-12-11;
- before *an* of a double question (*utrum … an*, *-ne … an*).

Two finite verbs with one subject (*surrēxit et abiit*) keep Castellio's comma or its lack: the rules do not decide
them, and they are left as printed.

A sentence long enough that the rules would chain five or six commas may take a semicolon (2.3) at its main joint
instead. Four commas in a short sentence are the rule working, not a fault: Mark 1:31 *Atque ipse, eam adgressus,
ejus manū prehēnsā, adlevāvit*.

### 2.5 Capitals

- **The first word of a sentence**, and of direct speech (*“Venit quīdam…”*), and of a quotation that is a sentence.
- **After `?` and `!`** a capital when a new sentence begins: Mark 11:28 *“Quā potestāte ista facis? et quis istam
  tibi…”* → *facis? Et quis…*; Mark 14:37 *“Simōn dormīs? nōn potuistī…”* → *“Simōn, dormīs? Nōn potuistī…”*.
  Lowercase where the words after belong to the same question: an alternative with *an*, *aut*, *-ne … an* (Job 6:5
  *Numquid rudit onager apud herbam? aut mūgit…?* stays), and a speech tag (*“Vidētisne hæc omnia?” inquit iīs.*).
- **Not after a colon or semicolon** unless direct speech or a title begins there (*titulō: RĒX JŪDÆŌRUM*).
- Names, peoples, *Deus*, *Dominus*, *Jōva*, *Chrīstus*, *Spīritus* (the Holy Spirit) as the text already has them
  (`brief.md`, the capitals decisions); nothing else capitalized for emphasis.

### 2.6 Quotation marks

As `brief.md` has them (“…” for direct speech, ‘…’ inside it, reported discourse unmarked). **God's words are quoted
everywhere, the prophets' oracles included** (Nathan, 2026-12-27, decisions 161 and 162; the full rule in
`data/review/oracle-quotes.md` and `oracle-quotes/BRIEF.md`): *inquit Jōva*
closes the quotation and reopens it, a formula (*sīc dīcit Jōva:*) stays outside, the prophet's own words and indirect
speech stay unmarked. A message God gives the prophet to deliver is ‘…’ inside God's “…” (Ezek 37:4 *“…dīcitō: ‘Ō ārida
ossa…’”*). A quotation running on over a paragraph reopens at `\p`, not at `\m`. The reader checks that every quotation opens
and closes, at the right words, and is nested right (`data/review/oracle-quotes/check.py` has the test).

### 2.7 Paragraphs

The breaks now follow the BSB (decision 52; `layout` column), split where a paragraph runs over about 250 words. In
the audit each break is judged by the Latin and by modern practice (Nathan: "based on the Latin text and modern
printing practices"), the evidence in this order:

1. **The Latin**: a break where the text turns: a new scene, time, place or episode; a new speech that is not an
   answer in a running dialogue; a new argument or section in a letter or a law; in poetry, a new stanza.
2. **Castellio's own paragraphs** (the indents in 1573 and 1738, in `text/orig/`): evidence of how he read the turn.
3. **The NRSVue's paragraphs**, as modern practice (read online with the chapter, never stored).
4. **The BSB's**, to settle a tie.

So: a BSB break that neither the Latin nor the NRSVue supports is merged; a break is added where both do; where it
is close, the existing break stays.

- **Never inside one of Castellio's sentences** (a change of speaker always begins a sentence). Where a modern Bible breaks inside his sentence, the break moves to
  the sentence's end, or the punctuation (2.2) ends the sentence there if the Latin allows it.
- **Dialogue**: a new paragraph at each change of speaker (Nathan's ruling 1, 2026-12-11), inside a verse too. The
  paragraph begins with the words that introduce the new speaker (*Et Jēsūs: “…”*, *Cui ille respondit: “…”*), or
  with the speech when *inquit* follows it. Speech by one speaker stays in one paragraph; narrative after a speech
  stays with it unless the text turns. Reported speech (no quotation marks) is not dialogue, but a direct reply to it
  is a change of speaker (Exod 5:17 *Quibus Pharaō, “Estis, estis,” inquit…*; decision 101). A break inside a verse
  is a `\p` on its own line in the verse's text (`\v 50 Et Jēsūs: “…”` ⏎ `\p Tum illī…`).
- **Laws**: a run of one-line laws is grouped as the NRSVue groups it (a new subject, or after a refrain such as
  *Ego Jōva*, Lev 19:9–18), not one paragraph per law; the Ten Commandments one paragraph each (decision 101).
- **Parentheses**: Castellio's brackets stay round an aside the sentence could lose; where they hold a clause the
  sentence needs (a relative or *sī* clause, Exod 23:11, 24:10), commas replace them (decision 101).
- **Length**: no paragraph over about 250 words; none of one short sentence unless the text sets it apart (a
  heading, a summary verse, a refrain).

## 3. How readers apply them

- **In the same pass**: the reader reading a verse for the audit sets its punctuation, capitals and paragraph to
  these rules at once, and writes the verse's whole punctuation in one row, not a change per mark.
- Each verse changed is a row in `data/decisions/<osis>.layout.tsv` (the `marks` column, the paragraph markers), as
  the phase 2 readers already write them, with the rules' numbers (2.2, 2.4, 2.5…) as its reason. The words never
  change for punctuation's sake; the printed text (`text/orig/`) never changes.
- **High confidence** (applied under Nathan's standing order, decision 91): a case the rules above decide, as in
  their examples. Most commas, colons and capitals are this.
- **Edge** (to Nathan): a colon that could be read either as announcing or as joining; a clause whose attachment the
  Latin leaves open (where the comma would decide the meaning); an exclamation not covered by 2.1; a paragraph change
  where the evidence of 2.7 divides; any case a reader had to argue for.
