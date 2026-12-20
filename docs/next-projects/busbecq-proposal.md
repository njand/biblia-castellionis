# Proposal: a series of Latin reader's editions, beginning with Busbecq's *Turkish Letters*

*Drafted 2026-12-19 by Claude for Nathan; revised the same day for a series repo (one repo for several works) in place
of a repo for Busbecq alone. Internal working notes; nothing here is decided until Nathan says so. Why Busbecq, and
what else was considered: `candidates.md` beside this file.*

The repo is **`latin-reading-editions`** (chosen by Nathan 2026-12-19).

## 1. The project in brief

**The series.** Reader's editions of Latin texts that exist today only as page scans. Each work gets the Castellio
treatment:
- the printed text read once on the page and kept exactly as printed;
- a reading text in Gaffiot 2016 spelling with full macrons, modern paragraphs and quotation marks;
- light notes;
- a website, EPUB and PDF built from one master copy.

All the works share one pipeline, one set of editorial rules and one website. The ranked list of candidates is
`candidates.md`.

**The first work.** Ogier Ghislain de Busbecq, the Habsburg ambassador to Süleyman the Magnificent, wrote four long
Latin letters about his embassy (1554–1562). They were printed as *Itinera Constantinopolitanum et Amasianum*
(letters I–II, Antwerp, 1581) and complete as *Legationis Turcicae epistolae quattuor* (1589). No modern Latin edition
was found (`candidates.md`). Readers today use the English translations (Forster and Daniell 1881; Forster 1927,
reprinted 2005).

**The likely second work** is Martini's *De bello Tartarico historia* (1654). It's short, and its structure (a history
in chapters, not letters) will test whether the shared parts really are shared.

## 2. What carries over from the Castellio Bible, and what doesn't

**The Castellio repo stays as it is.** It's finished and settled, and moving it into the series would mean rewriting
a settled project. The new repo copies from it, and the site can link to it.

**Carries over unchanged (the method):**
- **Phase 1:** the voted lines (the base edition's hOCR, other printings voting word by word), every line read on the
  page image, the printed text kept exactly as printed (decisions 57, 58, 85), and one gate summary per work or part.
- **Phase 2:** the spelling rules (`orthography.tsv`, approved rows) and Gaffiot's headwords; macrons through
  latin-ref (`latin.py`, `LATIN_REF_HOME`); homographs decided in context into `forms.tsv`; layout calls into
  `layout.tsv`; the critic proofreader; one gate summary.
- **The working rules:** *propose, don't silently change*; Apply lines checked to match once; "approved for now"
  (decision 30); cite only evidence seen; a record of each work's editions (`editions.md`); the humanizer only on
  outward prose; commits only on request.

**Carries over with changes (the code).** Most of `pipeline/` is generic once "book, chapter, verse" becomes "work,
division, section". Every command takes the work as its first argument
(`python -m pipeline lines busbecq Ep1 --leaves …`), and reads the work's settings from its config file.

| Module | Use in the series | Change needed |
|---|---|---|
| `net.py`, `tsv.py`, `paths.py`, `ledger.py` | as is | paths resolve under `works/<work>/`; the ledger's unit becomes the division (a letter, a chapter) |
| `archive.py`, `mdz.py` | fetch scans, hOCR, page crops, indents | volume ids come from the work's config |
| `ocrdraft.py` | voted lines, doubts, reading sheets | the voters are the work's other printings, listed in its config (no Wikisource or 1726); running heads and catchwords as before |
| `orig.py` | the printed text from the read lines | sections in place of verses |
| `normalize.py`, `rules.py`, `macronize.py`, `macrons.py`, `quantity.py`, `latin.py` | phase 2 | series-wide rules plus each work's own (§4) |
| `structure.py`, `review.py`, `audit.py` | layout, review files, final audit | no BSB: layout comes from reading the page and the sense |
| `site.py`, `epub.py`, `pdf.py`, `latex.py`, `frontmatter.py`, `publish.py`, `templates/`, `fonts/` | phase 3 | one site with a page per work; an EPUB and PDF per work; the reference scheme, titles, and a link to each section's page in the base edition (the 1573 page links are the model) |

**Doesn't carry over (Bible-specific):** `books.py`, `verses.py`, `versify.py`, `parallel.py`, `notes.py`, `otnotes.py`,
`wikisource.py`, `wordpress.py`, and `align.py`, `collate.py` and `harness.py` in their present form (built around
Wikisource and the KJV).

**General, but only as far as Busbecq needs.** Build what Busbecq requires, with work-specific facts kept in the work's
config and folder. Don't add options for imagined future works. When Martini (or another work) needs something
different, generalize then.

## 3. Decisions to make early

The series-wide decisions go into the root `HUMAN.md`. Busbecq's go into `works/busbecq/HUMAN.md`.

**Series-wide:**
1. **Master format.** I propose keeping a USFM-shaped master (`\c` = division, `\v` = section, `\p`, `\q`, `\f`), so
   that every builder carries over, and adding a TEI export in phase 3 for scholars. Starting fresh in TEI would mean
   rewriting the site, EPUB and PDF builders.
2. **Reference scheme.** Each work is cited as division.section, with sections numbered from the base edition's
   paragraphs where the printings number nothing. Each section links to its page in the base edition.
3. **Editorial rules.** Castellio's rules for spelling, macrons, æ/œ, j, quotation marks and capitals become the
   series' `brief.md`, each rule rechecked for Latin outside the Bible.
4. **Licence** for the editions (the same as Castellio's unless there's a reason to differ), and how each work's
   sources are credited.
5. **The site:** one home page listing the works, then each work's reader. The Castellio Bible gets a link.

**Busbecq:**
1. **Base edition.** My working guess, to be settled by the survey (prompt B):
   - the first complete edition (1589) as base;
   - Antwerp 1581/1582 as the authority for letters I–II, as long as Busbecq was alive (he died in 1592);
   - Elzevir 1633 and the others as voters.

   The DBNL article warns that later printers' corrections "steadily deteriorated" the Latin, so the base should be
   early. **Unverified:** which printings exist, their dates and printers, and the quality of their scans and OCR.
2. **Scope.** The four letters only, or also the *De re militari contra Turcas instituenda consilium* printed with
   them, and the later letters to Rudolf II (CAMENA has those)? I'd start with the four letters.
3. **Citation.** *Ep.* 1.23: the letter, then the section. Elzevir 1633's page given too, since older scholarship
   cites it.
4. **Non-Latin text.** Greek and Turkish words, and the Crimean Gothic word list in letter IV:
   - printed exactly as the base edition has them, with no macrons;
   - marked so the builders can style them;
   - the Gothic list set as a table.
5. **Reader aids.** Beyond the macrons, paragraphs and quotation marks, consider:
   - notes identifying people and places, many of them Ottoman;
   - possibly a gloss of rare or post-classical words for upper-intermediate readers. That would be a new feature,
     and series-wide if adopted, so decide after the pilot.
6. **Parallel text on the site.** Forster and Daniell (1881) is public domain. Forster's translation of 1927 may be
   public domain in the US, as a 1927 publication, but that needs checking.
7. **Names.** Classical forms where Busbecq uses them (*Byzantium*, *Amasia*). Turkish names as Busbecq spells
   them, decided once each in a names list.

## 4. The repository

### Layout

```
latin-reading-editions/
  CLAUDE.md                 working rules for every work; a table of the works and where each stands
  brief.md                  series-wide editorial rules
  PLAN.md                   the method: the three phases, in terms of work / division / section
  HUMAN.md                  series-wide decisions and open questions
  pipeline/                 shared code, ported from Castellio; tests in pipeline/tests/
  rules/orthography.tsv     series-wide spelling rules (approved rows apply to every work)
  docs/                     style rules, audit plan, site and PDF design
  works/
    busbecq/
      work.tsv              the work's config: title, divisions, base edition, voters, volume ids, citation form
      HUMAN.md              this work's decisions and open questions
      editions.md           the record of this work's printings (as docs/editions.md in Castellio)
      text/                 the master copy (the reading edition)
      text/orig/            the printed text, approved
      text/draft/           drafts in review
      data/witnesses/       voted and read lines, OCR witnesses
      data/decisions/       forms, layout and orig decisions
      data/rules/           this work's own spelling exceptions, if any
      data/review/          gate summaries and proposals with Apply lines
  sources/                  raw downloads, cached; git-ignored
  build/                    generated: one site, an EPUB and PDF per work; git-ignored
```

- **Each work is self-contained:** its own data, decisions and review files, so it can be approved and released on its
  own (a release tag per work, e.g. `busbecq-v1.0`).
- **Shared rules and code live at the root.** A change there is checked against every settled work (the tests, and
  the audit run on each), the way the Castellio pipeline guarded settled chapters.
- **The config is a TSV,** not TOML or YAML, so the pipeline stays standard library only.

### Setting it up

Create it next to the Castellio repo:

```powershell
New-Item -ItemType Directory -Force "$HOME\Documents\latin-reading-editions"
```
```powershell
git -C "$HOME\Documents\latin-reading-editions" init -b main
```
```powershell
gh repo create latin-reading-editions --private --source "$HOME\Documents\latin-reading-editions"
```

Then, in the Claude desktop app, start a new Code session in `latin-reading-editions`, and add `biblia-castellionis` and
`latin-ref` as extra folders, so that Claude can read the old pipeline and the macron databases. The macron bridge
finds latin-ref at `../latin-ref` by default, as it does in Castellio.

## 5. The prompts, in order

Each prompt starts a session, or a stage within one, and ends at a point where you look and decide. They're written to
stand alone, so a fresh session needs nothing else.

### A. Lay the foundations (documents only, no code)

```
This is a new repo for a series of reader's editions of Latin texts that exist only as page scans, made the same way
as ../biblia-castellionis. The first work is Ogier Ghislain de Busbecq's Legationis Turcicae epistolae quattuor.
First read, in that repo: CLAUDE.md, PLAN.md §4, brief.md, HUMAN.md's decisions, and docs/next-projects/
(busbecq-proposal.md and candidates.md). Then set up this repo's documents following the proposal's §4 layout: the
root CLAUDE.md (working rules for every work, and a table of works), brief.md (series-wide editorial rules, from
Castellio's, each checked for non-biblical Latin), PLAN.md (the three phases in terms of work / division / section),
HUMAN.md (the series-wide decisions in proposal §3 as open questions, each with your recommendation), and
works/busbecq/HUMAN.md (Busbecq's decisions, the same way). Carry over every working rule from the Castellio
CLAUDE.md that isn't Bible-specific (read each page once; the printed text exactly as printed; propose, don't silently
change; Apply lines; cite only evidence seen; Gaffiot is CC BY-NC-ND; latin-ref read-only; humanizer only on
outward prose; Python 3.12 standard library only; commit only when I ask). Copy candidates.md into docs/. No code yet.
```

*You decide: the series-wide questions in `HUMAN.md`.*

### B. Survey Busbecq's editions

```
Survey the printings of Busbecq's Turkish letters (the Itinera of 1581/1582 and the Epistolae quattuor from 1589 on,
through Elzevir 1633 and later): for each, the date, place, printer, what it contains, who edited it, and whether
Busbecq was alive. Find the scans (MDZ/digitale-sammlungen, archive.org, Google Books, e-rara, Wellcome, Gallica) and
note which have hOCR or usable OCR, with sample accuracy on one page, and count the four letters' pages and rough
words. Check once more that no modern Latin edition or transcription exists (WorldCat, Corpus Corporum, CAMENA,
Google Books full text). Write works/busbecq/editions.md and works/busbecq/data/calibration/scans.md the way
../biblia-castellionis writes docs/editions.md and data/calibration/scans.md, mark what is unverified, and recommend
the base edition and voters in works/busbecq/HUMAN.md. Cite only what you actually saw.
```

*You decide: Busbecq's base edition and voters.*

### C. Port the pipeline

```
Port the pipeline from ../biblia-castellionis/pipeline into this repo, following §2 of
../biblia-castellionis/docs/next-projects/busbecq-proposal.md: copy the generic modules, drop the Bible-specific
ones, and replace books/chapters/verses with works/divisions/sections. Every command takes the work as its first
argument and reads works/<work>/work.tsv; section ids look like busbecq:Ep1.23, with section 0 for a heading.
Shared rules live in rules/, a work's own in works/<work>/data/rules/. Build only what Busbecq needs; no options
for imagined future works. Propose the master format and reference scheme (proposal §3, series-wide items 1–2) in
HUMAN.md before building on them. Bring the tests that still apply, adapted, and make them pass:
python -m unittest discover -s pipeline/tests -t . Keep it standard library only. Wire
`python -m pipeline latin macron` to ../latin-ref as latin.py does there.
```

*You decide: the master format and the reference scheme.*

### D. Fetch and vote, for letter I

```
For busbecq: fetch the base edition and the voters chosen in works/busbecq/HUMAN.md (pipeline fetch busbecq), find
letter I's leaves (lines busbecq --heads), and build its voted lines and doubts (lines busbecq Ep1 … --sheets).
Report: leaves, words voted, words no witness could vote, and the doubts' count, and score the vote on a page or two
you read yourself.
```

### E. Read letter I (phase 1)

```
Phase 1 for busbecq letter I: read every line on the page images (several readers by leaf range, one agent at a time
as in ../biblia-castellionis's practice), with paragraphs, marginalia and any Greek, Turkish or Gothic words exactly
as printed. Build the printed text (orig busbecq Ep1 --read-lines) and write
works/busbecq/data/review/ep1-transcription.md: readers, corrections, doubts where the voters differ in more than
spelling, and anything the page shows that the plan didn't expect.
```

*You decide: approve the printed text of letter I (gate 1).*

### F. Edit and annotate letter I (phase 2)

```
Phase 2 for busbecq letter I: propose the reading text from the approved printed text (spelling to Gaffiot 2016,
macrons, paragraphs, quotation marks, names), with the series-wide rules in rules/orthography.tsv, each checked again
against Busbecq's Latin; a rule that should differ for Busbecq is proposed in works/busbecq/data/rules/, not by
changing the shared one. Draft the light notes (people, places, Turkish and Greek words) in parallel, then a critic
proofread. Write works/busbecq/data/review/ep1-edition.md with every point for me and every rule proposed.
```

*You decide: settle letter I (gate 2).*

### G. Build letter I and take stock

```
Build the site, EPUB and PDF for busbecq letter I and run the checks (phase 3). The site's home page lists the
series' works (only Busbecq so far, and a link to the Castellio Bible). Then write a short retrospective in PLAN.md:
what the pilot cost, what to change before letters II–IV, what in the pipeline is still Busbecq-specific, and whether
to turn the phases into skills (/transcribe WORK, /edit WORK, /release WORK).
```

### H. Letters II–IV

Run D–F for each letter in turn, or together if the pilot went smoothly.

```
Do busbecq letters II–IV the way letter I was done (PLAN.md and the letter I review files are the model).
```

### I. The second work

Once Busbecq is settled, or once its pilot has shown the pipeline works:

```
Add Martini's De bello Tartarico historia (1654) as the series' second work: works/martini/ with its config, HUMAN.md
and editions.md (survey its printings as Busbecq's were surveyed; Trento's Opera omnia vol. 5, 2013, reprints the
1654 Antwerp edition in facsimile with Italian translations). Then list what in the pipeline assumed Busbecq's
structure, and propose the smallest changes that make it serve both.
```

## 6. Risks and unknowns

- **Scan quality.** The 16th-century printings may have poorer OCR than 1738 did, which makes the reading phase
  longer. Prompt B measures this before anything is built.
- **Which text is authentic.** Later printers' "corrections" are a known problem. Phase 1 records where the voters
  differ in more than spelling, and the edition's choice between them is a phase 2 call, as in Castellio.
- **Gaffiot's coverage** of Busbecq's 16th-century words (botany, Ottoman offices, Neo-Latin coinages). Expect more
  words Gaffiot lacks than in Castellio, decided by Claude with evidence and listed for review.
- **Shared code across works.** A change to the shared pipeline or rules can alter a settled work. Keep Castellio's
  guard: settled text is never rewritten by code, and the tests and the audit run on every settled work before a
  shared change is accepted.
- **Size.** The four letters are roughly book-length. The survey should count pages and words before any schedule is
  set.
