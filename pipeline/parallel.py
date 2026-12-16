"""Parallel Bibles: downloads, USFM parsing and the KJV versification table.

USFM texts (ebible.org) are parsed into sources/parallel/<key>/<osis>.tsv with columns `id  text  marks`:
`marks` lists the layout markers met since the previous verse (p, m, q1, q2, b, s1:<heading>…), which stage 5
uses to transfer paragraphs and poetry. The Greek and Hebrew (SBLGNT, OSHB) are only downloaded for now.
data/versification/kjv.tsv (book, chapter, verses) is committed: it is the target numbering of this edition."""

import re
import zipfile
from dataclasses import dataclass

from pipeline import books, net, paths, tsv


@dataclass(frozen=True)
class Text:
    key: str
    url: str
    usfm: bool
    note: str


TEXTS = [
    Text("kjv", "https://ebible.org/Scriptures/eng-kjv2006_usfm.zip", True, "King James Version (with Apocrypha); public domain"),
    Text("bsb", "https://ebible.org/Scriptures/engbsb_usfm.zip", True, "Berean Standard Bible; public domain; paragraphs, poetry, quotation marks"),
    Text("web", "https://ebible.org/Scriptures/eng-web_usfm.zip", True, "World English Bible; public domain"),
    Text("vulgate", "https://ebible.org/Scriptures/latVUC_usfm.zip", True, "Vulgata Clementina; public domain"),
    Text("wlc", "https://ebible.org/Scriptures/hboWLC_usfm.zip", True, "Westminster Leningrad Codex (Hebrew OT); text public domain (its lemma/morphology attributes, CC BY-SA, are dropped)"),
    Text("tr", "https://ebible.org/Scriptures/grctr_usfm.zip", True, "Greek Textus Receptus (Stephanus 1550, Elzevir 1624, Scrivener 1881 collated); public domain"),
    Text("lxx", "https://ebible.org/Scriptures/grcbrent_usfm.zip", True, "Septuagint, the Greek text of Brenton's edition (1851); public domain"),
    Text("sblgnt", "https://github.com/LogosBible/SBLGNT/archive/refs/heads/master.zip", False, "SBL Greek New Testament; CC BY 4.0"),
    Text("oshb", "https://github.com/openscriptures/morphhb/archive/refs/heads/master.zip", False, "Open Scriptures Hebrew Bible (WLC + morphology); CC BY 4.0"),
]

BY_KEY = {text.key: text for text in TEXTS}
_ORDER = {book.osis: n for n, book in enumerate(books.BOOKS)}

LAYOUT = {"p", "m", "pi", "pi1", "pi2", "mi", "nb", "pc", "q", "q1", "q2", "q3", "qc", "qr", "qm", "b", "li", "li1", "li2", "d"}
LAYOUT_SPLIT = re.compile(r"\s*\\(" + "|".join(sorted(LAYOUT, key=len, reverse=True)) + r")\b\s*")
HEADINGS = {"s", "s1", "s2", "ms", "mr", "r", "sp"}
# Notes and cross-references are dropped with their content; other character markers keep their text.
DROP = re.compile(r"\\(f|x|fe)\s.*?\\\1\*", re.DOTALL)
WORD = re.compile(r"\\\+?w\s+([^|\\]*)(?:\|[^\\]*)?\\\+?w\*")
CHAR = re.compile(r"\\\+?[a-z]+\d?(?:\*|\s?)")     # a space after an opening marker belongs to it; after \x* it is text


def strip_inline(text, keep=()):
    """The text without notes, word attributes or character markers (except the markers named in `keep`)."""
    text = DROP.sub("", text)
    text = WORD.sub(r"\1", text)
    text = CHAR.sub(lambda m: m.group(0) if m.group(0).strip("\\+* ") in keep else "", text)
    return re.sub(r"\s+", " ", text).strip()


def parse_usfm(source, keep=(), ranges=False, letters=False):
    """Return (usfm book code, [(chapter, verse, text, marks, layout)]).

    `marks` are the markers met between the previous verse and this one (paragraph, poetry, headings);
    `layout` is the verse text with the layout markers that fall inside it kept inline ("… wicked, \\q2 or …"),
    and the character markers named in `keep` (e.g. "qt" keeps \\qt …\\qt*). With `ranges`, a verse range \\v 12-83
    keeps its range (tsv.Verse: the edition's own USFM, Num 7); otherwise it is its first verse (the parallel texts).
    With `letters`, each row ends with the letter of a lettered verse (Brenton's \\v 22f, "" for none): the verse
    itself is 22, so an addition stays inside the verse it follows unless the text's map moves it."""
    code, chapter, rows, marks = None, 0, [], []

    def close_chapter():
        # a \d after a chapter's last verse (the TR's subscription to an epistle) ends that verse, as it did before
        # \d inside a chapter became a heading for the next verse (2026-12-03), which had dropped these
        if rows and rows[-1][0] == chapter:
            rows[-1][2] += "".join(" " + m[2:] for m in marks if m.startswith("d:"))

    # A verse can start mid-line ("\q1 \v 2 …"), so each \v begins a line of its own.
    lines = [piece for line in source.splitlines() for piece in re.split(r"(?=\\v\s)", line)]
    for line in lines:
        match = re.match(r"\\(\w+)\s?(.*)", line.strip())
        if not match:
            if rows and line.strip():
                rows[-1][2] += " " + line.strip()
            continue
        marker, rest = match.groups()
        if marker == "qa":                    # an acrostic's letter (Lamentations): not part of any verse's text
            continue
        if marker == "id":
            code = rest.split()[0]
        elif marker == "c":
            close_chapter()
            chapter = int(rest.split()[0])
            marks = []
        elif marker == "v":
            number, _, text = rest.partition(" ")
            found, letter = re.match(r"(\d+(?:-\d+)?)([a-z]?)", number).groups()
            rows.append([chapter, tsv.parse_number(found) if ranges else int(found.split("-")[0]), text, marks, letter])
            marks = []
        elif marker == "d" and rest.strip():
            if (not rows or rows[-1][0] != chapter) and not strip_inline(rest).isupper():
                # a psalm title before the chapter's first verse: verse 0 (as publish.verse_segments), not the end
                # of the previous psalm's last verse (the BSB, KJV, WEB and the edition, 2026-12-03)
                rows.append([chapter, tsv.parse_number("0") if ranges else 0, rest, marks, ""])
                marks = []
            else:                                        # the WEB's Ps 119 ALEPH, BETH …, or inside a chapter: a heading
                marks.append(f"d:{strip_inline(rest)}")
        elif marker in LAYOUT:
            if rest.strip() and rows:
                # a new line inside the current verse; a bare marker just before it (\b) belongs there too
                # a heading inside the verse (the Song's \sp at 5:2, 6:13) joins the verse's marks, not its text
                rows[-1][3] += [m for m in marks if ":" in m]
                rows[-1][2] += "".join(f" \\{m}" for m in marks if ":" not in m) + f" \\{marker} {rest}"
                marks = []
            else:
                marks.append(marker)                     # layout before the next verse
        elif marker in HEADINGS:
            marks.append(f"{marker}:{strip_inline(rest)}")
        elif rows and marker not in ("toc1", "toc2", "toc3", "h", "mt", "mt1", "mt2", "ide", "rem", "cl", "cp", "cls"):
            rows[-1][2] += " " + line.strip()
    close_chapter()
    out = []
    for c, v, raw, m, letter in rows:
        # parts = [text, marker, text, marker, text, …]
        parts = LAYOUT_SPLIT.split(raw)
        texts = [strip_inline(part) for part in parts[0::2]]
        kept = [strip_inline(part, keep) for part in parts[0::2]] if keep else texts
        layout = kept[0] + "".join(f" \\{marker} {text}" for marker, text in zip(parts[1::2], kept[1:]))
        out.append((c, v, " ".join(t for t in texts if t), " ".join(m), layout.strip()) + ((letter,) if letters else ()))
    return code, out


def fetch(text: Text, refresh=False):
    """Download and unpack one text; parse USFM into per-book TSVs. Returns the number of books parsed."""
    folder = paths.SOURCES / "parallel" / text.key
    archive = net.download(text.url, folder / "download.zip", refresh)
    unpacked = folder / "files"
    if refresh or not unpacked.exists():
        with zipfile.ZipFile(archive) as zf:
            zf.extractall(unpacked)
    if not text.usfm:
        return 0
    count = 0
    for usfm_file in sorted(unpacked.rglob("*.usfm")) + sorted(unpacked.rglob("*.SFM")):
        code, rows = parse_usfm(usfm_file.read_text(encoding="utf-8-sig"), letters=True)
        for osis, part in book_parts(text.key, code, rows):
            tsv.write(folder / f"{osis}.tsv", [(tsv.verse_id(osis, c, v), t, m, layout, letter)
                                               for c, v, t, m, layout, letter in part],
                      header=("id", "text", "marks", "layout", "letter"))
            count += 1
    return count


# Books a text files under another code: Brenton's Greek Esther (ESG, its additions as lettered verses inside
# chapters 1-10, where Castellio has them too) stands for Esther.
OTHER_CODES = {("lxx", "ESG"): "Esth"}
# Books a text joins: Brenton's 2 Esdras (EZR) is Ezra 1-10 and, from chapter 11, Nehemiah 1-13.
JOINED = {("lxx", "EZR"): (11, "Neh")}
# Chapters a text files inside another book that are books of their own here: the WEB's Greek Daniel (DAG) has Susanna
# as chapter 13 and Bel and the Dragon as chapter 14; each is taken out as its book's chapter 1, the rest left.
CHAPTERS_AS_BOOKS = {("web", "DAG"): {13: "Sus", 14: "Bel"}}


def book_parts(key, code, rows):
    """[(osis, rows)] for one parsed USFM file of the text `key`: one book, or two where JOINED splits it; [] when
    the code names no book of this edition."""
    if (key, code) in CHAPTERS_AS_BOOKS and rows:
        return [(name, part) for chapter, name in CHAPTERS_AS_BOOKS[(key, code)].items()
                if (part := [(1,) + tuple(row[1:]) for row in rows if row[0] == chapter])]
    osis = OTHER_CODES.get((key, code)) or (books.BY_USFM[code].osis if code in books.BY_USFM else None)
    if not osis or not rows:
        return []
    if (key, code) not in JOINED:
        return [(osis, rows)]
    first, second = JOINED[(key, code)]
    parts = [(osis, [row for row in rows if row[0] < first]),
             (second, [(c - first + 1,) + tuple(row[1:]) for row in rows if (c := row[0]) >= first])]
    return [(name, part) for name, part in parts if part]


def write_kjv_versification():
    """data/versification/kjv.tsv from the parsed KJV: one row per chapter with its verse count."""
    folder = paths.SOURCES / "parallel" / "kjv"
    out = []
    for book in books.BOOKS:
        path = folder / f"{book.osis}.tsv"
        if not path.exists():
            continue
        counts = {}
        for row in tsv.read(path):
            _, chapter, verse = tsv.parse_id(row["id"])
            counts[chapter] = max(counts.get(chapter, 0), verse)
        out += [(book.osis, chapter, verses) for chapter, verses in sorted(counts.items())]
    tsv.write(paths.VERSIFICATION / "kjv.tsv", out, header=("book", "chapter", "verses"))
    return out


# ---------------------------------------------------------------- other numberings → the KJV's

def write_wlc_map():
    """data/versification/wlc.map.tsv from the OSHB's wlc/VerseMap.xml (the WLC's verses that the KJV numbers
    differently), runs of the same shift written as one range. Returns the rows, or [] without the OSHB."""
    import xml.etree.ElementTree as ET
    found = sorted((paths.SOURCES / "parallel" / "oshb" / "files").rglob("VerseMap.xml"))
    if not found:
        return []
    # a verse divided between two ("Ps.13.6!a") goes whole to the KJV verse its first part is in, unless that part
    # only ends the KJV verse before ("1Kgs.18.34!a" = "1Kgs.18.33!b") and the rest is unlisted, so stays; a verse's
    # later part ("1Kgs.22.21!b") never moves it (2026-12-03: these had left KJV 18:34, 20:3 and 22:21 empty)
    entries = [(v.get("wlc"), v.get("kjv")) for book in ET.parse(found[0]).getroot() for v in book]
    parts = {}
    for wlc, _ in entries:
        parts.setdefault(wlc.split("!")[0], set()).add(wlc.partition("!")[2])
    pairs = {}
    for wlc, kjv in entries:
        whole, _, part = wlc.partition("!")
        if part == "b" or part == "a" and kjv.endswith("!b") and parts[whole] == {"a"}:
            continue
        pairs.setdefault(tsv.parse_id(whole), tsv.parse_id(kjv.split("!")[0]))
    # A psalm whose title the Hebrew numbers as verses of its own (VerseMap folds them into KJV verse 1, with the
    # first verse after them): the title's verses go to verse 0, where the KJV, the BSB, the WEB and the edition
    # have their titles (2026-12-03). A title sharing Hebrew verse 1 with the psalm's first words stays there.
    first = {}
    for (book, c, v), (kbook, kc, kv) in pairs.items():
        if book == "Ps" and (kbook, kc, kv) == (book, c, 1) and v > 1:
            first[c] = max(first.get(c, 0), v)
    for c, v in first.items():
        for title in range(1, v):
            pairs[("Ps", c, title)] = ("Ps", c, 0)
    pairs = sorted(pairs.items(), key=lambda pair: (_ORDER.get(pair[0][0], 999),) + pair[0][1:])
    rows, run = [], None
    for (book, c, v), (kbook, kc, kv) in pairs:
        if run and [book, c, kbook, kc, kv - v] == run[:2] + run[4:7] and v == run[3] + 1:
            run[3] = v
            continue
        if run:
            rows.append(run)
        run = [book, c, v, v, kbook, kc, kv - v]
    if run:
        rows.append(run)
    out = [(f"{b}.{c}.{v1}" + (f"-{v2}" if v2 != v1 else ""), f"{kb}.{kc}.{v1 + shift}",
            "OSHB VerseMap (CC BY 4.0)") for b, c, v1, v2, kb, kc, shift in rows]
    books_seen = list(dict.fromkeys(b.osis for b in books.BOOKS if b.testament == "vetus" and not b.apocrypha))
    header = [(b, "=", "numbering as the KJV except the rows below") for b in books_seen]
    tsv.write(paths.VERSIFICATION / "wlc.map.tsv", header + out, header=("source", "target", "note"))
    return out


def _parse_ref(text):
    """'Mark.9.1-49' → ('Mark', 9, 1, 49); 'Exod.36-39' → ('Exod', 36, None, 39) (whole chapters)."""
    book, _, rest = text.partition(".")
    if rest.count(".") == 0:
        first, _, last = rest.partition("-")
        return book, int(first), None, int(last or first)
    chapter, _, verses = rest.partition(".")
    first, _, last = verses.partition("-")
    return book, int(chapter), int(first), int(last or first)


# Brenton letters the verses he adds without j (1 Kgs 12:24a-z, Prov 24:22a-t).
LETTERS = "abcdefghiklmnopqrstuvwxyz"
LETTERED = re.compile(r"(\w+)\.(\d+)\.(\d+)([a-z])(?:-([a-z]))?$")


def verse_map(key):
    """The rows of data/versification/<key>.map.tsv as ({book: note} of books checked against the KJV,
    [(book, chapter, first, last, target book, target chapter, target first, letters)], {(book, chapter): (note, first
    verse, last verse)} of the verses that cannot be aligned: a target `-`; `Exod.37-39` names whole chapters,
    `Exod.36.8-38` verses). `letters` is None for verses, or (first, last) for a lettered verse's additions:
    `Prov.24.22f-t` moves Brenton's 24:22f-t (KJV 30:1-14), and its 24:22 and 22a-e stay. None when the text has no
    map (it is numbered as the KJV throughout)."""
    path = paths.VERSIFICATION / f"{key}.map.tsv"
    if not path.exists():
        return None
    checked, shifts, unaligned = {}, [], {}
    for row in tsv.read(path):
        source, target = row["source"], row["target"]
        if target == "=":
            checked[source] = row["note"]
            continue
        lettered = LETTERED.match(source)
        if lettered:
            book, chapter, verse, first_letter, last_letter = lettered.groups()
            tbook, tchapter, tfirst, _ = _parse_ref(target)
            shifts.append((book, int(chapter), int(verse), int(verse), tbook, tchapter, tfirst,
                           (first_letter, last_letter or first_letter)))
            continue
        book, chapter, first, last = _parse_ref(source)
        if target == "-":
            if first is None:
                for c in range(chapter, last + 1):
                    unaligned[(book, c)] = (row["note"], 1, 999)
            else:
                unaligned[(book, chapter)] = (row["note"], first, last)
            continue
        tbook, tchapter, tfirst, _ = _parse_ref(target)
        shifts.append((book, chapter, first, last, tbook, tchapter, tfirst, None))
    # a lettered verse's own row comes first, so it wins over a row for its verse number
    shifts.sort(key=lambda shift: shift[7] is None)
    return checked, shifts, unaligned


def aligned(key, osis, sources=None):
    """A parallel text's verses of one book in the KJV's numbering: ({kjv id: text}, {chapter: note} where verses are
    left out as not aligned), or None when the text is not at hand or its numbering is unchecked for this book."""
    folder = (sources or paths.SOURCES) / "parallel" / key
    host = CHAPTER_OF.get(osis) if not (folder / f"{osis}.tsv").exists() else None   # the Letter: Baruch 6
    path = folder / f"{(host[0] if host else osis)}.tsv"
    if not path.exists():
        return None
    rows = [(row["id"] + row.get("letter", ""), row["text"]) for row in tsv.read(path)]
    if host:
        rows = [(v, t) for v, t in rows if tsv.parse_id(v.rstrip(LETTERS))[1] == host[1]]
    else:
        held = {c for b, c in CHAPTER_OF.values() if b == osis}
        rows = [(v, t) for v, t in rows if tsv.parse_id(v.rstrip(LETTERS))[1] not in held]
    return realign(key, osis, rows)


# A book Castellio prints on its own that the parallels number as a chapter of another (decision 112): its rows are that
# chapter's, moved to the book's ids by its map rows (`Bar.6.1-…  EpJer.1.1`), and the other book goes without it.
CHAPTER_OF = {"EpJer": ("Bar", 6), "Sus": ("Dan", 13), "Bel": ("Dan", 14)}


def realign(key, osis, rows, join=lambda a, b: " ".join(x for x in (a, b) if x)):
    """[(source id, value)] numbered as the text `key` numbers them → ({kjv id: value}, {chapter: note}) as `aligned`
    gives, or None when the text's numbering is unchecked for this book. A source id may end in a letter (Brenton's
    `Prov.24.22f`): unless the map moves it, the addition joins the verse it follows. `join` merges two verses the KJV
    joins (the OT notes' Hebrew word lists, from the OSHB, which numbers as the WLC)."""
    mapping = verse_map(key)
    if mapping is None:
        return dict(rows), {}
    checked, shifts, unaligned = mapping
    if osis not in checked:
        return None
    out = {}
    for vid, text in rows:
        letter = vid[-1] if vid[-1].isalpha() else ""
        vid = vid.rstrip(LETTERS)
        book, chapter, verse = tsv.parse_id(vid)
        gap = unaligned.get((book, chapter))
        if gap and gap[1] <= verse <= gap[2]:
            continue
        for sbook, sc, first, last, tbook, tc, tfirst, letters in shifts:
            if (sbook, sc) != (book, chapter) or not first <= verse <= last:
                continue
            if letters is None:
                vid = tsv.verse_id(tbook, tc, tfirst + verse - first)
                break
            if letter and letters[0] <= letter <= letters[1]:
                vid = tsv.verse_id(tbook, tc, tfirst + LETTERS.index(letter) - LETTERS.index(letters[0]))
                break
        out[vid] = join(out[vid], text) if vid in out else text       # two verses joined in the KJV
    gaps = {c: note for (book, c), (note, _, _) in unaligned.items() if book == osis}
    return out, gaps


def kjv_counts():
    """{(osis, chapter): verses} from data/versification/kjv.tsv."""
    path = paths.VERSIFICATION / "kjv.tsv"
    if not path.exists():
        return {}
    return {(row["book"], int(row["chapter"])): int(row["verses"]) for row in tsv.read(path)}
