"""The front matter (text/FRT.usfm, pipeline/frontmatter.py): edition conditions, markers, rendering."""

import pathlib
import tempfile
import unittest
from types import SimpleNamespace

from pipeline import frontmatter, publish


def book(testament, apocrypha=False):
    return SimpleNamespace(info=SimpleNamespace(testament=testament, apocrypha=apocrypha))


VETUS, NOVUM, APOC = book("vetus"), book("novum"), book("vetus", apocrypha=True)


def text(selected):
    return frontmatter.to_text(frontmatter.load(selected))


class Conditions(unittest.TestCase):
    def test_new_testament_alone(self):
        out = text([NOVUM])
        self.assertIn("Novī Fœderis textum dedit ēditiō Basiliēnsis", out)
        self.assertNotIn("Lipsiēnsis", out)
        self.assertNotIn("cujus ēditiōnem Veteris Fœderis", out)
        self.assertIn("ex Vulgātā addita", out)
        self.assertIn("ā textū Græcō discēdunt. Ubi sōla verba Græca adnotantur, Castelliō aliter vertit, nec ejus "
                      "verba mūtāvī. Cōdicēs antīquiōrēs eōs dīcō", out)
        self.assertNotIn("vōcēs explicantur", out)                        # the coinages: OT only
        self.assertIn("⟦ ⟧", out)

    def test_old_testament_alone(self):
        out = text([VETUS])
        self.assertIn("Veteris Fœderis textum dedit ēditiō Lipsiēnsis", out)
        self.assertNotIn("Basiliēnsis annī 1573", out)
        self.assertNotIn("⟦ ⟧", out)
        self.assertIn("ā textū Hebræō discēdunt. Ubi sōla verba Hebræa adnotantur", out)
        self.assertIn("Paucæ etiam vōcēs explicantur quās ipse fīnxit aut Hebræās retinuit. Versiōnēs antīquās, Græcam", out)
        self.assertNotIn("Cōdicēs antīquiōrēs", out)                    # the NT editions only
        self.assertNotIn("Nōa", out)

    def test_both_and_the_apocrypha(self):
        out = text([VETUS, NOVUM])
        self.assertIn("In utrōque Fœdere vocābula ecclēsiastica", out)
        self.assertIn("Novī Fœderis textum dedit Basiliēnsis", out)       # ēditiō only once, with the Old
        self.assertIn("Hebræō aut Græcō", out)
        self.assertNotIn("Librōs apocryphōs", out)                        # the order's sentence only with the Apocrypha
        self.assertIn("Librōs apocryphōs, quōs Hebræī nōn habent, inter duo Fœdera posuī, eōdem ōrdine quō in versiōne "
                      "Anglicā Jācōbī rēgis jussū factā (1611) leguntur", text([VETUS, APOC, NOVUM]))
        self.assertIn("⸢ ⸣ inclūsī", out)                                 # the Greek additions' brackets: with the Old
        self.assertIn("⸢ ⸣  Longiōra quæ Hebræī nōn habent", out)
        self.assertNotIn("⸢", text([NOVUM]))

    def test_the_apocrypha_alone(self):
        """The Apocrypha's own edition: its marks and notes named, no word left out (2026-12-19,
        data/review/frt-apocrypha-alone.md); the editions with a Testament keep their own wording."""
        out = text([APOC])
        self.assertIn("notās quibus verba ex Græcō aut Vulgātā addita indicāvit", out)
        self.assertIn("ā textū Græcō discēdunt. Ubi sōla verba Græca adnotantur", out)
        for selection in ([VETUS, APOC, NOVUM], [VETUS], [NOVUM]):
            self.assertNotIn("Græcō aut Vulgātā addita", text(selection))
        self.assertIn("ex Septuāgintā interpretibus aut ex Vulgātā addita", text([VETUS, APOC, NOVUM]))

    def test_the_song(self):
        """The sentence on the Song's speakers (Castellio's labels of 1554) only with the Song."""
        song = SimpleNamespace(info=SimpleNamespace(testament="vetus", apocrypha=False, osis="Song"))
        self.assertNotIn("Canticō Canticōrum quis loquātur", text([VETUS, NOVUM]))
        self.assertIn("nōnnumquam mūtāvī. In Canticō Canticōrum quis loquātur", text([VETUS, song]))

    def test_one_edition(self):
        """The macron clauses are in every edition now (the files without macrons were dropped 2026-12-16)."""
        out = text([VETUS, NOVUM])
        self.assertIn("Accēdit quod hīc vōcālēs longæ omnēs notātæ sunt et orthographia ad hodiernam normam "
                      "accommodāta, id quod", out)
        self.assertIn("Orthographiam ad lexicon Fēlīcis Gaffiot accommodāvī, et vōcālēs longās omnēs macrō notāvī", out)


class Markers(unittest.TestCase):
    def load(self, usfm):
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "FRT.usfm"
            path.write_text(usfm, encoding="utf-8")
            return frontmatter.load([NOVUM], path=path)

    def test_unknown_marker_stops(self):
        with self.assertRaises(publish.UsfmError):
            self.load("\\id FRT\n\\p a paragraph marker of the books, not of the front matter\n")
        with self.assertRaises(publish.UsfmError):
            self.load("\\id FRT\n\\ip an \\bd unknown\\bd* character style\n")

    def test_unclosed_condition_stops(self):
        with self.assertRaises(publish.UsfmError):
            self.load("\\id FRT\n\\ip \\znt never closed\n")

    def test_italics_and_rendering(self):
        blocks = self.load("\\id FRT\n\\is1 Notæ\n\\ip a \\it b\\it* c\n\\tr \\tc1 ᵃ \\tc2 d\n")
        self.assertEqual(blocks[1].runs, [("a ", False), ("b", True), (" c", False)])
        self.assertEqual(frontmatter.sections(blocks), [("Notæ", "notae")])
        tex = frontmatter.to_tex(blocks)
        self.assertIn("\\Praefatio{Notæ}", tex)
        self.assertIn("a \\textit{b} c", tex)
        self.assertIn("\\textsuperscript{a}", tex)
        self.assertIn("{@{}l@{\\hspace{1.2em}}X@{}}", tex)          # the signs never wrap (oblīquæ, 2026-11-16)
        self.assertIn('<h2 id="notae">Notæ</h2>', frontmatter.to_html(blocks))

    def test_reading_list_and_marks_kept_together(self):
        blocks = self.load("\\id FRT\n\\ip inter “ ” posuī\n\\is2 Opera\n\\ili A\n\\ili B\n\\ili C\n\\ili D\n")
        tex = frontmatter.to_tex(blocks)
        self.assertIn("inter ``~'' posuī", tex)                            # the marks never part at a line's end
        # no break after the first entry or before the last: no entry alone on a page (2026-12-19)
        self.assertIn("\\LiberLegendus{A}\n\\nopagebreak\\LiberLegendus{B}\n\\LiberLegendus{C}\n"
                      "\\nopagebreak\\LiberLegendus{D}", tex)


class Layout(unittest.TestCase):
    def test_one_title_then_running_sections(self):
        blocks = frontmatter.load([NOVUM])
        tex = frontmatter.to_tex(blocks)
        self.assertTrue(tex.startswith("\\PraefatioInitium{Præfātiō}"))     # a book's title, one contents entry
        self.assertEqual(tex.count("\\Praefatio{"), 6)                      # every section runs on
        self.assertEqual(tex.count("\\clearpage"), 1)                       # only after the last section
        page = frontmatter.to_html(blocks)
        self.assertIn('<h2 id="notae">', page)
        self.assertIn('href="praefatio.html#notae"', frontmatter.contents_html(blocks, "praefatio.html"))


class Reruns(unittest.TestCase):
    def test_tex_runs_until_the_contents_settle(self):
        """The first run's contents are empty and shorter; the roman page numbers settle only on the third run."""
        from unittest import mock
        from pipeline import pdf
        tocs = iter(["", "ii", "iii", "iii", "iii"])
        calls = []

        def fake_run(command, cwd, **_):
            calls.append(command)
            (pathlib.Path(cwd) / "x.toc").write_text(next(tocs), encoding="utf-8")
            (pathlib.Path(cwd) / "x.log").write_text("", encoding="utf-8")
            return SimpleNamespace(returncode=0, stdout="", stderr="")

        with tempfile.TemporaryDirectory() as folder, \
                mock.patch.object(pdf, "engine", lambda name: [["lualatex", name]] * 2), \
                mock.patch.object(pdf, "document", lambda *a: ""), \
                mock.patch.object(pdf.subprocess, "run", fake_run):
            pdf.write([], pathlib.Path(folder), "x", "Biblia Sacra", "")
        self.assertEqual(len(calls), 4)       # "", "ii", "iii", "iii": stops once two runs agree


class Master(unittest.TestCase):
    def test_master_loads_for_every_edition(self):
        for selected in ([VETUS], [NOVUM], [VETUS, NOVUM]):
            blocks = frontmatter.load(selected)
            self.assertEqual([title for title, _ in frontmatter.sections(blocks)][0], "Ad lēctōrem")
            self.assertTrue(any(b.kind == "ipr" for b in blocks))


if __name__ == "__main__":
    unittest.main()
