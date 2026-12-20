# The Apocrypha in the King James Version's order; the Greek additions marked (2026-12-18)

*Accepted by Nathan 2026-12-18 ("Accept all"). Proposal for Nathan, from his request of 2026-12-18: "change the book order of the Apocrypha to match the King James
Version (and mention that in the front matter somewhere), and add some sort of indication of the apocryphal additions
to works within standard old testament books."*  It amends decision 55 (the Apocrypha
between the Testaments, in Castellio's order), decision 93 (Castellio's printed order) and decision 112 (the Letter of
Jeremiah placed before Baruch).

Four parts, each with its own **Decision** line:

1. The book order in `pipeline/books.py`.
2. The front matter (`text/FRT.usfm`): the sentence on the Apocrypha's order, the method paragraph, and a new row in
   the *Notæ* table.
3. Corner brackets ⸢ ⸣ around the long additions inside canonical books: 2 Chronicles 33:13, Esther (five places)
   and Daniel 3:23. These are **Apply** lines against settled chapters.
4. Entries in the Apocrypha section's contents (site, EPUB, PDF) that point to those passages.

Then the build work the marks need (§5), and what this leaves alone (§6).

## 1. Book order

The King James Version of 1611 orders its Apocrypha 1 Esdras, 2 Esdras, Tobit, Judith, the Rest of Esther, Wisdom,
Ecclesiasticus, Baruch (with the Letter of Jeremiah as its chapter 6), the Song of the Three Children, Susanna, Bel and
the Dragon, the Prayer of Manasses, 1–2 Maccabees. The edition already matches it in every place but two:

| | Now (Castellio's order) | Proposed (the KJV's order) |
|---|---|---|
| 1 | 3 Esdras (`1Esd`) | 3 Esdras (`1Esd`) |
| 2 | Tobit | **4 Esdras (`2Esd`)** |
| 3 | Judith | Tobit |
| 4 | Wisdom | Judith |
| 5 | Sirach | Wisdom |
| 6 | Letter of Jeremiah | Sirach |
| 7 | Baruch | **Baruch** |
| 8 | Susanna | **Letter of Jeremiah** |
| 9 | Bel | Susanna |
| 10 | 4 Esdras | Bel |
| 11 | 1 Maccabees | 1 Maccabees |
| 12 | 2 Maccabees | 2 Maccabees |

The edition's titles stay as they are (*Esdræ Liber Tertius*, *Liber Quārtus*). They are the Vulgate's numbering,
which is Castellio's; the KJV's are 1 and 2 Esdras. The Letter of Jeremiah stays a book of its own (decision 112); it
only moves after Baruch, where the KJV prints it as Baruch 6.

The change: in `pipeline/books.py`, move the `2Esd` line (with its comment) up after `1Esd`, and the `EpJer` line
(with its comment) down after `Bar`. Rewrite the comments so they record Castellio's places: 3 Esdras after Nehemiah,
4 Esdras after Malachi, the Letter before Baruch. Every format takes its order from `books.BOOKS`
(`epub.sections`, the site's index, the PDF's contents, `cli.py`), so nothing else changes order. Rebuild after.

**Decision:** accept all (Nathan, 2026-12-18, "Accept all")

## 2. Front matter

`text/FRT.usfm` is not verse-scoped, so `review apply` can't apply these. On acceptance Claude makes the replacements
exactly as written, then updates `docs/front-matter.md` (the Latin, its English translation, and the "Decided" entry on
the Apocrypha, which still says "the order inside the section is Castellio's"). The macrons were checked word by word
with `python -m pipeline latin macron`. The names follow the edition's titles (*Nehemīās*, *Malachīās*).

**2a. The order.** In *Ratiō hujus ēditiōnis* (the `\zapoc` sentence):

> old: `\zapoc Librōs apocryphōs, quōs Hebræī nōn habent et ille ex Græcō vertit, inter duo Fœdera posuī, ōrdine servātō quō ipse eōs ēdidit.\zapoc*`
>
> new: `\zapoc Librōs apocryphōs, quōs Hebræī nōn habent, inter duo Fœdera posuī, eōdem ōrdine quō in Bibliīs Anglicīs annī 1611 leguntur. Castelliō eōs Veteris Fœderis librīs interposuerat, Esdræ librum tertium post Nehemīam, quārtum post Malachīam, quod ejus auctōrem vātem dūceret.\zapoc*`

In English: "The apocryphal books, which the Hebrews do not have, I have placed between the Testaments, in the order
in which they stand in the English Bible of 1611. Castellio had set them among the books of the Old Testament: the
third book of Esdras after Nehemiah, the fourth after Malachi, because he held its author to be a prophet."

Two notes on the change:
- It drops *et ille ex Græcō vertit*. That is not true of 4 Esdras, which survives only in Latin; Castellio says so in
  his *Admonitio* (*Hic liber Latinè tantùm extat*, 1554 and 1573, hOCR).
- *quod ejus auctōrem vātem dūceret* paraphrases the *Admonitio*'s *quippe vatem*. That wording is from the hOCR of
  1554 and 1573 and has **not been read on a page image** (`docs/editions.md`, "4 Esdras in 1554, 1573 and 1738"). It
  should be read on the page before release. If it can't be confirmed, end the sentence at *Malachīam*.
  **Read on the page 2026-12-18**: 1573 canvas 644 and 1554 canvas 553 both print *cum cæteris vatibus, quippe vatem,
  coniunximus* (1554 *cęteris Vatibus, quippe uatem*). Confirmed; the sentence stands.
  **Changed 2026-12-18** (Nathan: "Yes, change it"): *in Bibliīs Anglicīs annī 1611* → *in versiōne Anglicā Jācōbī
  rēgis jussū factā (1611)*, which names the KJV rather than only its year, and does not echo the general *Biblia
  Anglica* of the verse-numbers sentence; *Malachīam* → *Malāchīam* (`titles-2026-12-18.md`). Test updated.

**2b. The method paragraph.** It now says that Castellio's marks for words added from the Septuagint or the Vulgate
were left out and the words themselves kept. Add the brackets, for an edition that has the Old Testament:

> old: `addita indicāvit; ipsa verba retinuī.`
>
> new: `addita indicāvit; ipsa verba retinuī\zvt , et quæ longiōra sunt, quæque aliī inter librōs apocryphōs ēdunt, ⸢ ⸣ inclūsī\zvt*.`

In English: "…the words themselves I have kept, and the longer passages, which others print among the apocryphal
books, I have enclosed in ⸢ ⸣."

**2c. The *Notæ* table.** A new row after the `[ ]` row:

> new line: `\zvt \tr \tc1 ⸢ ⸣ \tc2 Longiōra quæ Hebræī nōn habent: Castelliō ea ex Græcō aut Vulgātā addidit.\zvt*`

In English: "Longer passages the Hebrews do not have, which Castellio added from the Greek or the Vulgate." The *ex
Vulgātā* is there because the Prayer of Manasses' note says *ex Vulgātā* and Daniel 3:23's says *ex Græcō et Vulgātā*.

**Decision:** accept all (Nathan, 2026-12-18, "Accept all")

## 3. The marks in the text

The criterion is a passage of a canonical book that the KJV prints as, or within, a book of its Apocrypha. There are
three such cases: the Prayer of Manasses, the Rest of Esther, and the Song of the Three Children. The brackets mark
exactly those and nothing else. Castellio's precedent is his own *G.* … *H.* and *L.* … *H.*: 1554 opens and closes
Esther's additions C, D and E with them (`docs/editions.md`, "Esther in 1554 and 1573"), and the Prayer of Manasses
with *L.* … *H.* (canvases 256–257, read on the page). 1573 and 1738 print *G. L.* … *CHAL.* around Daniel's
insertion (canvases 603–604). So the brackets give his marks back in one modern sign, for these passages only.

Each passage's footnote stays where it is. The bracket now shows where the passage begins, and the footnote then says
where it comes from. So the notes don't need moving, which I had suggested before. The brackets go outside the
quotation marks (a speech or letter that is all Greek is bracketed whole). Checked: every `old` below occurs once in its
file, so once in its verse.

**Decision:** accept all (Nathan, 2026-12-18, "Accept all")

### 2 Chronicles 33:13: the Prayer of Manasses

**Decision:** accept all (Nathan, 2026-12-18, "Accept all"); applied 2026-12-18

The KJV's Prayer of Manasses. Castellio added it from the Vulgate's appendix (the note says so). 1554 marks it *L.* …
*H.*

1. The prayer, from *Domine omnipotēns* to *Āmēn*.

    **Apply:** `2Chr.33.13` la: `“Domine omnipotēns Deus majōrum` → `⸢“Domine omnipotēns Deus majōrum`
    **Apply:** `2Chr.33.13` la: `Hebraicē nōn est.\f*.”` → `Hebraicē nōn est.\f*.”⸣`

### Esther: the Rest of Esther

**Decision:** accept all (Nathan, 2026-12-18, "Accept all"); applied 2026-12-18

The KJV prints these as the Rest of Esther (10:4–16:24), at the end, after Jerome. Castellio sets each one where the
Greek has it. Mordecai's dream (A) and its interpretation (F) are the exception: he sets both after 10:3, under his
own notice.

2. Addition B, the king's first letter (3:13), from *Est autem hoc* to *præstent*.

    **Apply:** `Esth.3.13` la: `Est autem hoc epistulæ exemplum.` → `⸢Est autem hoc epistulæ exemplum.`
    **Apply:** `Esth.3.13` la: `Hebraicē nōn est.\f*.”` → `Hebraicē nōn est.\f*.”⸣`

3. Addition C, the prayers of Mordecai and Esther (4:17), from *Deumque* to *līberā*.

    **Apply:** `Esth.4.17` la: `Deumque, tot ejus opera recordāns` → `⸢Deumque, tot ejus opera recordāns`
    **Apply:** `Esth.4.17` la: `Hebraicē nōn est.\f*.”` → `Hebraicē nōn est.\f*.”⸣`

4. Addition D, Esther before the king (5:1–2). The Greek retells the Hebrew's 5:1–2 at length, rather than inserting
   something beside it, so the brackets enclose the whole retelling: from 5:1 *Deinde* to *et,* at the end of the
   paragraph before 5:3. The NRSV's Greek Esther likewise lets Addition D stand for the Hebrew's 5:1–2. Castellio's
   note says *Quæ 5:1–4 narrantur … auget*. Whether his 5:3–4 also take something from the Greek wasn't checked; they
   are left unbracketed. (Alternative: no brackets for D, only its note.)

    **Apply:** `Esth.5.1` la: `\v 1 Deinde diē tertiō` → `\v 1 ⸢Deinde diē tertiō`
    **Apply:** `Esth.5.2` la: `eam cōnsōlārī, et,` → `eam cōnsōlārī, et,⸣`

5. Addition E, the king's second letter (8:12), from *Est autem ejus* to *invīsa*.

    **Apply:** `Esth.8.12` la: `Est autem ejus epistulæ exemplum` → `⸢Est autem ejus epistulæ exemplum`
    **Apply:** `Esth.8.12` la: `Hebraicē nōn est.\f*.` → `Hebraicē nōn est.\f*.⸣`

6. Additions A and F, Mordecai's dream and its interpretation (after 10:3, as Castellio set them), from *Annō secundō*
   to *in perpetuum.”*. Castellio's own notice before them (*Quod sequitur, id in Græcā linguā …*) stays outside the
   brackets.

    **Apply:** `Esth.10.3` la: `Annō secundō rēgnī Artaxerxis` → `⸢Annō secundō rēgnī Artaxerxis`
    **Apply:** `Esth.10.3` la: `in perpetuum.”` → `in perpetuum.”⸣`

7. The colophon (F's last verse, the Vulgate's 11:1), from *Annō quārtō* to *Hierosolymītānum.*, after Castellio's
   second notice (*Quod sequitur, ab auctōre scrīptum nōn est …*), which also stays outside.

    **Apply:** `Esth.10.3` la: `Annō quārtō rēgnī Ptolemæī` → `⸢Annō quārtō rēgnī Ptolemæī`
    **Apply:** `Esth.10.3` la: `Hierosolymītānum.` → `Hierosolymītānum.⸣`

Left unbracketed: 4:1's Greek phrase *īnsontem … vōciferāns*. It is a few words inside a Hebrew verse, not part of
the KJV's Rest of Esther, and its note is enough.

### Daniel 3:23: the Song of the Three Children

**Decision:** accept all (Nathan, 2026-12-18, "Accept all"); applied 2026-12-18

The KJV's Song of the Three Holy Children (with the Prayer of Azariah); the Vulgate's 3:24–90. Castellio sets it
inside 3:23 (decision 116 kept it in Daniel).

8. From *ambulābant* to the hymn's last line.

    **Apply:** `Dan.3.23` la: `\f* ambulābant in mediā flammā` → `\f* ⸢ambulābant in mediā flammā`
    **Apply:** `Dan.3.23` la: `cujus clēmentia dūret in omnia sæcula.”` → `cujus clēmentia dūret in omnia sæcula.”⸣`

Left unbracketed: 3:30's and 7:9's few Greek words, with their notes as they are.

After applying: `python -m pipeline gold 2Chr Esth Dan`. `text/orig/` is not touched; it keeps the printed marks as 1738
has them.

## 4. The Apocrypha's contents

A reader who looks for the Rest of Esther, the Song of the Three or the Prayer of Manasses in the Apocrypha section
should find them there. Three entries in the section's contents, at the KJV's places, each a link to the passage
(not a copy of it):

| After | Entry | Links to |
|---|---|---|
| Judith | *Reliqua Estēræ* (the KJV's "The Rest of Esther") | Esther 3:13 (the first; the entry lists 3:13, 4:17, 5:1, 8:12, 10:3) |
| the Letter of Jeremiah | *Precātiō Āzarīæ et Hymnus trium puerōrum* (the words of Daniel 3:23's note) | Daniel 3:23 |
| Bel | *Manassis Precātiō* (1554's side-head *Manaßis precatio*) | 2 Chronicles 33:13 |

These would go in `pipeline/books.py` as a short list beside `BOOKS` (title, the book it follows, its verse ids). The
site's index, the EPUB's navigation and the PDF's contents would show them in the section, set apart from the books
(italic, with the place: *Reliqua Estēræ → Estēra 3:13 …*). TXT, TSV and JSON have no contents and don't change.

Psalm 151 gets no entry. The KJV has no Psalm 151 (the NRSV does), and Castellio's own heading in the Psalms (*Hāctenus
ex Hebræō. Quod sequitur carmen, apud Græcōs exstat …*) already marks it. It also gets no brackets.

**Decision:** accept all (Nathan, 2026-12-18, "Accept all")

**Amended** (Nathan, 2026-12-20, "Apply both"): the entries are taken out of the PDF's contents. Set tight under the
book above them, with a reference where every other entry has a page, they read as part of that book (*Reliqua
Estēræ* under Judith), and nothing stands at that place in the volume: a printed contents lists what the volume holds,
in order. The site's index and the EPUB's navigation keep them, as links that go straight to the passage.
(`pipeline/pdf.py`; `\ParsApocrypha` kept, empty, for a `.toc` written before.)

## 5. Build and tools (Claude, on acceptance)

Neither part is checked yet. Both are to be done and tested before rebuilding:

- **Fonts.** ⸢ ⸣ (U+2E22, U+2E23) are outside the site's Gentium subset (`pipeline/fonts/README.md`: U+2000–206F and a
  few signs), so the subset has to be remade with them (whether Gentium Book 7.000 has these glyphs is unverified; if it
  hasn't, ⌜ ⌝ U+231C/231D instead). The PDF's Palatino (`preamble.tex`, T1) lacks them, so `latex.py` needs a mapping
  for them as it has for ⟦ ⟧ (line 257).
- **Tools that read `text/`**: the gold, the audit (edited words traced to the printed text), `notes`, `quantity`,
  `latin macron-check` and the parallels must treat ⸢ ⸣ as punctuation. Then the tests:
  `python -m unittest discover -s pipeline/tests -t .`

## 6. Left as it is

- The small Septuagint and Vulgate pluses (Proverbs' sixteen, the 39 Psalm-title notes, 1–2 Samuel, Exodus, Ezekiel and
  the rest): footnotes only, as now.
- Susanna and Bel stay books of their own (decision 116), at the KJV's places, which they already have.
- The notes' wording. Esther 5:1's note (*Quæ 5:1–4 narrantur*) and Addition D's end at 5:2 (item 4) don't quite
  agree, which may be a point for your later reading.
- `docs/editions.md` gets nothing new: no edition was examined for this.
