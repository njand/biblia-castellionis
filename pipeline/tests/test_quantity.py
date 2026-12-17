import unittest

from pipeline import quantity


def found(text, extra=""):
    rows = [{"id": "Gen.1.1", "text": text}]
    vocab = quantity.vocabulary(rows) | set(extra.split())
    return [(w, why.split(":")[0]) for _, w, why, _ in quantity.candidates(rows, quantity.fourth_stems(rows), vocab)]


class Hoc(unittest.TestCase):
    def test_ablative_noun_after(self):
        self.assertEqual(found("ab hoc diē", "diem"), [("hoc", "hoc beside an ablative")])
        self.assertEqual(found("Hoc audītō abiit", "audītus"), [("Hoc", "hoc beside an ablative")])

    def test_verbs_and_adverbs_after_are_not_ablatives(self):
        self.assertEqual(found("Hoc dīcō vōbīs", "dīcunt"), [])
        self.assertEqual(found("hoc scītō", "scītōte scītīs"), [])
        self.assertEqual(found("Hoc certō scītōte", "certum"), [])
        self.assertEqual(found("hoc facere", "faceris"), [])

    def test_i_stem_neuter_is_not_ablative(self):
        self.assertEqual(found("hoc omne malum", "omnis omnia"), [])

    def test_cum_alone_is_not_enough(self):
        self.assertEqual(found("cum hoc fēcisset"), [])

    def test_long_hoc_as_subject(self):
        self.assertEqual(found("hōc est corpus"), [("hōc", "hōc as accusative or nominative")])
        self.assertEqual(found("ad hōc tempus"), [("hōc", "hōc as accusative or nominative")])


class Tense(unittest.TestCase):
    def test_present_among_perfects(self):
        self.assertEqual(found("victus fugit, et multī cecidērunt"), [("fugit", "present fugit among perfects")])

    def test_perfect_among_presents(self):
        self.assertEqual(found("vēnit, et dīcunt eum"), [("vēnit", "perfect vēnit among presents")])

    def test_imperfects_are_not_presents(self):
        self.assertEqual(found("vēnit, et dīcēbant eum"), [])


class Fourth(unittest.TestCase):
    def test_accusative_plural_beside(self):
        self.assertEqual(found("frūctūs terræ; frūctus suōs comedent"), [("frūctus", "frūctus with an accusative plural beside it")])

    def test_names_and_genitives_are_left(self):
        self.assertEqual(found("Jēsūs vēnit; adventūs ejus; adventus Fīliī"), [])


def reasons(text, extra=""):
    return [why.split(":")[0] for _, why in found(text, extra)]


class Tense1pl(unittest.TestCase):
    def test_first_person_and_comedit(self):
        self.assertEqual(found("surrēxit, et comedit"), [("comedit", "present comedit among perfects")])
        self.assertEqual(found("vēnimus, et dīcunt"), [("vēnimus", "perfect vēnimus among presents")])

    def test_edit_is_left(self):
        self.assertEqual(found("terra ēdit, et dīcunt"), [])


class MorePairs(unittest.TestCase):
    def test_hic(self):
        self.assertEqual(reasons("Hic ego Daniēl animadvertī"), ["hic before a pronoun subject"])
        self.assertEqual(reasons("surrēxit, nōn est hic; ecce locus"), ["hic beside a verb of being here"])
        self.assertEqual(reasons("bisulcus nōn est; hic vōbīs immundus estō"), [])
        self.assertEqual(reasons("Hīc homō dīxit"), ["hīc before homō"])

    def test_occido(self):
        self.assertEqual(reasons("nēve sōl occīdat īrātīs vōbīs"), ["occīdat (kills) beside the sun or moon"])
        self.assertEqual(reasons("rēgemque occidisse"), ["occidisse (falls, sets) with no sun or moon"])
        self.assertEqual(reasons("antequam sōl occidat"), [])
        self.assertEqual(reasons("occidentem versus"), [])

    def test_caedo(self):
        self.assertEqual(reasons("hostium suōrum terga cecidit"), ["cecidit (fell) after an accusative"])
        self.assertEqual(reasons("sī cecīderō, resurgam"), ["cecīderō (struck) with no object before it"])
        self.assertEqual(reasons("eōs cecīdit"), [])
        self.assertEqual(reasons("aliud in spīnās cecidit; multī cecidērunt"), [])
        self.assertEqual(reasons("Isrāēlītārum cecidisse"), [])

    def test_jacere(self):
        self.assertEqual(reasons("mundum in malō jacere"), ["jacere (throw) with no object before it"])
        self.assertEqual(reasons("fundāmenta jacere"), [])

    def test_solum(self):
        self.assertEqual(reasons("omne terræ sōlum operīrent"), ["sōlum (only) after a genitive or preposition"])
        self.assertEqual(reasons("nōn sōlum hoc, sed"), [])
        self.assertEqual(reasons("nōn solum mihi"), ["solum (ground) as only"])

    def test_latus_malum_liber(self):
        self.assertEqual(reasons("sūrsum lātus est"), [])
        self.assertEqual(reasons("ad lātus ejus"), ["lātus (carried, wide) with no esse"])
        self.assertEqual(reasons("decem cubitōs latus"), ["latus (side) beside a measure"])
        self.assertEqual(reasons("Aurea mala in cælātūrīs"), ["mala (evil) beside a fruit or tree word"])
        self.assertEqual(reasons("māla pūnica"), [])
        self.assertEqual(reasons("sī liber fierī potes"), ["liber (book) beside esse or servus"])


if __name__ == "__main__":
    unittest.main()
