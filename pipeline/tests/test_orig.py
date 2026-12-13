"""Castellio's text as printed: each settled word against its 1573 OCR word, from forms in Matthew 14–28."""

import unittest

from pipeline import align, orig


class Choose(unittest.TestCase):
    def test_ocr_keeps_u_v_i_j_and_puts_long_s_back(self):
        self.assertEqual(orig.choose("revīxisset", "reuixiffet"), ("reuixisset", "ocr"))
        self.assertEqual(orig.choose("Jōhannem", "Iohannem"), ("Iohannem", "ocr"))
        self.assertEqual(orig.choose("ut", "vt"), ("vt", "ocr"))

    def test_accents_kept(self):
        # decision 67: 1573's grave and circumflex stay; an acute is the OCR's nasal bar, not an accent
        self.assertEqual(orig.choose("quod", "quòd"), ("quòd", "ocr"))
        self.assertEqual(orig.choose("ā", "à"), ("à", "ocr"))
        self.assertEqual(orig.choose("hīc", "hîc"), ("hîc", "ocr"))
        self.assertEqual(orig.tidy("verá"), "vera")

    def test_rule_spellings_are_printed(self):
        self.assertEqual(orig.choose("quidquid", "quicquid"), ("quicquid", "rule"))
        self.assertEqual(orig.choose("iīs", "eis"), ("eis", "rule"))

    def test_que_abbreviation_misread(self):
        self.assertEqual(orig.choose("duōbusque", "duobusąs"), ("duobusque", "ocr"))
        self.assertEqual(orig.choose("Atque", "atqs")[0], "atque")

    def test_printer_variants(self):
        self.assertEqual(orig.choose("mīlia", "millia"), ("millia", "variant"))
        self.assertEqual(orig.choose("litterīs", "literis"), ("literis", "variant"))
        self.assertEqual(orig.choose("monumentō", "monimento"), ("monimento", "variant"))
        self.assertEqual(orig.choose("dēgluttītis", "deglutitis"), ("deglutitis", "variant"))
        self.assertEqual(orig.choose("nummīs", "numis"), ("numis", "variant"))

    def test_e_against_settled_ae_is_e_caudata(self):
        self.assertEqual(orig.choose("quærentēs", "querentes"), ("quærentes", "ę"))

    def test_nasal_bar(self):
        self.assertEqual(orig.choose("animam", "animá"), ("animam", "nasal"))
        self.assertEqual(orig.choose("Cumque", "Cúque"), ("Cumque", "nasal"))
        self.assertEqual(orig.choose("monte", "mote"), ("monte", "nasal"))

    def test_misread_m(self):
        self.assertEqual(orig.choose("autem", "autein"), ("autem", "misread"))

    def test_1738_ligatures_written_out_and_stray_capitals(self):
        self.assertEqual(orig.choose("cælum", "caelum"), ("cælum", "ocr"))
        self.assertEqual(orig.choose("offūsum", "ofFufum"), ("offusum", "ocr"))

    def test_more_printer_spellings(self):
        self.assertEqual(orig.choose("arcessītum", "accersitum"), ("accersitum", "variant"))
        self.assertEqual(orig.choose("audierint", "audiuerint"), ("audiuerint", "variant"))
        self.assertEqual(orig.choose("tetrarchē", "tetrarcha"), ("tetrarcha", "variant"))

    def test_no_ocr_word(self):
        self.assertEqual(orig.choose("ūxōrem", None), ("vxorem", "none"))


class FollowThePage(unittest.TestCase):
    """Decision 58: the printed text follows the page, not a majority."""

    def test_lexicon_only_where_the_print_has_one_spelling(self):
        known = orig.Lexicon()
        known["iīs"].update({"eis": 452, "ijs": 53})
        known["condiciō"].update({"conditio": 4, "condicio": 1})
        chapter = orig.Chapter(1, words=[orig.Word("Acts.1.1", "iīs", None, "iis", "none"),
                                         orig.Word("Acts.1.1", "condiciō", None, "condicio", "none")])
        orig.from_lexicon([chapter], known)
        self.assertEqual([(w.form, w.kind) for w in chapter.words], [("iis", "doubt"), ("conditio", "lexicon")])

    def test_e_caudata_only_where_the_ocr_reads_ae_in_the_stem(self):
        known = orig.Lexicon()
        known.literal_ae.update({"prae": 573, "saec": 0})
        known.e_taken.update({"prae": 33, "saec": 31})
        chapter = orig.Chapter(1, words=[orig.Word("Matt.26.32", "præcēdam", "precedam", "præcedam", "ę"),
                                         orig.Word("Eph.2.7", "sæculīs", "seculis", "sæculis", "ę")])
        orig.check_e_caudata([chapter], known)
        self.assertEqual([w.form for w in chapter.words], ["præcedam", "seculis"])

    def test_joined_words(self):
        words = [orig.Word("Matt.26.53", "plūs", None, "plusquam", "read"),
                 orig.Word("Matt.26.53", "quam", None, orig.JOINED, "read"),
                 orig.Word("Matt.26.53", "duodecim", None, "duodecim", "ocr")]
        self.assertEqual(orig.verse_text(words), "plusquam duodecim")


class Printerize(unittest.TestCase):
    def test_conventions(self):
        self.assertEqual(orig.printerize("ūxōrem"), "vxorem")
        self.assertEqual(orig.printerize("revīxisset"), "reuixisset")
        self.assertEqual(orig.printerize("Jūdæa"), "Iudæa")
        self.assertEqual(orig.printerize("Unde"), "Vnde")


class Ligatures(unittest.TestCase):
    def test_mixed_stems_take_oe(self):
        known = {"cælum": {"cælum": 24, "cœlum": 17}, "cēpit": {"cæpit": 3}, "coepit": {"cœpit": 40}}
        stems = orig.ligature_stems(known)
        chapter = orig.Chapter(1, words=[orig.Word("Matt.1.1", "cælum", "cælum", "cælum", "ocr"),
                                         orig.Word("Matt.1.1", "cēpit", "cæpit", "cæpit", "variant")])
        orig.fix_ligatures([chapter], stems)
        self.assertEqual([w.form for w in chapter.words], ["cœlum", "cæpit"])


class Build(unittest.TestCase):
    def test_punctuation_and_marginal_reference(self):
        rows = [("Matt.26.31", "Tum Jēsūs: “Vōs omnēs,” inquit iīs, “mē dēserētis hāc nocte. Scrīptum est enim: "
                               "Percutiam pāstōrem, et dispergentur ovēs gregis.")]
        witness = align.Witness("31 Tum Iefus: Vos omnes, inquit eis, me deferetis hac nocte. Scriptum eft enim: "
                                "Percutiam paftorem & 106. 16. 30 difpergentur oues gregis.", anchors=True)
        chapter = orig.build_chapter(witness, rows, 26)
        self.assertEqual(orig.verse_text(chapter.words),
                         "Tum Iesus: Vos omnes, inquit eis, me deseretis hac nocte. Scriptum est enim: "
                         "Percutiam pastorem et dispergentur oues gregis.")


if __name__ == "__main__":
    unittest.main()


class OldTestament(unittest.TestCase):
    """1738: i read for l is the OCR's, not a spelling; the print's paragraphs, from its indents (Gen 44:3, 44:13)."""

    def test_i_for_l_is_not_a_variant(self):
        self.assertEqual(orig.choose("Ille", "JJle")[1], "misread")
        self.assertEqual(orig.choose("illa", "iila")[1], "misread")
        self.assertEqual(orig.choose("exīstis", "exiistis"), ("exiistis", "variant"))

    def test_paragraphs_at_a_verse_and_inside_one(self):
        from pipeline import books
        words = [orig.Word("Gen.44.1", b, b, b, "ocr") for b in "Deinde postquam liberaliter".split()]
        words += [orig.Word("Gen.44.2", b, b, b, "ocr") for b in "tum autem quod ille fecit".split()]
        words += [orig.Word("Gen.44.3", b, b, b, "ocr") for b in "Mane diluculo".split()]
        words[4].after = "."
        chapter = orig.Chapter(44, words=words, breaks={5: (107, 13, 50), 8: (107, 14, 46)})
        text = orig.usfm(books.select(["Gen"])[0], {44: chapter}, ["\\id GEN"])
        self.assertEqual(text, "\\id GEN\n\n\\c 44\n\\p\n\\v 1 Deinde postquam liberaliter\n"
                               "\\v 2 tum autem.\n\\p\nquod ille fecit\n\\p\n\\v 3 Mane diluculo\n")

    def test_paragraph_rows_add_and_remove(self):
        words = [orig.Word("Exod.12.17", b, b, b, "ocr") for b in "Pānēs autem".split()]
        chapter = orig.Chapter(12, words=words, breaks={1: (126, 5, 50)})
        orig.apply_paragraph_rows(chapter, {("Exod.12.17", "Pānēs"): (True, ""), ("Exod.12.17", "autem"): (False, "")})
        self.assertEqual(chapter.breaks, {0: None})

    def test_1738_prints_capital_ae_untied(self):
        words = [orig.Word("Exod.1.5", "Ægyptō", "Aegypto", "Ægypto", "ocr"),
                 orig.Word("Exod.1.5", "incolæ", "incolae", "incolæ", "ocr"),
                 orig.Word("Exod.2.19", "Ægyptiō", None, "Aegytio", "read"),
                 orig.Word("Exod.1.1", "ÆGYPTUM", "AEGYPTVM", "ÆGYPTVM", "ocr")]
        orig.untie_capitals([orig.Chapter(1, words=words)])
        self.assertEqual([w.form for w in words], ["Aegypto", "incolæ", "Aegytio", "ÆGYPTVM"])


class Indents(unittest.TestCase):
    """archive.indents on a made-up column: an indent after a stop is a paragraph, past a number in the left margin
    whose box runs on to the word (1738 Gen 44:3); a hyphenated word's second half is not one."""

    def test_column(self):
        from pipeline import archive, mdz
        lines = [(75, "alpha beta gamma delta."), (75, "epsilon zeta eta theta"), (75, "iota kappa lambda."),
                 (40, "3 Kappa lambda mu nu"), (75, "xi omicron pi rho sig-"), (125, "ma tau upsilon phi"),
                 (75, "chi psi omega alpha"), (75, "beta gamma delta eps"), (75, "zeta eta theta iota")]
        words = []
        for n, (x, text) in enumerate(lines, 1):
            parts, y = text.split(), 100 + 50 * n
            width = (760 - x) // len(parts)
            for k, t in enumerate(parts):
                x0 = x + k * width
                if t == "3":
                    words.append(mdz.Word(0, t, (40, y, 125, y + 40), 0, n))   # the number's box runs on to the word
                    continue
                words.append(mdz.Word(0, t, (max(x0, 125) if parts[0] == "3" else x0, y, x0 + width - 10, y + 40), 0, n))
        archive._PAGES["test"] = [(0, words, (1600, 2700))]
        try:
            found = archive.indents("test")
        finally:
            del archive._PAGES["test"]
        self.assertEqual([(place, word) for place, (_, word) in found.items()], [((0, 4), "Kappa")])

    def test_1738_cc_read_for_oe(self):
        words = [orig.Word("Gen.37.18", "cœpērunt", "cceperunt", "cceperunt", "lexicon"),
                 orig.Word("Gen.37.18", "accēdere", "accedere", "accedere", "ocr")]
        orig.cc_for_oe([orig.Chapter(37, words=words)])
        self.assertEqual([w.form for w in words], ["cœperunt", "accedere"])

    def test_1738_lexicon_ae_tied(self):
        words = [orig.Word("Exod.7.7", "ætātis", None, "aetatis", "lexicon"),
                 orig.Word("Gen.1.2", "āerem", None, "aerem", "lexicon")]
        orig.retie([orig.Chapter(7, words=words)])
        self.assertEqual([w.form for w in words], ["ætatis", "aerem"])

    def test_no_paragraph_inside_a_hyphenated_word(self):
        rows = [(284, 1, 73, "\\c 18"), (284, 1, 76, "#1 QVum autem vniuersa Israeli-"),
                (284, 1, 77, "tarum multitudo Siluntem"), (284, 1, 80, "% catchword"), (284, 1, 81, "Tum Iosua")]
        indented = {(284, 76): (40, "QVum"), (284, 77): (60, "tarum"), (284, 81): (40, "Tum")}
        self.assertEqual(orig.paragraph_starts(rows, indented), {(284, 76), (284, 81)})

    def test_printed_from_read_lines(self):
        self.assertEqual(orig.printed_from_read_lines("quæ tibi præcepi , cunctaq; & arcam ( quam vides )"),
                         "quæ tibi præcepi, cunctaque et arcam (quam vides)")
        self.assertEqual(orig.printed_from_read_lines("essem.Quare nati,siue"), "essem. Quare nati, siue")

    def test_anchor_across_a_leaf_mark(self):
        # 2 Sam 19:26: 1738 breaks "a-|pud" across leaves 378/379, and the draft's anchor has no mark
        usfm = "\\v 26 Cui ille: domine rex, ille me ⁅379⁆ apud te calumniatus est."
        edit = {"op": "split", "at": "2Sam.19.26", "anchor": "ille me apud", "status": "applied", "note": ""}
        self.assertEqual(orig.marked_anchor(edit, usfm)["anchor"], "ille me ⁅379⁆ apud")
        self.assertEqual(orig.marked_anchor({**edit, "anchor": "domine rex"}, usfm)["anchor"], "domine rex")
        self.assertEqual(orig.marked_anchor({**edit, "op": "merge", "anchor": ""}, usfm)["anchor"], "")

    def test_opening_word_beside_a_drop_capital(self):
        self.assertEqual([orig.opening_word(w) for w in ("AVditionem", "AD", "Tvm", "CVm", "DEstinaui", "PRINCIPIO", "Igitur", "ODeus", "OMnis")],
                         ["Auditionem", "Ad", "Tum", "Cum", "Destinaui", "PRINCIPIO", "Igitur", "O Deus", "Omnis"])


class ParagraphRowsInsideAVerse(unittest.TestCase):
    """A ¶- row naming a later word of a verse takes away the paragraph begun before it inside the verse (1738 Lev
    12:1: the drop capital's second line, indented beside the H, not a paragraph); a word that matches no paragraph
    there stops the build."""

    def setUp(self):
        from unittest import mock
        from pipeline import books, gold
        self.book = books.select(["Lev"])[0]
        self.patches = [mock.patch.object(gold, "load", return_value={"Lev.12.1": {"text": "Hæc item Mōsī: “Hæc Isrāēlītīs expōnitō."}})]
        for p in self.patches:
            p.start()
        self.text = "\\c 12\n\\p\n\\v 1 Haec item Mosi:\n\\p\nhæc Israelitis exponito.\n\\v 2 Mulier\n"

    def tearDown(self):
        for p in self.patches:
            p.stop()

    def rows(self, word):
        from unittest import mock
        return mock.patch.object(orig, "paragraph_rows", return_value={("Lev.12.1", word): (False, "")})

    def test_taken_away(self):
        with self.rows("Hæc#2"):
            self.assertEqual(orig.verse_paragraph_rows(self.text, self.book, range(12, 13)),
                             "\\c 12\n\\p\n\\v 1 Haec item Mosi: hæc Israelitis exponito.\n\\v 2 Mulier\n")

    def test_no_such_paragraph(self):
        with self.rows("Mōsī"), self.assertRaises(SystemExit):
            orig.verse_paragraph_rows(self.text, self.book, range(12, 13))

    def test_first_word_in_the_printed_spelling(self):
        # 1 Sam 2:31: the row names the word as printed (Scito, here Haec), the settled text has Scītō (Hæc)
        with self.rows("Haec"):
            self.assertEqual(orig.verse_paragraph_rows(self.text, self.book, range(12, 13)),
                             "\\c 12\n\\v 1 Haec item Mosi:\n\\p\nhæc Israelitis exponito.\n\\v 2 Mulier\n")

    def test_begun_before_a_later_word(self):
        # 1 Sam 9:27 *Quumque surrexisset*: an indent inside the KJV's verse, before a later word of it
        from unittest import mock
        with mock.patch.object(orig, "paragraph_rows", return_value={("Lev.12.1", "Israēlītīs#1"): (True, "")}):
            self.assertEqual(orig.verse_paragraph_rows(self.text, self.book, range(12, 13)),
                             "\\c 12\n\\p\n\\v 1 Haec item Mosi:\n\\p\nhæc\n\\p\nIsraelitis exponito.\n\\v 2 Mulier\n")
        with mock.patch.object(orig, "paragraph_rows", return_value={("Lev.12.1", "item#1"): (True, "")}):
            self.assertEqual(orig.verse_paragraph_rows(self.text, self.book, range(12, 13)),
                             "\\c 12\n\\p\n\\v 1 Haec\n\\p\nitem Mosi:\n\\p\nhæc Israelitis exponito.\n\\v 2 Mulier\n")
