"""The final audit's checks (pipeline/audit.py): tokens, the edited-against-printed trace, quotation marks."""

import unittest
from collections import defaultdict

from pipeline import audit


class Tokens(unittest.TestCase):
    def test_soft_hyphen_joins_and_notes_drop(self):
        usfm = "\\id MRK\n\\c 1\n\\p\n\\v 13 diēs quadrā­gintā\\f + \\fr 1:13 \\ft Græcē x.\\f* temptātus"
        self.assertEqual([w for _, w in audit.tokens(usfm, "Mark")], ["diēs", "quadrāgintā", "temptātus"])

    def test_speaker_lines_are_not_words(self):
        usfm = "\\c 1\n\\sp Amīca\n\\q1\n\\v 2 Ōsculētur mē"
        self.assertEqual([w for _, w in audit.tokens(usfm, "Song")], ["Ōsculētur", "mē"])


class Canon(unittest.TestCase):
    def test_marks_and_homograph_tags_fold(self):
        self.assertEqual(audit.canon("cum#1"), audit.canon("cùm"))
        self.assertEqual(audit.canon("ēmendātiōnis"), audit.canon("emendationis"))
        self.assertEqual(audit.canon("Initium"), audit.canon("INITIVM"))


class Names(unittest.TestCase):
    def test_name_change(self):
        self.assertTrue(audit.is_name_change("Madæus", "Madais"))
        self.assertFalse(audit.is_name_change("vincīre", "vincere"))
        self.assertFalse(audit.is_name_change("Deī", ""))


def quotes(rows):
    found, stack, prev, last = defaultdict(list), [], None, None
    for vid, text, marks, layout in rows:
        chapter = audit.chapter_of(vid)
        row = {"id": vid, "text": text, "marks": marks, "layout": layout}
        audit.check_quotes(row, chapter, stack, found, prev if chapter != last else None)
        prev, last = vid, chapter
    return [item for items in found.values() for item in items], stack


class Quotes(unittest.TestCase):
    def test_new_paragraph_reopens(self):
        found, stack = quotes([("Mark.2.19", "ille: “Num possunt?", "p", ""),
                               ("Mark.2.21", "“Nēmō assuit.”", "p", "")])
        self.assertEqual((found, stack), ([], []))

    def test_poetry_line_reopens_and_third_level_opens(self):
        found, stack = quotes([("Mark.12.35", "dīxit: “Quī fit?", "p", ""),
                               ("Mark.12.36", "dīxerit: “‘Ait Dominus, “sedē”’?", "",
                                "dīxerit: \\q1 \\qt “‘Ait Dominus,\\qt* \\q2 \\qt “sedē”’?\\qt*"),
                               ("Mark.12.37", "unde fit?”", "", "")])
        self.assertEqual((found, stack), ([], []))

    def test_speech_runs_into_next_chapter(self):
        found, _ = quotes([("Matt.5.48", "“Estōte perfectī.", "p", ""), ("Matt.6.1", "“Cavēte.”", "p", "")])
        self.assertEqual(found, [])

    def test_unclosed_speech_reported(self):
        found, _ = quotes([("Gen.9.27", "“Japhētum amplificet Deus.", "", ""), ("Gen.9.28", "Vīxit Nōa.", "", ""),
                           ("Gen.10.1", "Sequitur dē prōgeniē.", "p", "")])
        self.assertEqual(found, [("Gen.9.28", "quote", "“ still open at the chapter's end")])


class VerseTexts(unittest.TestCase):
    def test_paragraph_marker_moves_onto_its_verse(self):
        usfm = "\\c 5\n\\p\n\\v 1 Vēnērunt,\n\\v 2 eīque\n\\p\n\\v 3 in"
        out = audit.verse_texts(usfm, "Mark")
        self.assertEqual(out, {"Mark.5.1": "\\p Vēnērunt,", "Mark.5.2": "eīque", "Mark.5.3": "\\p in"})
        self.assertEqual(audit.verse_texts(usfm, "Mark", paragraphs=False)["Mark.5.3"], "in")


class Edits(unittest.TestCase):
    def test_minimal_and_unique(self):
        self.assertEqual(audit.edits("\\v 3 et et dīxit: et et.", "\\v 3 et et dīxit, et et."), [("dīxit:", "dīxit,")])

    def test_a_marker_moves_with_a_word(self):
        self.assertEqual(audit.edits("\\p \\v 19 eī: sed", "\\v 19 eī; sed"), [("\\p \\v 19 eī:", "\\v 19 eī;")])  # touching: one
        self.assertEqual(audit.edits("\\v 3 in illō", "\\p \\v 3 in illō"), [("\\v 3", "\\p \\v 3")])

    def test_repeated_word_grows_until_unique(self):
        got = audit.edits("\\v 2 et dīxit et vēnit et", "\\v 2 et dīxit, et vēnit et")
        self.assertEqual(len(got), 1)
        old, new = got[0]
        self.assertIn("dīxit", old)
        self.assertEqual(new, old.replace("dīxit", "dīxit,"))


if __name__ == "__main__":
    unittest.main()
