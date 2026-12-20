"""Stage 7: the USFM model and every published format (website, EPUB, print LaTeX, TXT/TSV/JSON)."""

import json
import pathlib
import re
import tempfile
import unittest
from unittest import mock
import xml.etree.ElementTree as ET
import zipfile

from pipeline import books, epub, gold, latex, pdf, publish, site

MATT = books.BY_OSIS["Matt"]
SAMPLE = """\\id MAT Biblia Sacra ex Sebastiani Castellionis interpretatione
\\usfm 3.0
\\ide UTF-8
\\h Matthæus
\\toc1 Ēvangelium Auctōre Matthæō
\\toc2 Matthæus
\\mt1 Ēvangelium Auctōre // Matthæō

\\c 1
\\cd Generis Chrīstī ēnumerātiō.
\\p
\\v 1 Ēnumerātiō generis Jēsū,
prōgnātī Dāvīde:
\\q1 \\v 2 Abrahāmus genuit Isaācum.
\\q2 Isaācus Jācōbum.
\\m
\\v 3 Jōsē\u00adphus vērō dīcentem: “\\qt Ex Ægyptō ēvocāvī.\\qt*”
\\v 4 “Numquam nē lēgistis? \\q1 \\qt “‘Per os īnfantium\\qt*
\\b
\\q2 \\qt laudem condis.’”\\qt*

\\c 2
\\nb
\\v 1 Hīc ȳ.
"""


def sample():
    return publish.parse(SAMPLE, MATT)


class Model(unittest.TestCase):
    def test_structure(self):
        book = sample()
        self.assertEqual((book.short, book.long, book.title), ("Matthæus", "Ēvangelium Auctōre Matthæō",
                                                               [("Ēvangelium Auctōre", False), ("Matthæō", False)]))
        first, second = book.chapters
        self.assertEqual(first.summary, "Generis Chrīstī ēnumerātiō.")
        self.assertEqual([b.kind for b in first.blocks], ["p", "q1", "q2", "m", "q1", "b", "q2"])
        self.assertEqual([b.kind for b in second.blocks], ["nb"])

    def test_chapter_zero(self):
        # Sirach's preface (\c 0) takes no numeral, so its chapter 1 is numbered 1, not 2
        usfm = ("\\id SIR x\n\\h Ecclesiasticus\n\\mt1 Ecclesiasticus\n\\ms Praefatio\n\\c 0\n\\p\n\\v 1 Cum.\n"
                "\\c 1\n\\p\n\\v 1 Omnis.\n")
        tex = latex.to_latex(usfm)
        self.assertIn("\\Pars{Praefatio}\n\n\\CaputNullum\n\\Versus Cum.\n\n\\Caput\n\\Versus Omnis.", tex)
        self.assertEqual(tex.count("\\Caput\n"), 1)

    def test_part_heading(self):
        # \ms before a \c heads that chapter (the Psalms' PSALMORVM LIBER II.), in every format
        usfm = ("\\id PSA x\n\\h Psalterium\n\\mt1 PSALMORVM\n\\c 1\n\\p\n\\v 1 Beatus.\n"
                "\\ms PSALMORVM LIBER II.\n\\c 2\n\\d Asaphi cantio.\n\\p\n\\v 1 Quid.\n")
        book = publish.parse(usfm, books.BY_OSIS["Ps"])
        self.assertEqual([(c.part, c.title) for c in book.chapters], [("", ""), ("PSALMORVM LIBER II.", "Asaphi cantio.")])
        self.assertIn('<p class="ms">PSALMORVM LIBER II.</p>', site.chapter_html(book.chapters[1], str, "c"))
        self.assertIn("\\Pars{PSALMORVM LIBER II.}\n\n\\Caput[\\Titulus{Asaphi cantio.}]\n", latex.to_latex(usfm))
        for bad in ("\\ms\n\\c 2", "\\ms A\n\\p", "\\ms A\n\\ms B\n\\c 2"):
            with self.subTest(bad=bad), self.assertRaises(publish.UsfmError):
                publish.parse(usfm.replace("\\c 2", bad, 1).replace("\\ms PSALMORVM LIBER II.\n", "", 1)
                              if bad.startswith("\\ms") else usfm, books.BY_OSIS["Ps"])

    def test_verses(self):
        rows = {vid: text for vid, _, _, text in publish.verses(sample())}
        self.assertEqual(rows["Matt.1.0"], "Generis Chrīstī ēnumerātiō.")
        self.assertEqual(rows["Matt.1.1"], "Ēnumerātiō generis Jēsū, prōgnātī Dāvīde:")
        self.assertEqual(rows["Matt.1.2"], "Abrahāmus genuit Isaācum. Isaācus Jācōbum.")
        self.assertEqual(rows["Matt.1.3"], "Jōsēphus vērō dīcentem: “Ex Ægyptō ēvocāvī.”")   # no soft hyphen
        self.assertEqual(rows["Matt.1.4"], "“Numquam nē lēgistis? “‘Per os īnfantium laudem condis.’”")

    def test_verse_range(self):
        """A verse standing for a range of the KJV's (\\v 12-83, Num 7): its id, its number shown, the next verse."""
        book = publish.parse(SAMPLE.replace("\\v 3 ", "\\v 3-5 ").replace("\\v 4 ", "\\v 6 "), MATT)
        rows = {vid: text for vid, _, _, text in publish.verses(book)}
        self.assertIn("Matt.1.3-5", rows)
        self.assertIn("Matt.1.6", rows)
        html = site.chapter_html(book.chapters[0], lambda n: f"v{n}", "c1")
        self.assertIn('id="v3-5" href="#v3-5">3–5</a>', html)
        self.assertIn("³–⁵", publish.reading_text(book))
        number = publish.verse_segments(book.chapters[0])
        self.assertEqual(publish.cite("Matt", 1, next(n for n in number if n == 3)), "Mt 1:3–5")
        with self.assertRaises(publish.UsfmError):           # the verse after a range follows its last number
            publish.parse(SAMPLE.replace("\\v 3 ", "\\v 3-5 "), MATT)

    def test_footnote(self):
        """A footnote (decision 53): out of the verse's text; a letter and the note in every format."""
        note = "\\f + \\fr 1:3 \\ft Græcē κάμηλος; Castelliō fūnem.\\f*"
        book = publish.parse(SAMPLE.replace("dīcentem: ", f"dīcentem{note}: "), MATT)
        rows = {vid: text for vid, _, _, text in publish.verses(book)}
        self.assertEqual(rows["Matt.1.3"], "Jōsēphus vērō dīcentem: “Ex Ægyptō ēvocāvī.”")
        text = publish.reading_text(book)
        self.assertIn("dīcentemᵃ:", text)
        self.assertIn("a 1:3 Græcē κάμηλος; Castelliō fūnem.", text)
        page = site.chapter_html(book.chapters[0], str, "c1")
        self.assertIn('<sup class="fn"><a epub:type="noteref" href="#c1-na"', page)
        self.assertIn('<aside class="fn" epub:type="footnote" id="c1-na">', page)
        tex = latex.to_latex(SAMPLE.replace("dīcentem: ", f"dīcentem{note}: "))
        self.assertIn("dīcentem\\footnote{\\textbf{1:3} Græcē \\Graece{κάμηλος}; Castelliō fūnem.}:", tex)

    def test_brackets_in_latex(self):
        """A poetry line that opens with "[" must not become \\\\[<length>] (Matt 6:13); ⟦ ⟧ are drawn."""
        tex = latex.to_latex(SAMPLE.replace("\\q2 Isaācus Jācōbum.", "\\q2 [Isaācus Jācōbum.]")
                             .replace("\\v 3 Jōsē", "\\v 3 ⟦Jōsē"))
        self.assertIn("{[}Isaācus Jācōbum.{]}", tex)
        self.assertIn("{[\\kern-.18em[}Jōsē", tex)

    def test_rejects_what_the_edition_does_not_use(self):
        for bad, message in ((SAMPLE.replace("\\m\n", "\\s1 Heading\n"), "s1"),
                             (SAMPLE.replace("\\v 3 ", "\\v 5 "), "verse 3 was expected"),
                             (SAMPLE.replace("ēvocāvī.\\qt*", "ēvocāvī."), "twice in a row"),
                             (SAMPLE.replace("\\c 2", "\\c 3"), "chapter 2 was expected")):
            with self.subTest(message=message), self.assertRaisesRegex(publish.UsfmError, message):
                publish.parse(bad, MATT)

    def test_subscription(self):
        """\\cls: a letter's subscription, set apart after the last verse and outside its text."""
        usfm = SAMPLE.rstrip("\n") + "\n\\cls Scrīpta est Corinthī.\n"
        book = publish.parse(usfm, MATT)
        self.assertEqual(book.chapters[1].closing, "Scrīpta est Corinthī.")
        rows = {vid: text for vid, _, _, text in publish.verses(book)}
        self.assertEqual(rows["Matt.2.1"], "Hīc ȳ.")
        self.assertEqual(gold.rows(usfm, "Matt")[-1][1], "Hīc ȳ.")
        self.assertTrue(publish.reading_text(book).rstrip().endswith("Hīc ȳ.\n\nScrīpta est Corinthī."))
        markup = site.chapter_html(book.chapters[1], str, "c")
        self.assertTrue(markup.endswith('<p class="cls">Scrīpta est Corinthī.</p>'))
        self.assertIn("\\Versus Hīc ȳ.\n\n\\Subscriptio{Scrīpta est Corinthī.}", latex.to_latex(usfm))
        with self.assertRaisesRegex(publish.UsfmError, "after the chapter's"):
            publish.parse(usfm + "\\p\n\\v 2 Plūs.\n", MATT)

    def test_speaker(self):
        """\\sp: a speaker's label (the Song, Castellio's of 1554), a line of its own outside every verse."""
        usfm = ("\\id SNG\n\\c 1\n\\sp Amīca\n\\q1 \\v 1 Ā.\n\\q2 Bē.\n\\sp Solomō\n\\q1 Cē.\n"
                "\\c 2\n\\sp Fēminæ\n\\q1 \\v 1 Dē.\n")
        song = books.BY_OSIS["Song"]
        book = publish.parse(usfm, song)
        rows = {vid: text for vid, _, _, text in publish.verses(book)}
        self.assertEqual(rows["Song.1.1"], "Ā. Bē. Cē.")
        self.assertEqual([r[1] for r in gold.rows(usfm, "Song")], ["Ā. Bē. Cē.", "Dē."])
        self.assertIn("Solomō\n    Cē.", publish.reading_text(book))
        acrostic = publish.parse("\\id LAM\n\\c 1\n\\qa א\n\\q1 \\v 1 Ā.\n\\q2 Bē.\n\\qa ב\n\\q1 \\v 2 Cē.\n", books.BY_OSIS["Lam"])
        self.assertEqual([r[1] for r in gold.rows("\\id LAM\n\\c 1\n\\qa א\n\\q1 \\v 1 Ā.\n\\qa ב\n\\q1 \\v 2 Cē.\n", "Lam")], ["Ā.", "Cē."])
        self.assertIn("א\n    Ā.\n        Bē.", publish.reading_text(acrostic).replace("\n\n", "\n"))
        self.assertIn('<p class="sp">Solomō</p>', site.chapter_html(book.chapters[0], str, "c"))
        tex = latex.to_latex(usfm)
        # the chapter's head, above the drop cap, which goes in the poem's first line
        self.assertIn("\\Caput*[\\Loquens{Fēminæ}]\n\\indentpattern{0}\n\\begin{verse}\n\\begin{patverse*}\n"
                      "\\NumerusCapitis\n\\Versus Dē.", tex)
        self.assertIn("\n\n\\Loquens{Solomō}\n\\indentpattern", tex)
        with self.assertRaisesRegex(publish.UsfmError, "sp not followed"):
            publish.parse(usfm.replace("\\sp Solomō\n\\q1 Cē.", "\\sp Solomō\nCē."), song)

    def test_strip_macrons(self):
        self.assertEqual(publish.strip_macrons("Ēvangelium Jēsū ȳ æ œ “‘’”"), "Evangelium Jesu y æ œ “‘’”")

    def test_settled_books_match_the_gold(self):
        """Every verse of every settled book reads exactly as data/gold has it (the gold set comes from the same
        USFM by another parser, parallel.parse_usfm)."""
        for book in publish.load():
            expected = {vid: row["text"] for vid, row in gold.load(book.info.osis).items()}
            if not expected:
                continue
            with self.subTest(book=book.info.osis):
                self.assertEqual({vid: text for vid, _, _, text in publish.verses(book)}, expected)

    def test_collection(self):
        gospels = [publish.Book(books.BY_OSIS[o], o, o, [o]) for o in ("Matt", "Mark", "Luke", "John")]
        self.assertEqual(publish.collection(gospels), ("Euangelia", "castellio-euangelia"))
        self.assertEqual(publish.collection(gospels[:2])[1], "castellio")

    def test_credit_names_only_the_books_present(self):
        def credit(*codes):
            return publish.transcription_credit([publish.Book(books.BY_OSIS[o], o, o, [o]) for o in codes])

        whole, new = credit("Gen", "Exod", "Matt", "Mark", "Rom"), credit("Matt", "Mark", "Rom")
        self.assertIn("Euangelium ipse", credit("Mark", "Rom"))   # one Gospel
        self.assertIn("Genesis capita 1–35 et Euangelia ipse ēditor", whole)
        self.assertIn("in Genesī atque Euangeliīs", whole)
        self.assertNotIn("Genes", new)                      # the New Testament alone (Nathan, 2026-11-12)
        self.assertTrue(new.startswith("Euangelia ipse ēditor") and "Cētera" in new)
        self.assertNotIn("Euangeli", credit("Gen", "Exod"))
        self.assertIn("Cētera", credit("Gen"))              # Genesis 36–50
        self.assertIn("quem textum Vicifontis", credit("Matt", "Mark", "Luke", "John"))
        self.assertTrue(credit("Rom").startswith("Textus sūmptus est"))
        for codes in (("Gen",), ("Mark",), ("Rom",), ("Matt", "Rom")):
            self.assertIn("Vicifontis", credit(*codes))     # Wikisource credited in every selection


class Html(unittest.TestCase):
    def test_chapter_html_is_well_formed(self):
        chapter = sample().chapters[0]
        markup = site.chapter_html(chapter, lambda n: f"v{n}", "c1", verse_link=False)
        root = ET.fromstring(f"<div>{markup}</div>")              # raises if tags are unbalanced
        self.assertEqual(root.find(".//span[@class='c']").text, "1")
        self.assertEqual(root.find(".//p[@class='argumentum']").text, "Generis Chrīstī ēnumerātiō.")
        poems = root.findall("div[@class='poem']")
        self.assertEqual(len(poems), 2)
        self.assertEqual([d.get("class") for d in poems[1]], ["q1", "b", "q2"])
        # \qt reopened on the next line of the poem, after the stanza break
        self.assertEqual(poems[1][2].find("i").text, "laudem condis.’”")
        self.assertIsNone(root.find(".//*[@id='v1']").text)       # verse 1: an anchor only, under the drop cap
        self.assertEqual(root.find(".//sup[@id='v2']").text, "2")

    def test_links(self):
        chapter = sample().chapters[0]
        markup = site.chapter_html(chapter, str, "c")
        self.assertIn('<a class="v" id="2" href="#2">2</a>Abrahāmus', markup)

    def test_printed_text_templates(self):
        """Castellio's text as printed travels in inert templates: the reading view with the edition's verse ids,
        and each verse's Latin for the parallel view (decision 57; the spelling switch)."""
        printed = publish.parse("\\c 1\n\\p\n\\v 1 Enumeratio generis Iesu,\n\\p\n\\v 2 Abrahamus genuit Isaacum.\n", MATT)
        book = sample()
        reading, verses = site.printed_templates(book, printed.chapters[0], {"Matt.1.1": "749", "Matt.1.2": "749–750"})
        self.assertTrue(reading.startswith('<template id="printed-reading"><p class="printed-banner">Castellio’s text '
                                           'as printed, Basel 1573 · <a href="https://www.digitale-sammlungen.de/en/view/'
                                           'bsb10141277?page=749"'))
        self.assertIn(">see the pages</a>", reading)                      # the chapter runs over two pages
        self.assertNotIn("to-edition", reading)                        # the choice under the title leads back
        self.assertIn('<a class="v" id="2" href="#2">2</a>Abrahamus genuit Isaacum.', reading)
        self.assertIn('<span data-v="1">Enumeratio generis Iesu,</span>', verses)
        titled = publish.parse("\\mt1 EVANGELIVM\n\\mt2 AVTHORE MATTHÆO.\n\\c 1\n\\p\n\\v 1 Enumeratio.\n"
                               "\\c 2\n\\p\n\\v 1 Natus.\n", MATT)
        title = site.printed_templates(book, titled.chapters[0], {}, titled)[2]      # the title as printed
        self.assertIn('<span class="mt1">EVANGELIVM</span><span class="mt2">AVTHORE MATTHÆO.</span></span>', title)
        self.assertIn('<small class="caput">Caput 1</small>', title)
        self.assertIn('class="as-printed run-on"', site.printed_title(titled, titled.chapters[1]))  # run on after the first
        choice = ET.fromstring(site.text_choice(book))                    # well formed, two radio buttons
        self.assertEqual([i.get("value") for i in choice.findall("input")], ["edition", "printed"])
        self.assertEqual([l.text for l in choice.findall("label")], ["Edited text", "As printed, 1573"])
        ref, key, texts, _ = site.printed_reference(book, printed.chapters[0])
        self.assertEqual((ref.key, texts["Matt.1.2"]), ("printed", "Abrahamus genuit Isaacum."))


def open_braces_at_blocks(tex):
    """[line numbers] where a paragraph break or a verse environment begins or ends inside an open {…}."""
    depth, out = 0, []
    for number, line in enumerate(tex.split("\n"), 1):
        if depth and (not line.strip() or line.startswith(("\\begin{verse}", "\\end{verse}"))):
            out.append(number)
        clean = line.replace("\\{", "").replace("\\}", "")
        depth += clean.count("{") - clean.count("}")
    return out


class Latex(unittest.TestCase):
    def test_summary_and_marker_inside_a_line(self):
        out = latex.to_latex(SAMPLE)
        self.assertIn("\\Caput[\\Argumentum{Generis Chrīstī ēnumerātiō.}]\n", out)
        self.assertIn("\\Versus ``Numquam nē lēgistis? \n\n\\indentpattern{01}", out)
        self.assertIn("Jōsē\\-phus", out)

    def test_every_settled_book_converts(self):
        for book in publish.load():
            with self.subTest(book=book.info.osis):
                out = latex.to_latex(latex.usfm_path(book.info).read_text(encoding="utf-8"))
                self.assertEqual(out.count("\\begin{verse}"), out.count("\\end{verse}"))
                self.assertEqual(out.count("\\Caput"), len(book.chapters))
                self.assertEqual(open_braces_at_blocks(out), [])

    def test_quotation_before_a_poem_closes_in_its_paragraph(self):
        """1 Cor 15:54-55: a \\qt closing a prose verse and one opening the poem after it are two \\emph{…}."""
        usfm = ("\\id 1CO\n\\c 1\n\\p\n\\v 1 dīcitur: \\qt “Absorpta mors.”\\qt*\n"
                "\\q1 \\v 2 \\qt “Ubi, ō mors?\\qt*\n\\q2 \\qt Ubi victōria?”\\qt*\n\\m\n\\v 3 Est autem.\n")
        out = latex.to_latex(usfm)
        self.assertIn("\\emph{``Absorpta mors.''}", out)
        self.assertEqual(open_braces_at_blocks(out), [])

    def test_document_reuses_the_preamble(self):
        mark = publish.load(["Mark"])
        document = pdf.document(mark, "Mārcus", "v0")
        self.assertIn("\\documentclass[9pt,a5paper,twoside,openany]{memoir}", document)
        self.assertIn("\\newcommand*\\titleM", document)                 # title.tex inlined
        self.assertNotIn("\\input{", document)
        self.assertNotIn("\\LiberFindendus{", document)
        short = pdf.document(mark, "Mārcus", "v0", loosen={1}, split={1})   # a short last page, loosened, then split
        self.assertIn("\\LiberLaxandus{1}\n\\LiberFindendus{1}\n\\begin{document}", short)
        self.assertIn(r"\href{https://njand.github.io/biblia-castellionis/colophon.html}{\nolinkurl{njand.github.io/biblia-castellionis/colophon.html}}", document)  # the list, linked on its own line
        self.assertEqual(document.count("\\begin{document}"), 1)
        self.assertEqual(pdf.tex_escape("50% & _x_"), "50\\% \\& \\_x\\_")

    def test_apocrypha_pointers_not_in_the_pdf_contents(self):
        # the KJV's Rest of Esther, after Judith: a link on the site and in the EPUB, not in the PDF (2026-12-20)
        selected = publish.load(["Esth", "Jdt"])
        self.assertEqual([pars.title for pars, _ in books.partes(selected)["Jdt"]], ["Reliqua Estēræ"])
        self.assertNotIn("\\ParsApocrypha{", pdf.document(selected, "x", "v0").split("\\begin{document}", 1)[1])

    def test_opening_quote_before_a_verse_number_in_html(self):
        """Lev 4:1 ends "inquit, “": on the site and in the EPUB the mark follows 4:2's number (2026-12-20)."""
        chapter = next(c for c in publish.load(["Lev"])[0].chapters if c.number == 4)
        for link in (True, False):
            page = site.chapter_html(chapter, lambda n: f"v{n}", "c4", link)
            self.assertRegex(page, r'inquit, <(a|sup) class="v"[^>]*>2</\1>“sī quis')
            self.assertNotIn("“ <", page)

    def test_book_latex(self):
        body = "\\Liber[A]{A}\n\n\n\\Caput\n\\Versus ``Ego,'' inquit, ``\n\\Versus quī" + "\n\nx" * 3000
        out = pdf.book_latex(body)
        self.assertIn("inquit, \n\\Versus``quī", out)     # never a line ending in “, nor “ apart from its word (Lev 4:1)
        self.assertIn("a\n\\VersusUsque{3}``b", pdf.book_latex("a``\n\\VersusUsque{3}b"))
        start, stop = out.index("\\FinisPrope"), out.index("\\FinisDesine")
        self.assertTrue(start < stop)
        self.assertAlmostEqual(len(out) - start, pdf.TAIL[0], delta=40)   # loosening about a page from the end ...
        self.assertAlmostEqual(len(out) - stop, pdf.TAIL[1], delta=40)    # ... the last paragraphs left alone
        split = out.index("\\FinisFinde")
        self.assertTrue(start < split < stop)
        self.assertAlmostEqual(len(out) - split, pdf.SPLIT, delta=40)    # verse lines split, if need be, from here
        short = pdf.book_latex("\\Liber[A]{A}\n\n\n\\Caput\n\\Versus x")
        self.assertTrue(short.index("\\Liber") < short.index("\\FinisPrope"))   # after \Liber, in a short book

    def test_engine_prefers_lualatex(self):
        """LuaLaTeX first (font expansion), then Tectonic, then pdfLaTeX; nothing when no TeX is installed."""
        def which(available):
            return lambda name: f"/bin/{name}" if name in available else None
        with mock.patch("shutil.which", which({"lualatex", "tectonic", "pdflatex"})):
            self.assertEqual(pdf.engine("b.tex")[0][0], "/bin/lualatex")
            self.assertEqual(len(pdf.engine("b.tex")), 2)                  # twice: contents and running heads
        with mock.patch("shutil.which", which({"tectonic", "pdflatex"})):
            self.assertEqual(pdf.engine("b.tex")[0][0], "/bin/tectonic")
        with mock.patch("shutil.which", which({"pdflatex"})):
            self.assertEqual(pdf.engine("b.tex")[0][0], "/bin/pdflatex")
        with mock.patch("shutil.which", which(set())):
            self.assertEqual(pdf.engine("b.tex"), [])

    def test_greek_in_gfs_didot_under_unicode_engines(self):
        self.assertIn("\\newfontfamily\\GraecaFont{GFSDidot}", pdf.ADDITIONS)
        self.assertIn("\\renewcommand{\\Graece}[1]{{\\GraecaFont #1}}", pdf.ADDITIONS)
        self.assertEqual(latex.note_to_latex("Græcē ἀγάπη τῷ"), "Græcē \\Graece{ἀγάπη τῷ}")
        self.assertEqual(latex.note_to_latex("Hebraicē הָאָרֹן, ‘arcæ’"), "Hebraicē \\Hebraice{הָאָרֹן}, `arcæ'")
        # the elision mark, which neither font has, set as ’ (Heb 3:16; 2026-12-19)
        self.assertEqual(latex.note_to_latex("ἀλλʼ οὐ"), "\\Graece{ἀλλ’ οὐ}")

    def test_document_closes_each_book_without_a_list_of_pages(self):
        selected = publish.load(["Mark", "Rom"])
        document = pdf.document(selected, "Biblia Sacra", "v0")
        body = document.split("\\begin{document}", 1)[1]
        self.assertEqual(body.count("\\Liber["), 2)
        self.assertEqual(body.count("\\FinisLibri"), 2)             # each book's columns closed
        self.assertNotIn("Fontes", body)                               # no last page of Wikisource links (decision 54)
        self.assertNotIn("revision 165335", body)
        colophon = document.split("\\begin{titlingpage}", 1)[1].split("\\end{titlingpage}", 1)[0]
        self.assertIn(latex.unicode_to_latex("ipse ēditor annō 2019 trānscrīpsit"), colophon)   # the credit, in Latin
        links = r"\\href\{[^}]*\}\{\\nolinkurl\{[^}]*\}\}|\\url\{[^}]*\}"
        names = "SBL Greek New Testament|Society of Biblical Literature|Logos Bible Software"  # the licensor's notice
        self.assertNotRegex(re.sub(names, "", re.sub(links, "", colophon)),       # no English (Nathan, 2026-11-12)
                            r"\b(the|and|of|by|edition|licensed)\b")
        self.assertNotIn("\\Large Biblia Sacra", colophon)            # the title proper not repeated


    def test_print_edition_widens_the_gutter_only_when_asked(self):
        mark = publish.load(["Mark"])
        screen, printed = pdf.document(mark, "Mārcus", "v0"), pdf.document(mark, "Mārcus", "v0", "0.75in")
        self.assertNotIn("the print edition", screen)
        self.assertNotIn("hidelinks", screen)
        self.assertIn("\\setlrmarginsandblock{0.75in}{0.5in}{*}", printed)
        self.assertIn("\\hypersetup{hidelinks}", printed)
        # set after the preamble's own margins, so it wins
        self.assertGreater(printed.index("{0.75in}"), printed.index("\\setlrmarginsandblock{0.5in}{0.6in}{*}"))
        self.assertEqual([pdf.gutter_for(n) for n in (100, 300, 301, 828, 900)],
                         ["0.375in", "0.5in", "0.625in", "0.875in", None])

    def test_sblgnt_credited_with_the_new_testament_only(self):
        self.assertIn("SBL Greek New Testament", publish.credits(publish.load(["Mark"]))["sblgnt"])
        self.assertEqual(publish.credits(publish.load(["Gen"]))["sblgnt"], "")
        colophon = pdf.colophon(publish.load(["Mark"]))
        self.assertIn("CC BY 4.0", colophon)
        self.assertIn("github.com/LogosBible/SBLGNT", colophon)
        self.assertNotIn("SBL Greek", pdf.colophon(publish.load(["Gen"])))


class Ncx(unittest.TestCase):
    def test_a_section_and_its_first_book_share_a_play_order(self):
        # epubcheck RSC-005: navPoints to the same target must have the same playOrder (the v3.0 release failed on it)
        selected = publish.load(["Ruth", "Tob", "Phlm"])
        tree = ET.fromstring(epub.ncx(selected, "uid", "Biblia Sacra"))
        ns = {"n": "http://www.daisy.org/z3986/2005/ncx/"}
        orders = {}
        for point in tree.iter("{http://www.daisy.org/z3986/2005/ncx/}navPoint"):
            src = point.find("n:content", ns).get("src")
            orders.setdefault(src, set()).add(point.get("playOrder"))
        self.assertTrue(all(len(found) == 1 for found in orders.values()), orders)
        self.assertEqual(len({next(iter(found)) for found in orders.values()}), len(orders))   # one target each
        ids = [point.get("id") for point in tree.iter("{http://www.daisy.org/z3986/2005/ncx/}navPoint")]
        self.assertEqual(len(ids), len(set(ids)))


class Build(unittest.TestCase):
    def test_print_edition_kept_apart(self):
        """build/print/ only when asked, and never among the site's downloads."""
        with tempfile.TemporaryDirectory() as folder:
            out = pathlib.Path(folder)
            made = publish.build(["Jude"], out, references=(), formats=("site", "pdf", "print"), compile_pdf=False,
                                 gutter="0.625in")
            tex = next((out / "print").glob("*.tex"))
            self.assertIn("{0.625in}{0.5in}", tex.read_text(encoding="utf-8"))
            self.assertNotIn("hidelinks", (out / "pdf" / tex.name).read_text(encoding="utf-8"))
            self.assertIn("print", made)
            self.assertFalse(any("print" in str(p) for p in (out / "site").rglob("*")))
            self.assertNotIn("print", publish.build(["Jude"], out, references=(), formats=("txt",),
                                                    compile_pdf=False))

    def test_build_mark(self):
        with tempfile.TemporaryDirectory() as folder:
            out = pathlib.Path(folder)
            made = publish.build(["Mark"], out, references=(), version="test", compile_pdf=False)
            self.assertEqual(set(made), {"site", "epub", "pdf", "txt"})
            mark = publish.load(["Mark"])[0]
            verses = publish.verses(mark)
            # TXT/TSV/JSON
            stem = "castellio-marcus"
            edited_txt = (out / "txt" / f"{stem}.txt").read_text(encoding="utf-8")
            self.assertIn("Vicifontis", edited_txt)
            self.assertIn("omnēs macrō notātæ", edited_txt)
            self.assertFalse(list(out.glob("*/*sine-macronibus*")))           # one edition, with macrons
            # Castellio's text as printed (text/orig/): text and data, its own colophon, no front matter
            printed = publish.load_printed([mark])["Mark"]
            printed_txt = (out / "txt" / f"{stem}-printed.txt").read_text(encoding="utf-8")
            self.assertIn("Textus ut excūsus est.", printed_txt)
            self.assertIn("typographōrum etiam errōrēs nōn mūtātī", printed_txt)
            self.assertNotIn("omnēs macrō notātæ", printed_txt)
            self.assertNotIn("Ad lēctōrem", printed_txt)
            self.assertIn(publish.verses(printed)[0][3][:40], printed_txt)
            self.assertEqual(len((out / "txt" / f"{stem}-printed.tsv").read_text(encoding="utf-8").splitlines()),
                             len(publish.verses(printed)) + 1)
            printed_data = json.loads((out / "txt" / f"{stem}-printed.json").read_text(encoding="utf-8"))
            self.assertEqual(printed_data["text"], "printed")
            self.assertEqual(printed_data["books"][0]["verses"][0]["text"], publish.verses(printed)[0][3])
            self.assertEqual(len((out / "txt" / f"{stem}.tsv").read_text(encoding="utf-8").splitlines()),
                             len(verses) + 1)
            data = json.loads((out / "txt" / f"{stem}.json").read_text(encoding="utf-8"))
            self.assertEqual(len(data["books"][0]["verses"]), len(verses))
            # EPUB: mimetype first and stored; every XHTML file well-formed
            with zipfile.ZipFile(out / "epub" / f"{stem}.epub") as z:
                first = z.infolist()[0]
                self.assertEqual((first.filename, first.compress_type), ("mimetype", zipfile.ZIP_STORED))
                for item in z.namelist():
                    if item.endswith((".xhtml", ".opf", ".ncx", ".xml")):
                        ET.fromstring(z.read(item))
            # LaTeX, not compiled
            self.assertTrue((out / "pdf" / f"{stem}.tex").exists())
            # the site: a page per chapter, a verse anchor per verse
            pages = sorted((out / "site" / "marcus").glob("[0-9]*.html"))
            self.assertEqual(len(pages), len(mark.chapters))
            sixteen = (out / "site" / "marcus" / "16.html").read_text(encoding="utf-8")
            self.assertIn('id="20" href="#20"', sixteen)
            self.assertIn('rel="prev" href="15.html"', sixteen)
            self.assertIn("oldid=", (out / "site" / "colophon.html").read_text(encoding="utf-8"))
            # the downloads built with the site are copied and listed (no PDF: the LaTeX was not compiled)
            self.assertTrue((out / "site" / "downloads" / f"{stem}.epub").exists())
            home = (out / "site" / "index.html").read_text(encoding="utf-8")
            self.assertIn(f'href="downloads/{stem}.epub"', home)
            self.assertIn(f'href="downloads/{stem}.txt"', home)
            self.assertIn(f'href="downloads/{stem}-printed.txt"', home)
            self.assertIn("<b>As printed</b>", home)
            self.assertIn('<th scope="row">Euangelium Auctōre Mārcō</th>', home)   # one part: the selection's title
            self.assertNotIn('<th scope="col">PDF</th>', home)
            self.assertIn("index.html#downloads", sixteen)

    def test_testaments_built_apart(self):
        """Books of both testaments: the whole selection, and each testament on its own, offered by name."""
        with tempfile.TemporaryDirectory() as folder:
            out = pathlib.Path(folder)
            publish.build(["Gen", "Jude"], out, references=(), formats=("site", "txt"), compile_pdf=False)
            for stem in ("castellio", "castellio-vetus-foedus", "castellio-novum-foedus"):
                self.assertTrue((out / "txt" / f"{stem}.txt").exists(), stem)
            old = (out / "txt" / "castellio-vetus-foedus.txt").read_text(encoding="utf-8")
            new = (out / "txt" / "castellio-novum-foedus.txt").read_text(encoding="utf-8")
            self.assertIn("GENESIS", old)
            self.assertNotIn("JŪDÆ", old)
            self.assertIn("JŪDÆ", new)
            self.assertNotIn("GENESIS", new)
            # the data and the text as printed: the whole selection only (its book column picks out a section)
            self.assertTrue((out / "txt" / "castellio.tsv").exists())
            self.assertTrue((out / "txt" / "castellio-printed.tsv").exists())
            self.assertEqual(sorted(path.name for path in (out / "txt").glob("castellio-*-foedus*")),
                             ["castellio-novum-foedus.txt", "castellio-vetus-foedus.txt"])
            home = (out / "site" / "index.html").read_text(encoding="utf-8")
            for label, stem in (("Whole Bible", "castellio"), ("Old Testament", "castellio-vetus-foedus"),
                                ("New Testament", "castellio-novum-foedus")):
                self.assertIn(f'<th scope="row">{label}</th>', home)
                self.assertIn(f'href="downloads/{stem}.txt"', home)
            self.assertIn('href="downloads/castellio.json"', home)
            # one testament: no split, no labels
            self.assertEqual(len(publish.parts(publish.load(["Jude"]), "Jūdæ", "castellio-judae")), 1)


if __name__ == "__main__":
    unittest.main()
