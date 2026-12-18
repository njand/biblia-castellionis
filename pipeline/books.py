"""The books of Castellio's Bible: identifiers and names used by each source.

ids follow OSIS (`Matt.14.3`); `usfm` is the code used by the USFM parallel texts. `ws` is the subpage of
la.wikisource's *Biblia Sacra interprete Sebastiano Castellione* (None where none exists yet, as of 2026-11).
`wp` is the 2019 WordPress site's slug. `slug` is the file name this repo uses in TXT/ and for the website's folders.
Castellio follows the Vulgate's naming, Regum I–IV for 1–2 Samuel and 1–2 Kings (and Wikisource's pages keep it);
the edition names them as the Nova Vulgata does, in Castellio's form: Samuēlis Liber Prior, short Samuēlis I
(Nathan, 2026-11-20)."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Book:
    osis: str
    usfm: str
    slug: str
    ws: str | None
    testament: str           # "vetus" or "novum"
    wp: str | None = None
    apocrypha: bool = False
    web: str | None = None   # the website's folder, where it differs from the slug's (which names the TXT/ files)

    @property
    def section(self):
        """The part of the Bible the book stands in: "vetus", "apocrypha" or "novum" (decision 55: the Apocrypha in a
        section of their own between the Testaments, though their base edition and numbering stay the Old Testament's)."""
        return "apocrypha" if self.apocrypha else self.testament


def _ot(osis, usfm, slug, ws, wp=None, web=None):
    return Book(osis, usfm, slug, ws, "vetus", wp, web=web)


def _ap(osis, usfm, slug, ws):
    return Book(osis, usfm, slug, ws, "vetus", apocrypha=True)


def _nt(osis, usfm, slug, ws, wp=None):
    return Book(osis, usfm, slug, ws, "novum", wp)


BOOKS = [
    _ot("Gen", "GEN", "genesis", "Genesis", "genesis"),
    _ot("Exod", "EXO", "exodus", "Exodus"),
    _ot("Lev", "LEV", "leviticus", "Leviticus"),
    _ot("Num", "NUM", "numeri", "Numeri"),
    _ot("Deut", "DEU", "deuteronomium", "Deuteronomium"),
    _ot("Josh", "JOS", "josua", "Josua"),
    _ot("Judg", "JDG", "judices", "Judices"),
    _ot("Ruth", "RUT", "rutha", "Rutha"),
    _ot("1Sam", "1SA", "regum liber 1", "Regum liber I", web="samuelis-i"),     # the title Samuēlis I (Nathan, 2026-11-21)
    _ot("2Sam", "2SA", "regum liber 2", None, web="samuelis-ii"),
    _ot("1Kgs", "1KI", "regum liber 3", None, web="regum-i"),          # the Nova Vulgata's Regum I (Nathan, 2026-11-21)
    _ot("2Kgs", "2KI", "regum liber 4", None, web="regum-ii"),
    _ot("1Chr", "1CH", "paralipomenon liber 1", "Paralipomenon liber I", web="paralipomenon-i"),
    _ot("2Chr", "2CH", "paralipomenon liber 2", None, web="paralipomenon-ii"),
    _ot("Ezra", "EZR", "esdras", None),
    _ot("Neh", "NEH", "nehemias", None),
    _ot("Esth", "EST", "estera", "Estera"),
    _ot("Job", "JOB", "jobus", "Jobus"),
    _ot("Ps", "PSA", "psalterium", "Psalterium", web="psalmi"),   # the edition calls the book Psalmī
    _ot("Prov", "PRO", "proverbia", None),
    _ot("Eccl", "ECC", "ecclesiastes", "Ecclesiastes"),
    _ot("Song", "SNG", "canticum canticorum", "Canticum canticorum"),
    _ot("Isa", "ISA", "esaias", "Esaias"),
    _ot("Jer", "JER", "jeremias", "Jeremias"),
    _ot("Lam", "LAM", "jeremiae lamentationes", "Jeremiae lamentationes"),
    _ot("Ezek", "EZK", "ezechiel", None),
    _ot("Dan", "DAN", "daniel", None),
    _ot("Hos", "HOS", "osea", "Osea"),
    _ot("Joel", "JOL", "joel", "Joel"),
    _ot("Amos", "AMO", "amos", None),
    _ot("Obad", "OBA", "abdias", "Abdias"),
    _ot("Jonah", "JON", "jonas", "Jonas"),
    _ot("Mic", "MIC", "michaeas", None),
    _ot("Nah", "NAM", "nahumus", "Nahumus"),
    _ot("Hab", "HAB", "habacucus", "Habacucus"),
    _ot("Zeph", "ZEP", "sophonias", "Sophonias"),
    _ot("Hag", "HAG", "haggaeus", "Haggaeus"),
    _ot("Zech", "ZEC", "zacharias", None),
    _ot("Mal", "MAL", "malachias", "Malachias"),
    # The Apocrypha in the King James Version's order (Nathan, 2026-12-18; data/review/apocrypha-order-and-additions.md),
    # not Castellio's: he set 3 Esdras after Nehemiah, the Letter of Jeremiah before Baruch and 4 Esdras after Malachi.
    _ap("1Esd", "1ES", "esdrae liber 3", None),   # Castellio's Esdrae Liber III (the Greek 1 Esdras, the KJV's 1 Esdras)
    _ap("2Esd", "2ES", "esdrae liber 4", None),   # Castellio's Esdrae Liber IV (the Latin 4 Esdras, the KJV's 2 Esdras); in
                                               # scope (Nathan, 2026-12-14, decision 116)
    _ap("Tob", "TOB", "tobias", "Tobias"),
    _ap("Jdt", "JDT", "juditha", "Juditha"),
    _ap("Wis", "WIS", "sapientia", "Sapientia"),
    _ap("Sir", "SIR", "ecclesiasticus", None),
    _ap("Bar", "BAR", "baruchus", None),
    _ap("EpJer", "LJE", "jeremiae epistola", None),   # 1738 prints it as a book of its own (Nathan, 2026-12-13); the Vulgate
                                                   # and the KJV make it Baruch 6, hence after Baruch
    _ap("Sus", "SUS", "susanna", None),   # 1738 prints Susanna and Bel as Daniel 13-14; books of their own here, as the
    _ap("Bel", "BEL", "belus et draco", None),   # KJV's Apocrypha (Nathan, 2026-12-14)
    _ap("1Macc", "1MA", "machabaeorum liber 1", None),
    _ap("2Macc", "2MA", "machabaeorum liber 2", None),
    _nt("Matt", "MAT", "matthaeus", "Evangelium auctore Matthaeo", "matthaeus"),
    _nt("Mark", "MRK", "marcus", "Evangelium auctore Marco", "marcus"),
    _nt("Luke", "LUK", "lucas", "Evangelium auctore Luca", "lucas"),
    _nt("John", "JHN", "johannes", "Evangelium auctore Joanne", "johannes"),
    _nt("Acts", "ACT", "acta", "Acta apostolorum"),
    _nt("Rom", "ROM", "ad romanos", "Pauli epistola ad Romanos"),
    _nt("1Cor", "1CO", "ad corinthios i", "Pauli epistola I ad Corinthios"),
    _nt("2Cor", "2CO", "ad corinthios ii", "Pauli epistola II ad Corinthios"),
    _nt("Gal", "GAL", "ad galatas", "Pauli epistola ad Galatas"),
    _nt("Eph", "EPH", "ad ephesios", "Pauli epistola ad Ephesios"),
    _nt("Phil", "PHP", "ad philippenses", "Pauli epistola ad Philippenses"),
    _nt("Col", "COL", "ad colossenses", "Pauli epistola ad Colossenses"),
    _nt("1Thess", "1TH", "ad thessalonicenses i", "Pauli epistola I ad Thessalonicenses"),
    _nt("2Thess", "2TH", "ad thessalonicenses ii", "Pauli epistola II ad Thessalonicenses"),
    _nt("1Tim", "1TI", "ad timotheum i", "Pauli epistola I ad Timotheum"),
    _nt("2Tim", "2TI", "ad timotheum ii", "Pauli epistola II ad Timotheum"),
    _nt("Titus", "TIT", "ad titum", "Pauli epistola ad Titum"),
    _nt("Phlm", "PHM", "ad philemonem", "Pauli epistola ad Philemonem"),
    _nt("Heb", "HEB", "ad hebraeos", "Epistola ad Hebraeos"),
    _nt("Jas", "JAS", "jacobus", "Jacobi epistola"),
    _nt("1Pet", "1PE", "petrus i", "Petri epistola I"),
    _nt("2Pet", "2PE", "petrus ii", "Petri epistola II"),
    _nt("1John", "1JN", "johannes i", "Joannis epistola I"),
    _nt("2John", "2JN", "johannes ii", "Joannis epistola II"),
    _nt("3John", "3JN", "johannes iii", "Joannis epistola III"),
    _nt("Jude", "JUD", "juda", "Judae epistola"),
    _nt("Rev", "REV", "apocalypsis", "Apocalypsis"),
]

# The sections in order, with their Latin names (the site's index, the PDF's contents, the downloads' titles)
SECTIONS = {"vetus": "Vetus Fœdus", "apocrypha": "Librī Apocryphī", "novum": "Novum Fœdus"}

@dataclass(frozen=True)
class Pars:
    """A passage of a canonical book that the King James Version prints in its Apocrypha, enclosed in ⸢ ⸣ where
    Castellio set it, and listed in the Apocrypha's contents at the KJV's place as a pointer to it (decision 152):
    its title, the book it follows in that list, and its verses (the first is where the pointer leads)."""
    title: str
    after: str
    verses: tuple

    def places(self):
        """"3:13, 4:17, …": the verses as chapter:verse."""
        return ", ".join(verse.split(".", 1)[1].replace(".", ":") for verse in self.verses)


PARTES = (
    Pars("Reliqua Estēræ", "Jdt", ("Esth.3.13", "Esth.4.17", "Esth.5.1", "Esth.8.12", "Esth.10.3")),
    Pars("Precātiō Āzarīæ et Hymnus trium puerōrum", "EpJer", ("Dan.3.23",)),
    Pars("Manassis Precātiō", "Bel", ("2Chr.33.13",)),
)


def partes(selected):
    """{the osis of the book an entry follows: [(Pars, the book holding the passage)]} for a selection of built books
    (with .info.osis): an entry only where both books are in it."""
    by_osis = {book.info.osis: book for book in selected}
    found = {}
    for pars in PARTES:
        host = by_osis.get(pars.verses[0].split(".", 1)[0])
        if host and pars.after in by_osis:
            found.setdefault(pars.after, []).append((pars, host))
    return found


BY_OSIS = {book.osis: book for book in BOOKS}
BY_USFM = {book.usfm: book for book in BOOKS}
BY_SLUG = {book.slug: book for book in BOOKS}


def usfm_header(book):
    """The USFM header of a book with no settled file yet (its drafts' header until one exists): \\id with the
    edition's name, and its Latin title (la.wikisource's page name, else the slug) as \\h, \\toc1, \\toc2, \\mt1, as the
    settled books have them (Deuteronomy came out titled *Deut* from a bare \\id, 2026-11-18). The title is unmarked:
    give it its macrons when the book is settled (*Numerī*, *Lēvīticus*)."""
    title = book.ws or book.slug[:1].upper() + book.slug[1:]
    return [f"\\id {book.usfm} Biblia Sacra ex Sebastiani Castellionis interpretatione", "\\usfm 3.0", "\\ide UTF-8",
            f"\\h {title}", f"\\toc1 {title}", f"\\toc2 {title}", f"\\mt1 {title}"]


def select(names):
    """Books named by OSIS code or slug (case-insensitive); all books if `names` is empty."""
    if not names:
        return list(BOOKS)
    lookup = {key.lower(): book for book in BOOKS for key in (book.osis, book.slug)}
    try:
        return [lookup[name.lower()] for name in names]
    except KeyError as error:
        raise SystemExit(f"unknown book {error.args[0]!r}; use an OSIS code (e.g. Matt) or slug (e.g. matthaeus)")
