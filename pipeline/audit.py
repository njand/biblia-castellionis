"""The final audit's tools (docs/audit-plan.md §3.1): mechanical checks over a settled book, for the readers who then
read every verse, and the reading packets they read from.

`python -m pipeline audit BOOK…` writes, for each book:

  data/review/audit/<osis>-flags.md   the checks' findings, by chapter (candidates, not decisions)
  build/audit/<osis>/<CC>.md          one reading packet per chapter (git-ignored, rebuilt at will)

The checks:

  trace     every word of the edited text (`text/`) against the printed text (`text/orig/`), both folded to the
            approved spelling (`orig.normalized`: macrons, æ/ae, i/j, u/v, the approved rules) and the printer's
            variants (`orig.variant_key`); the words read on the page (`data/decisions/<osis>.orig.tsv`) and word
            divisions (*Nunquam ne* / *Numquamne*) explained. What is left is a place where the edited words are not
            the printed words: a slip in editing, a slip in the printed text's reading, or a change decided and
            recorded elsewhere (a misprint corrected, a versification move). Readers judge each one; the page is
            needed only where the printed text itself is doubted.
  marks     quotation marks that don't open and close in order; a lowercase word after `.`; a lowercase word after
            `?` or `!` that is not a tag or an alternative (docs/style-rules.md 2.5); parentheses; doubled words;
            spaces before a stop or missing after one; a colon before a lowercase word (counted per chapter, for
            docs/style-rules.md 2.2).
  notes     each footnote: its reference against its verse, the word it follows, and its opening against the fixed
            formulas (brief.md).

The packets put each verse's edited Latin (with its notes), printed Latin, and the parallels (the Greek: TR and
SBLGNT for the NT; the Hebrew and the Septuagint for the OT; the BSB and the Vulgate) side by side, with the
chapter's flags, so a reader reads one file per chapter and fetches only the NRSVue online.
"""
import difflib
import re
from collections import defaultdict

from pipeline import books, orig, parallel, paths, tsv

AUDIT = paths.DATA / "review" / "audit"
PACKETS = paths.ROOT / "build" / "audit"
REVIEW = paths.DATA / "review" / "audit"

WORD = re.compile(r"[^\W\d_]+")
HEADER = re.compile(r"^\\(?:id|usfm|ide|h|toc\d|mt\d?|ms\d?|imt\d?|rem|sp|s\d?|r)\b.*$", re.M)
NOTE = re.compile(r"\\f \+ (.*?)\\f\*", re.S)
MARKER = re.compile(r"\\\+?[a-z]+\d*\*?")

# What a reader would accept after ? or ! in lower case (docs/style-rules.md 2.5): a speech tag, an alternative.
LOWER_OK = {"inquit", "inquiunt", "inquam", "inquis", "ait", "aiunt", "aiēbat", "respondit", "dīxit", "dīcit",
            "an", "aut", "anne", "necne", "vel"}

# The fixed formulas a note opens with (brief.md, Text): anything else is listed for the readers.
MARKS = {"G", "H", "L"}                                   # Castellio's marks (L. … G., G. … H.), as printed
LATIN = re.compile(r"[A-Za-zÀ-ɏ]")
FORMULAS = ("Cōdicēs antīquiōrēs", "Græcē", "Hebraicē", "Castelliō", "Vōx", "Locus obscūrus", "Chaldaicē",
            "Aramaicē", "Septuāgintā", "Vulgāta", "Syriacē", "Hoc ", "Hæc ", "Ita ",
            "Titulum", "Versiōnēs", "‘")                  # ‘…’ a quoted word or phrase, then what it is


# ---------------------------------------------------------------- reading the USFM

def usfm_path(osis, printed=False):
    book = books.BY_OSIS[osis]
    return paths.ROOT / "text" / ("orig" if printed else "") / f"{book.usfm}.usfm"


def tokens(usfm, osis):
    """[(verse id, word)] of a USFM book in order: footnotes and header lines left out; the words before a chapter's
    first verse (a title, a summary) belong to verse 0."""
    text = HEADER.sub("", NOTE.sub(" ", usfm)).replace("\u00ad", "")     # a soft hyphen joins its word
    out, chapter, verse = [], 0, 0
    for piece in re.split(r"(\\c \d+|\\v \d+(?:-\d+)?)", text):
        if piece.startswith("\\c "):
            chapter, verse = int(piece[3:]), 0
        elif piece.startswith("\\v "):
            verse = int(piece[3:].split("-")[0])
        elif chapter:
            vid = f"{osis}.{chapter}.{verse}"
            out += [(vid, w) for w in WORD.findall(MARKER.sub(" ", piece))]
    return out


def notes(usfm, osis):
    """[(verse id, the text before the note in its verse, the note's reference, the note's text)]"""
    out = []
    text = HEADER.sub("", usfm)
    chapter, verse, before = 0, 0, ""
    for piece in re.split(r"(\\c \d+|\\v \d+(?:-\d+)?|\\f \+ .*?\\f\*)", text, flags=re.S):
        if piece.startswith("\\c "):
            chapter, verse, before = int(piece[3:]), 0, ""
        elif piece.startswith("\\v "):
            verse, before = int(piece[3:].split("-")[0]), ""
        elif piece.startswith("\\f "):
            ref = re.search(r"\\fr\s+(\S+)", piece)
            body = re.search(r"\\ft\s+(.*?)\\f\*", piece, re.S)
            out.append((f"{osis}.{chapter}.{verse}", before, ref.group(1) if ref else "",
                        body.group(1).strip() if body else piece))
        elif chapter:
            before += MARKER.sub("", piece)
    return out


# ---------------------------------------------------------------- trace: edited against printed

def canon(word):
    """The word folded for matching: spelling rules applied, variants, accents and macrons folded; a homograph's tag
    (*cum#1*, in the words read on the page) dropped."""
    return orig.variant_key(orig.normalized(re.sub(r"#\d+$", "", word.replace("\u00ad", ""))))


def read_words(osis):
    """{(verse id, canon of the printed word): canon of the settled word} from the words read on the page."""
    path = paths.DATA / "decisions" / f"{osis}.orig.tsv"
    out = {}
    if path.exists():
        for row in tsv.read(path):
            printed = row.get("printed", "").lstrip("+")
            for p, s in zip(printed.split(), row.get("settled", "").split()):
                out[(row["id"], canon(p))] = canon(s)
    return out


def trace(osis):
    """[(verse id, edited words, printed words)] where the edited text's words are not the printed text's."""
    edited = [(vid, w) for vid, w in tokens(usfm_path(osis).read_text(encoding="utf-8"), osis) if LATIN.match(w)]
    printed_path = usfm_path(osis, printed=True)
    if not printed_path.exists():
        return None
    printed = [(vid, w) for vid, w in tokens(printed_path.read_text(encoding="utf-8"), osis)
               if LATIN.match(w) and w not in MARKS]      # acrostic letters, Castellio's G. … H. marks
    read = read_words(osis)
    a = [canon(w) for _, w in edited]
    b = [read.get((vid, canon(w)), canon(w)) for vid, w in printed]
    out = []
    matcher = difflib.SequenceMatcher(None, a, b, autojunk=False)
    for op, i1, i2, j1, j2 in matcher.get_opcodes():
        if op == "equal":
            continue
        if "".join(a[i1:i2]) == "".join(b[j1:j2]) or (    # a word division: Nunquam ne / Numquamne
                i2 > i1 and j2 > j1 and "".join(orig.key(w) for _, w in edited[i1:i2]) ==
                "".join(orig.key(w) for _, w in printed[j1:j2])):
            continue
        vid = edited[i1][0] if i1 < len(edited) else edited[-1][0]
        if i1 == i2 and i1:                                # a printed word with no edited word: the verse before
            vid = edited[i1 - 1][0]
        out.append((vid, " ".join(w for _, w in edited[i1:i2]), " ".join(w for _, w in printed[j1:j2])))
    return out


def is_name_change(edited, printed):
    """A proper name given another form (decision 88's harmonized names): every word on both sides capitalized."""
    words = edited.split() + printed.split()
    return bool(edited and printed) and all(w[:1].isupper() for w in words)


# ---------------------------------------------------------------- marks and notes

def gold_rows(osis):
    return tsv.read(paths.DATA / "gold" / f"{osis}.tsv")


PARA = re.compile(r"\\(?:p|m|nb|pi\d?|q\d?|qc|qr|d)(?=\s|$)")
FORMAT = re.compile(r"\\\+?[a-z]+\d?\*?")


def paragraph_chunks(row):
    """[(starts a paragraph or line?, text)] of a gold row: its layout split at paragraph and poetry markers, the
    verse's own start a paragraph's when its marks say so."""
    layout = row.get("layout") or ""
    if not layout:
        return [(bool(row.get("marks")), row["text"].lstrip())]
    out = []
    for i, piece in enumerate(PARA.split(layout.replace("\\\\", "\\"))):
        piece = FORMAT.sub("", piece).strip()
        if piece or i == 0:
            out.append((i > 0 or bool(row.get("marks")), piece))
    return out


def check_quotes(row, chapter, open_quotes, found, carried=None):
    """Walk a row's quotation marks over the stack of marks still open; *carried* (the verse before, at a chapter's
    start) is where an open speech that the chapter does not reopen is reported."""
    vid = row["id"]
    for start, chunk in paragraph_chunks(row):
        if (start or carried) and open_quotes:            # a speech running on into a new paragraph or line reopens
            lead, opened = re.match(r"[“‘]*", chunk).group(0), "".join(open_quotes)
            if lead.startswith(opened):                   # every open mark repeated: the same speech goes on
                chunk = chunk[len(opened):]
            elif carried:                                 # a speech may run on into the next chapter (Matt 5–7)
                found[chapter_of(carried)].append((carried, "quote", f"{opened} still open at the chapter's end"))
                open_quotes.clear()
        carried = None
        for ch in chunk:
            if ch in "“‘":
                if ch == "‘" and not open_quotes:
                    found[chapter].append((vid, "quote", "‘ opens outside “…”"))
                open_quotes.append(ch)
            elif ch in "”’":
                want = "“" if ch == "”" else "‘"
                if ch == "’" and not open_quotes:
                    continue                              # an apostrophe
                if not open_quotes or open_quotes[-1] != want:
                    found[chapter].append((vid, "quote", f"{ch} closes {''.join(open_quotes) or 'nothing'}"))
                    if want in open_quotes:
                        while open_quotes and open_quotes.pop() != want:
                            pass
                else:
                    open_quotes.pop()


def check_stops(row, chapter, found, colons):
    """Capitals after stops, doubled words, spacing, parentheses; colons before a lowercase word counted. ⸢ ⸣ (the
    longer Greek additions, decision 152) stand with the quotation marks and brackets."""
    vid, text = row["id"], row["text"]
    for m in re.finditer(r"([.?!])[’”)\]⸣]*\s+[“‘(\[⸢]*([^\W\d_]+)", text):
        stop, word = m.group(1), m.group(2)
        if word[0].islower():
            if stop == "." and word not in ("inquit", "inquiunt"):
                found[chapter].append((vid, "capital", f"…{text[max(0, m.start() - 25):m.end()]}"))
            elif stop in "?!" and word not in LOWER_OK:
                found[chapter].append((vid, "after ?", f"…{text[max(0, m.start() - 25):m.end()]}"))
    for m in re.finditer(r"\b([^\W\d_]+)\s+\1\b", text, re.I):
        if m.group(1).lower() not in ("quam", "quis", "quid", "sanctus", "vae", "heu"):
            found[chapter].append((vid, "doubled", m.group(0)))
    for m in re.finditer(r"\s[,.;:?!]|[,;:?!][^\s”’)\]…⸣]|\(|  ", text):
        kind = "paren" if m.group(0) == "(" else "spacing"
        found[chapter].append((vid, kind, f"…{text[max(0, m.start() - 20):m.end() + 20]}…"))
    colons[chapter] += len(re.findall(r":\s+[a-zāēīōūȳæœ]", text))


def check_marks(osis):
    """{chapter: [(verse id, kind, detail)]} and {chapter: colons before a lowercase word}."""
    found, colons = defaultdict(list), defaultdict(int)
    open_quotes, last_chapter, prev = [], None, None
    for row in gold_rows(osis):
        _, chapter, verse = tsv.parse_id(row["id"])
        if verse == 0:                                    # a summary or a title: its own marks only
            check_quotes(row, chapter, [], found)
        else:
            carried = prev if chapter != last_chapter else None
            check_quotes(row, chapter, open_quotes, found, carried)
            last_chapter, prev = chapter, row["id"]
        check_stops(row, chapter, found, colons)
    if open_quotes and prev:
        found[last_chapter].append((prev, "quote", f"{''.join(open_quotes)} still open at the book's end"))
    return found, colons


def check_notes(osis):
    """{chapter: [(verse id, kind, detail)]}"""
    found = defaultdict(list)
    for vid, before, ref, body in notes(usfm_path(osis).read_text(encoding="utf-8"), osis):
        _, chapter, verse = tsv.parse_id(vid)
        words = WORD.findall(before)
        where = " ".join(words[-4:])
        detail = f"after *{where}*: {body}"
        if ref and ref.rstrip(".") != f"{chapter}:{verse}":
            found[chapter].append((vid, "note ref", f"\\fr {ref} in {chapter}:{verse}; {detail}"))
        if not body.startswith(FORMULAS):
            found[chapter].append((vid, "note opening", detail))
        found[chapter].append((vid, "note", detail))
    return found


# ---------------------------------------------------------------- the flags file and the packets

def chapter_of(vid):
    return tsv.parse_id(vid)[1]


def write(osis):
    traced = trace(osis) or []
    marks, colons = check_marks(osis)
    noted = check_notes(osis)
    by_chapter = defaultdict(list)
    for vid, ed, pr in traced:
        kind = "name" if is_name_change(ed, pr) else "trace"
        by_chapter[chapter_of(vid)].append((vid, kind, f"edited *{ed or '—'}* / printed *{pr or '—'}*"))
    for source in (marks, noted):
        for chapter, items in source.items():
            by_chapter[chapter] += items
    chapters = sorted({tsv.parse_id(r["id"])[1] for r in gold_rows(osis)})
    counts = defaultdict(int)
    for items in by_chapter.values():
        for _, kind, _ in items:
            counts[kind] += 1
    lines = [f"# {osis}: the audit's flags", "",
             "Built by `python -m pipeline audit` (pipeline/audit.py; docs/audit-plan.md §3.1). Candidates for the "
             "readers, not decisions: each is read in its verse.", "",
             "Totals: " + ", ".join(f"{k} {v}" for k, v in sorted(counts.items())) +
             f"; colons before a lowercase word {sum(colons.values())}", ""]
    for chapter in chapters:
        items = sorted(by_chapter.get(chapter, []), key=lambda x: tsv.parse_id(x[0])[2])
        lines.append(f"## {osis} {chapter}")
        lines.append("")
        lines.append(f"Colons before a lowercase word: {colons.get(chapter, 0)}.")
        lines.append("")
        names = [f"{tsv.parse_id(vid)[2]} {detail}" for vid, kind, detail in items if kind == "name"]
        if names:
            lines.append(f"- **names** ({len(names)}, harmonized forms; a slip only if the form is wrong): " +
                         "; ".join(names))
        lines += [f"- `{vid}` **{kind}** {detail}" for vid, kind, detail in items if kind != "name"]
        lines.append("")
    AUDIT.mkdir(parents=True, exist_ok=True)
    path = AUDIT / f"{osis}-flags.md"
    path.write_text("\n".join(lines), encoding="utf-8")
    return path, by_chapter, counts


TRAILING = re.compile(r"(?:\s*\\(?:p|m|nb|pi\d?|q\d?|qc|qr|b))+\s*$")


def verse_texts(usfm, osis, paragraphs=True):
    """{verse id: the verse's text with its notes in [[…]] and its layout markers kept}; a paragraph or line marker
    standing before a verse is moved onto it (with *paragraphs* false, a bare \\p is dropped: the 1573 printed text
    has one paragraph per verse)."""
    text = HEADER.sub("", usfm)
    text = NOTE.sub(lambda m: " [[note: " + re.sub(r"\\f[rt]\s*", "", m.group(1)).strip() + "]]", text)
    out, chapter, verse, carry = {}, 0, 0, ""
    for piece in re.split(r"(\\c \d+|\\v \d+(?:-\d+)?)", text):
        if piece.startswith("\\c "):
            chapter, verse = int(piece[3:]), 0
        elif piece.startswith("\\v "):
            verse = int(piece[3:].split("-")[0])
        elif chapter:
            trailing = TRAILING.search(piece)
            if trailing:
                piece = piece[:trailing.start()]
            body = re.sub(r"\s+", " ", carry + " " + piece).strip()
            if not paragraphs:
                body = re.sub(r"^\\p\b\s*|\s*\\p$", "", body)
            carry = trailing.group(0) if trailing else ""
            if body and (verse or WORD.search(re.sub(r"\\\S+", "", body))):
                vid = f"{osis}.{chapter}.{verse}"
                out[vid] = (out.get(vid, "") + " " + body).strip()
    return out


PARALLELS = {"novum": ("sblgnt", "tr"), "vetus": ("wlc", "lxx")}
NAMES = {"tr": "TR", "sblgnt": "G", "wlc": "H", "lxx": "LXX"}
WITNESSES = ("1573", "1556", "1681", "1715", "1726", "1738", "1747", "1750", "1758")


def greek_fold(word):
    import unicodedata
    word = unicodedata.normalize("NFD", word.lower().replace("ς", "σ"))
    return "".join(c for c in word if not unicodedata.combining(c)).rstrip("ν")   # ν movable


def tr_differences(sblgnt, tr):
    """The TR's words where they differ from the SBLGNT's: 'SBLGNT words → TR words; …' (accents, case and ν movable
    ignored), or '' when the two agree."""
    a, b = re.findall(r"[^\W\d_]+", sblgnt), re.findall(r"[^\W\d_]+", tr)
    out = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, [greek_fold(w) for w in a], [greek_fold(w) for w in b],
                                                      autojunk=False).get_opcodes():
        if op != "equal":
            out.append(f"{' '.join(a[i1:i2]) or '—'} → {' '.join(b[j1:j2]) or '—'}")
    return "; ".join(out)


def witness_texts(osis):
    """{verse id: [(year, text)]} of the OCR witnesses that have the book."""
    out = defaultdict(list)
    for year in WITNESSES:
        path = paths.DATA / "witnesses" / f"ocr-{year}" / f"{osis}.tsv"
        if path.exists():
            for row in tsv.read(path):
                if row.get("text"):
                    out[row["id"]].append((year, row["text"]))
    return out


def packets(osis, by_chapter):
    """build/audit/<osis>/<CC>.md: one packet a chapter, kept small (a reader reads it whole): per verse its USFM
    span (the Latin, its notes and markers), the original (SBLGNT with the TR's differing words; or the Hebrew and the
    LXX), a ¶ where the printed text begins a paragraph (OT), and the other printings' text for the verses a trace
    flag names."""
    book = books.BY_OSIS[osis]
    novum = book.testament == "novum"
    usfm = usfm_path(osis).read_text(encoding="utf-8")
    edited = verse_texts(usfm, osis)
    printed_path = usfm_path(osis, printed=True)
    printed = (verse_texts(printed_path.read_text(encoding="utf-8"), osis) if printed_path.exists() and not novum
               else {})
    texts = {}
    for key in PARALLELS["novum" if novum else "vetus"]:
        if key == "sblgnt":                     # its text files, not a TSV (notes.py reads them the same way)
            from pipeline import notes as nt_notes
            texts[key] = nt_notes.sblgnt_text(osis)
            continue
        got = parallel.aligned(key, osis)
        if got:
            texts[key] = got[0]
    witnesses = witness_texts(osis)
    out_dir = PACKETS / osis
    out_dir.mkdir(parents=True, exist_ok=True)
    for old in out_dir.glob("*.md"):
        old.unlink()
    chapters = defaultdict(list)
    for vid in edited:
        chapters[chapter_of(vid)].append(vid)
    written = []
    for chapter, vids in sorted(chapters.items()):
        flags = sorted(by_chapter.get(chapter, []), key=lambda x: tsv.parse_id(x[0])[2])
        traced = {v for v, k, _ in flags if k == "trace"}
        legend = ("G = SBLGNT; TR = the Textus Receptus's words where they differ (SBLGNT → TR)" if novum else
                  "H = Hebrew (WLC); LXX = Septuagint; ¶ = the printed text (1738) begins a paragraph here")
        lines = [f"# {osis} {chapter}", "",
                 f"Per verse: its USFM span (rewrite this line), then {legend}. The NRSVue is read online.", ""]
        if flags:
            lines += ["## Flags", ""] + [f"- `{v}` **{k}** {d}" for v, k, d in flags] + [""]
        lines += ["## Verses", ""]
        for vid in sorted(vids, key=lambda v: tsv.parse_id(v)[2]):
            span = usfm_span(usfm, vid) or edited[vid]
            mark = "¶ " if printed.get(vid, "").startswith("\\p") else ""
            lines.append(f"**{vid}** {mark}`{span}`")
            if novum:
                g, t = texts.get("sblgnt", {}).get(vid), texts.get("tr", {}).get(vid)
                if g:
                    lines.append(f"G: {g}")
                if g and t:
                    diff = tr_differences(g, t)
                    if diff:
                        lines.append(f"TR: {diff}")
                elif t:
                    lines.append(f"TR: {t}")
            else:
                for key in ("wlc", "lxx"):
                    if vid in texts.get(key, {}):
                        text = texts[key][vid]
                        if key == "wlc":                  # the accents (cantillation) off; the vowels kept
                            text = re.sub("[֑-ֽ֯׀׃]", "", text)
                        lines.append(f"{NAMES[key]}: {text}")
            if vid in traced:
                for year, text in witnesses.get(vid, []):
                    lines.append(f"{year}: {text}")
            lines.append("")
        path = out_dir / f"{chapter:02d}.md"
        path.write_text("\n".join(lines), encoding="utf-8")
        written.append(path)
    return written


def usfm_span(usfm, vid):
    """The verse's span in the USFM master (`review.verse_span`: its paragraph and poetry markers, its \\v, its notes)
    on one line, as a reader rewrites it."""
    from pipeline import review
    at = review.verse_span(usfm, vid)
    return " ".join(usfm[at[0]:at[1]].split()) if at else None


# ---------------------------------------------------------------- proposals: the readers' verses → Apply lines

READ_COLUMNS = ("id", "kinds", "confidence", "usfm", "reason")
KINDS = {"slip": "Slips (misprint, typo, OCR, misspelling)", "form": "Spelling, macrons and word forms",
         "note": "Footnotes (new, moved, corrected)", "quote": "Quotation marks",
         "punct": "Punctuation and capitals (`docs/style-rules.md`)", "para": "Paragraphs (`docs/style-rules.md` 2.7)"}


def edits(old, new):
    """Minimal [(old, new)] replacements turning one verse span into another, each *old* matching once in the span
    (whitespace-insensitive, as `review apply` matches) and none overlapping, in order."""
    from pipeline import review
    a, b = old.split(), new.split()
    blocks = [op for op in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes() if op[0] != "equal"]
    windows = []                                          # [i1, i2, j1, j2] grown until the old text is unique
    for _, i1, i2, j1, j2 in blocks:
        while True:
            text = " ".join(a[i1:i2])
            words = [w for w in a[i1:i2] + b[j1:j2] if not w.startswith("\\")]
            if i2 > i1 and j2 > j1 and words and len(review._pattern(text).findall(old)) == 1:
                break                                     # a marker moves with a word beside it
            if i1 == 0 and i2 == len(a):
                break
            if i1 > 0 and (i2 == len(a) or (i2 - i1) % 2 == 0):
                i1, j1 = i1 - 1, j1 - 1
            else:
                i2, j2 = i2 + 1, j2 + 1
        if windows and i1 <= windows[-1][1]:              # touching the one before: one replacement
            windows[-1][1], windows[-1][3] = max(windows[-1][1], i2), max(windows[-1][3], j2)
        else:
            windows.append([i1, i2, j1, j2])
    return [(" ".join(a[i1:i2]), " ".join(b[j1:j2])) for i1, i2, j1, j2 in windows]


def words_of(span):
    """The words of a verse span, its notes and markers left out: what punctuation and paragraphs must not change."""
    return [w.lower() for w in WORD.findall(MARKER.sub(" ", NOTE.sub(" ", span)))]


def read_rows(osis):
    """The readers' rows, `data/review/audit/<osis>/r*.tsv`, in file order; a later row for a verse replaces an
    earlier one."""
    rows = {}
    for path in sorted((REVIEW / osis).glob("r*.tsv")):
        lines = path.read_text(encoding="utf-8").splitlines()    # plain tabs: the USFM keeps its backslashes
        header = lines[0].split("\t") if lines else []
        for line in lines[1:]:
            row = dict(zip(header, line.split("\t")))
            if row.get("usfm", "").strip():
                rows[row["id"]] = row | {"from": path.name}
    return list(rows.values())


def proposals(osis, order=""):
    """data/review/<osis>-audit.md: every verse the readers rewrote, as Apply lines in sections by kind, the
    high-confidence ones under the standing order (docs/audit-plan.md §0), the edge cases apart."""
    usfm = usfm_path(osis).read_text(encoding="utf-8")
    book = books.BY_OSIS[osis]
    sections = defaultdict(list)
    unchanged = 0
    for row in sorted(read_rows(osis), key=lambda r: tsv.parse_id(r["id"])[1:]):
        old = usfm_span(usfm, row["id"])
        if old is None:
            raise SystemExit(f"{row['id']}: no such verse in text/{book.usfm}.usfm")
        new = " ".join(row["usfm"].split())
        if new == old:
            unchanged += 1
            continue
        kinds = re.findall(r"[a-z]+", row["kinds"].lower())
        edge = row.get("confidence", "").strip() == "edge"
        if words_of(old) != words_of(new) and not {"slip", "form"} & set(kinds):
            print(f"  {row['id']}: words changed, but marked only {row['kinds']}: held as an edge case")
            edge, row = True, row | {"reason": "**Words changed without a slip or form kind.** " + row.get("reason", "")}
        key = "edge" if edge else next((k for k in KINDS if k in kinds), "punct")
        sections[key].append((row, edits(old, new)))
    stamp = order or "accept all (Nathan's standing order for the final audit, 2026-12-09: \"Fix anything that you " \
                      "have high confidence in. Present only edge cases to me.\"; docs/audit-plan.md §0)"
    lines = [f"# {book.osis}: the final audit's changes", "",
             f"Built by `python -m pipeline audit {osis} --proposals` from the readers' verses "
             f"(`data/review/audit/{osis}/r*.tsv`), each checked by Claude. Rules: `docs/style-rules.md`; plan: "
             "`docs/audit-plan.md`. Apply: `python -m pipeline review apply` on this file.", ""]
    n = 0
    for key in [*KINDS, "edge"]:
        items = sections.get(key)
        if not items:
            continue
        title = KINDS.get(key, "Edge cases, for Nathan")
        lines += [f"## {title}", "", f"**Decision:** {'' if key == 'edge' else stamp}", ""]
        for row, changes in items:
            n += 1
            _, chapter, verse = tsv.parse_id(row["id"])
            lines.append(f"{n}. **{chapter}:{verse}** ({row['kinds']}) {row.get('reason', '').strip()}")
            for old, new in changes:
                lines.append(f"    **Apply:** `{row['id']}` la: `{old}` → `{new}`")
            lines.append("")
    path = paths.DATA / "review" / f"{osis.lower()}-audit.md"
    path.write_text("\n".join(lines), encoding="utf-8")
    print(f"→ {path.relative_to(paths.ROOT).as_posix()} ({n} verses; {unchanged} rewritten unchanged)")
    return path


def run(names, with_packets=True):
    for book in books.select(names):
        if not usfm_path(book.osis).exists():
            print(f"{book.osis}: not settled (no text/{book.usfm}.usfm)")
            continue
        path, by_chapter, counts = write(book.osis)
        summary = ", ".join(f"{k} {v}" for k, v in sorted(counts.items()))
        print(f"→ {path.relative_to(paths.ROOT).as_posix()} ({summary})")
        if with_packets:
            written = packets(book.osis, by_chapter)
            print(f"→ build/audit/{book.osis}/ ({len(written)} packets)")
