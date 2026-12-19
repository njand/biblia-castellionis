"""LaTeX ↔ USFM: the print LaTeX regenerated from the USFM master (`to_latex`, for pipeline/pdf.py).

The finished chapters were migrated from LaTeX/biblia/**/<slug>.tex to USFM in 2026-11 (decision 10); those
files were removed with the other legacy outputs on 2026-11-11 (decision 13). `to_usfm`, the converter the
migration used, stays for the tests: with `compare` it shows that `to_latex` loses nothing that prints.

  \\Liber[long]{short}             \\id, \\h short, \\toc1 long, \\toc2 short, \\mt1 long (\\\\ → //)
  \\Caput, \\Versus                 \\c N, \\v N (numbered as the LaTeX counts them)
  blank line                       \\p; prose that resumes after poetry without one → \\m
  verse + patverse* + \\indentpattern{…}   \\q1/\\q2/\\q3 lines (indent digit + 1); \\medskip → \\b
  \\emph{…}                         \\qt …\\qt* (closed and reopened at each line and verse)
  ``…'' `…'  \\-                    “…” ‘…’, soft hyphen (U+00AD)

Not carried over (none of it prints): comments, including the commented \\summary{} headings and \\footnote{}s
of Genesis (`comments` lists them), and whether a blank line stood before a poem. A chapter whose \\Caput is
commented out is a draft: it is converted from its commented lines into a separate draft file."""

import difflib
import re

from pipeline import paths, tsv

TEXT = paths.ROOT / "text"
DRAFT = TEXT / "draft"
SOFT_HYPHEN = "\u00ad"
TO_UNICODE = [("``", "“"), ("''", "”"), ("`", "‘"), ("'", "’"), ("\\-", SOFT_HYPHEN)]
FROM_UNICODE = [(char, latex) for latex, char in TO_UNICODE]
POETRY_ENVS = ("verse", "patverse*")
TOKEN = re.compile(r"""
    (?P<blank>\n[ \t]*\n\s*)
  | (?P<cmd>\\(?:Versus|Caput|medskip)\b[ \t]*)
  | (?P<indent>\\indentpattern\{(?P<pattern>\d*)\})
  | (?P<env>\\(?:begin|end)\{(?P<name>[^}]*)\})
  | (?P<newline>\\\\)
  | (?P<empty>\{\})
  | (?P<emph>\\emph\{)
  | (?P<close>\})
  | (?P<text>(?:[^\\{}\n]|\\-|\n(?![ \t]*\n))+)
  | (?P<bad>\\[A-Za-z]+|\\.|\{)
""", re.VERBOSE)


class LatexError(ValueError):
    pass


def usfm_path(book, draft=False):
    return (DRAFT if draft else TEXT) / f"{book.usfm}.usfm"


def strip_comments(source):
    """Drop unescaped `%…`; drop lines that held only a comment, so they never count as blank lines."""
    out = []
    for line in source.splitlines():
        code = re.sub(r"(?<!\\)%.*", "", line)
        if code.strip() or not line.strip():
            out.append(code.rstrip())
    return "\n".join(out)


def comments(source):
    """[(line number, comment)] for comments outside draft chapters: what the USFM does not keep."""
    found, draft = [], False
    for number, line in enumerate(source.splitlines(), 1):
        if re.match(r"\s*%\s*\\Caput\b", line):
            draft = True
        elif re.match(r"\s*\\Caput\b", line):
            draft = False
        match = re.search(r"(?<!\\)%.*", line)
        if match and not draft:
            found.append((number, match.group(0)))
    return found


def split_book(source):
    """(long title, short title, [(chapter number, LaTeX body, is_draft)]). A draft's lines are uncommented."""
    head = re.match(r"\s*\\Liber(?:\[(?P<long>[^\]]*)\])?\{(?P<short>[^}]*)\}", source)
    if not head:
        raise LatexError("no \\Liber[…]{…} at the top of the file")
    pieces = re.split(r"^([ \t]*%?[ \t]*\\Caput\b.*)$", source[head.end():], flags=re.MULTILINE)
    if strip_comments(pieces[0]).strip():
        raise LatexError(f"text before the first \\Caput: {pieces[0].strip()[:60]!r}")
    chapters = []
    for number, (caput, body) in enumerate(zip(pieces[1::2], pieces[2::2]), 1):
        draft = caput.lstrip().startswith("%")
        rest = caput.split("\\Caput", 1)[1]
        if draft:
            body = "\n".join(re.sub(r"^\s*%[ ]?", "", line) for line in body.splitlines())
        chapters.append((number, strip_comments(rest + "\n" + body), draft))
    return head.group("long") or head.group("short"), head.group("short"), chapters


class _Writer:
    """Builds the USFM lines of one chapter from the LaTeX tokens."""

    def __init__(self, where):
        self.where = where
        self.lines = []
        self.pending = "p"            # paragraph marker waiting for content
        self.poetry = False
        self.pattern, self.line_no = [], 0
        self.emph = False             # inside \emph{…}
        self.qt_open = False          # a \qt is open on the current USFM line
        self.verse = 0

    def fail(self, message):
        raise LatexError(f"{self.where}: {message}")

    def materialize(self):
        if self.pending is not None:
            self.lines.append(f"\\{self.pending} ")
            self.pending = None

    def next_poetry_line(self):
        level = self.pattern[self.line_no % len(self.pattern)] + 1 if self.pattern else 1
        self.line_no += 1
        self.pending = f"q{level}"

    def close_qt(self):
        if self.qt_open:
            self.lines[-1] = self.lines[-1].rstrip() + "\\qt*"
            self.qt_open = False

    def add(self, text):
        if not text.strip():
            if self.pending is None and self.lines:
                self.lines[-1] += text
            return
        if self.verse == 0:
            self.fail(f"text before the first \\Versus: {text[:40]!r}")
        self.materialize()
        if self.emph and not self.qt_open:
            self.lines[-1] += "\\qt "
            self.qt_open = True
            text = text.lstrip()
        self.lines[-1] += text

    def verse_mark(self):
        self.verse += 1
        self.close_qt()
        mark = f"\\v {self.verse} "
        if self.pending is not None:
            self.materialize()
            if self.lines[-1].startswith("\\q"):
                self.lines[-1] += mark             # "\q1 \v 2 …": a poetry line that opens with a verse
            else:
                self.lines.append(mark)            # prose: each verse on a line of its own
        elif self.lines and self.lines[-1].startswith("\\q"):
            self.lines[-1] = self.lines[-1].rstrip() + " " + mark
        else:
            self.lines.append(mark)

    def token(self, kind, match):
        value = match.group(0)
        if kind == "empty":
            return                                 # `{}` only keeps two quote marks apart: '{}''
        if kind == "blank":
            if self.poetry:                        # a stanza break; the indent pattern runs on across it
                self.close_qt()
                self.lines.append("\\b")
                if self.pending is None:
                    self.next_poetry_line()
            elif self.pending in (None, "m"):
                self.pending = "p"
        elif kind == "cmd":
            command = value.strip()
            if command == "\\Versus":
                self.verse_mark()
            elif command == "\\medskip":
                if not self.poetry:
                    self.fail("\\medskip outside poetry")
                self.lines.append("\\b")
            else:
                self.fail("\\Caput inside a chapter")
        elif kind == "indent":
            self.pattern = [int(d) for d in match.group("pattern")]
        elif kind == "env":
            name, begin = match.group("name"), value.startswith("\\begin")
            if name not in POETRY_ENVS:
                self.fail(f"unknown environment {name!r}")
            if name == "verse":
                self.close_qt()
                if begin:
                    self.poetry, self.line_no = True, 0
                    self.next_poetry_line()
                else:
                    self.poetry, self.pattern = False, []
                    self.pending = "m"
        elif kind == "newline":
            if not self.poetry:
                self.fail("\\\\ outside poetry")
            self.close_qt()
            self.next_poetry_line()
        elif kind == "emph":
            if self.emph:
                self.fail("nested \\emph")
            self.emph = True
        elif kind == "close":
            if not self.emph:
                self.fail("unbalanced }")
            self.close_qt()
            self.emph = False
        elif kind == "text":
            text = re.sub(r"\s+", " ", value)
            for latex, char in TO_UNICODE:
                text = text.replace(latex, char)
            self.add(text)
        else:
            self.fail(f"unknown command {value!r}")

    def finish(self):
        if self.poetry or self.emph:
            self.fail("chapter ends inside poetry or \\emph")
        return [re.sub(r"\s+", " ", line).strip() for line in self.lines]


def chapter_usfm(body, where):
    """(USFM lines without the \\c line, number of verses) for one chapter's LaTeX body."""
    writer = _Writer(where)
    for match in TOKEN.finditer(body):
        kind = match.lastgroup
        kind = {"pattern": "indent", "name": "env"}.get(kind, kind)
        writer.token(kind, match)
    return writer.finish(), writer.verse


def to_usfm(source, book):
    """(USFM of the live chapters, USFM of the draft chapters or None, {chapter: verses})."""
    long, short, chapters = split_book(source)
    header = [f"\\id {book.usfm} Biblia Sacra ex Sebastiani Castellionis interpretatione", "\\usfm 3.0",
              "\\ide UTF-8", f"\\h {short}", f"\\toc1 {long.replace(chr(92) * 2, ' ')}", f"\\toc2 {short}",
              f"\\mt1 {long.replace(chr(92) * 2, ' // ')}"]
    live, draft, counts = list(header), list(header), {}
    for number, body, is_draft in chapters:
        lines, verses = chapter_usfm(body, f"{book.osis}.{number}")
        counts[number] = verses
        (draft if is_draft else live).extend(["", f"\\c {number}", *lines])
    has_draft = any(is_draft for _, _, is_draft in chapters)
    return "\n".join(live) + "\n", ("\n".join(draft) + "\n") if has_draft else None, counts


# ---------------------------------------------------------------- USFM → LaTeX

HEADER = {"id", "usfm", "ide", "h", "toc1", "toc2", "toc3", "mt", "mt1", "mt2", "mt3", "rem"}
PARAGRAPHS = {"p", "m", "nb", "b", "q1", "q2", "q3", "q4"}
TITLES = {"cd": "Argumentum", "d": "Titulus"}   # chapter summary (verse 0), psalm title: one line each; the commands
                                                # are defined by the generated print LaTeX (pipeline/pdf.py)


def unicode_to_latex(text):
    """Plain text → LaTeX: ’” → '{}'' as in the original, then the quotation marks and soft hyphens."""
    text = re.sub(r"(?<=[“”‘’])(?=[“”‘’])", "{}", text)
    text = re.sub(r"(?<!\\)&", r"\\&", text)           # a bare & (Jer 10:11's Italian) is not a table cell
    for char, latex in FROM_UNICODE:
        text = text.replace(char, latex)
    # Brackets (decision 52): "[" in braces, or after a line's \\ it would be read as \\[<length>] (Matt 6:13);
    # ⟦ ⟧ drawn as two brackets, which the T1 Palatino lacks; ⸢ ⸣ (the longer Greek additions, decision 152) as
    # amssymb's corners, which it lacks too.
    text = text.replace("[", "{[}").replace("]", "{]}")
    text = text.replace("⸢", "\\GraecumIncipit{}").replace("⸣", "\\GraecumDesinit{}")
    return text.replace("⟦", "{[\\kern-.18em[}").replace("⟧", "{]\\kern-.18em]}")


# (with the elision mark ʼ, U+02BC, Heb 3:16's ἀλλʼ: neither Pagella nor GFS Didot has the glyph, and it went missing;
# note_to_latex sets it as ’, its usual form in print, which Didot has; 2026-12-19)
GREEK_RUN = re.compile(r"[Ͱ-Ͽἀ-῿ʼ]+(?:\s+[Ͱ-Ͽἀ-῿ʼ]+)*")
HEBREW_RUN = re.compile(r"[֐-׿יִ-ﭏ]+(?:\s+[֐-׿יִ-ﭏ]+)*")
FOREIGN_RUN = re.compile(f"(?P<grc>{GREEK_RUN.pattern})|(?P<he>{HEBREW_RUN.pattern})")


def note_to_latex(text):
    """A footnote's text → LaTeX: Greek as it is (Unicode) in \\Graece{…}, which sets it in GFS Didot, and Hebrew in
    \\Hebraice{…}, set right to left in Ezra SIL (Exod 40:20; pdf.py ADDITIONS); the rest as unicode_to_latex."""
    out, at = [], 0
    for match in FOREIGN_RUN.finditer(text):
        out.append(unicode_to_latex(text[at:match.start()]))
        out.append(f"\\{'Graece' if match.group('grc') else 'Hebraice'}{{{match.group().replace('ʼ', '’')}}}")
        at = match.end()
    out.append(unicode_to_latex(text[at:]))
    return "".join(out)


FOOTNOTE = re.compile(r"\\f \+ (?:\\fr ([^\\]*?)\s*)?\\ft (.*?)\s*\\f\*")


def _inline(text):
    """[(kind, value)] for a stretch of paragraph content: ("v", 3), ("char", "qt"), ("text", "…"), and
    ("note", (reference, text)) for a footnote `\\f + \\fr 19:24 \\ft …\\f*` (decision 53)."""
    content = []
    while text:
        # An opening marker takes one space after it; the space after a closing one (\qt*) is text.
        match = re.search(r"\\(\+?[a-z]+\d*\*)|\\(\+?[a-z]+\d*)[ ]?", text)
        note = FOOTNOTE.search(text)
        if note and match and note.start() == match.start():
            if note.start():
                content.append(("text", text[:note.start()]))
            content.append(("note", ((note.group(1) or "").strip(), note.group(2).strip())))
            text = text[note.end():]
            continue
        if not match:
            content.append(("text", text))
            break
        if match.start():
            content.append(("text", text[:match.start()]))
        name, text = match.group(1) or match.group(2), text[match.end():]
        if name == "v":
            number, text = re.match(r"(\d+(?:-\d+)?)\s*(.*)", text, re.DOTALL).groups()
            content.append(("v", tsv.parse_number(number)))   # 12-83: a range (Num 7)
        else:
            content.append(("char", name))
    return content


def blocks(usfm):
    """[(marker, content)]: each paragraph-level marker with the content that follows it. Header markers and
    \\c carry their line's text as content."""
    out = []
    for line in usfm.splitlines():
        stripped = line.strip()
        if not stripped:
            continue
        match = re.match(r"\\([a-z]+\d*)(?:\s+(.*)|$)", stripped)
        marker = match.group(1) if match else None
        if marker in HEADER or marker in TITLES or marker in ("c", "cls", "ms", "sp", "qa"):
            out.append((marker, (match.group(2) or "").strip()))
            continue
        if marker in PARAGRAPHS:
            out.append((marker, []))
            stripped = match.group(2) or ""
        elif not out or not isinstance(out[-1][1], list):
            raise LatexError(f"USFM text outside a paragraph: {stripped[:40]!r}")
        elif out[-1][1]:
            stripped = " " + stripped           # a line break inside a paragraph is a space
        for kind, value in _inline(stripped):
            if kind == "char" and value in PARAGRAPHS:
                out.append((value, []))         # a marker inside a line ("… lēgistis? \q1 \qt …") starts a block too
            else:
                out[-1][1].append((kind, value))
    return out


def to_latex(usfm):
    """The book's LaTeX, in the markup of the former LaTeX/biblia (\\Liber, \\Caput, \\Versus, verse/patverse*)."""
    parsed = blocks(usfm)
    header = {marker: content for marker, content in parsed if marker in HEADER}
    titles = [(part.strip(), marker in ("mt2", "mt3")) for marker, content in parsed
              if marker in ("mt", "mt1", "mt2", "mt3") for part in content.split("//")]
    # a minor line under a full-size one is drawn up by the capitals' missing height (\TitulusInfra, preamble.tex)
    long = "".join(("" if index == 0 else "\\TitulusInfra" if minor and not titles[index - 1][1] else "\\\\")
                   + (f"\\TitulusMinor{{{line}}}" if minor else line)
                   for index, (line, minor) in enumerate(titles)) or header.get("h", "")
    short = header.get("h", long)
    out = [f"\\Liber[{long}]{{{short}}}\n"]
    body = [(m, c) for m, c in parsed if m not in HEADER]
    poem, start, stanza, verse = False, True, False, 0
    letter = None         # an acrostic's letter (\qa), set beside the first line after it
    closed_at = None      # where the last \emph{…} closed, while only line breaks and verse numbers follow it
    caput_at, head = None, ""   # where the chapter's \Caput stands in out, and its head (a title, a speaker)

    def caput(verse_first=False):
        """The chapter's \\Caput: its head in [ ], set between the blank line and the numeral, and * when the chapter
        opens in verse, whose first line then sets the numeral (\\NumerusCapitis; preamble.tex)."""
        return f"\n\n\\Caput{'*' if verse_first else ''}{f'[{head}]' if head else ''}\n"

    def close_poem():
        nonlocal poem
        if poem:
            out.append("\n\\end{patverse*}\n\\end{verse}")
            poem = False

    for index, (marker, content) in enumerate(body):
        if marker == "c":
            close_poem()
            head = ""
            if content.strip() == "0":           # Sirach's preface: no numeral (\CaputNullum, preamble.tex)
                out.append("\n\n\\CaputNullum\n")
                caput_at, verse, start = None, 0, True
                continue
            out.append(caput())
            caput_at = len(out) - 1
            verse, start = 0, True
            continue
        if marker in TITLES:                     # printed above the chapter's drop cap
            if caput_at != len(out) - 1 or head:
                raise LatexError(f"\\{marker} must follow \\c directly")
            pieces = []                          # its text, and its footnotes (a psalm title's, 2026-12-03)
            for kind, value in _inline(content):
                if kind == "note":
                    reference, note = value
                    pieces.append(f"\\footnote{{{f'\\textbf{{{reference}}} ' if reference else ''}"
                                  f"{note_to_latex(note)}}}")
                elif kind == "text":
                    pieces.append(unicode_to_latex(value))
            head = f"\\{TITLES[marker]}{{{''.join(pieces).strip()}}}"
            out[-1] = caput()
            continue
        if marker == "ms":                       # a part's heading (the Psalms' LIBER II. …), before its chapter
            close_poem()
            text = re.sub(r"\\\+?[a-z]+\d*\*?\s?", "", content)
            out.append(f"\n\n\\Pars{{{unicode_to_latex(text)}}}")
            continue
        if marker == "sp":                       # a speaker's label (the Song, Castellio's of 1554): its own line
            close_poem()
            text = unicode_to_latex(re.sub(r"\\\+?[a-z]+\d*\*?\s?", "", content))
            if caput_at == len(out) - 1 and not head:   # at a chapter's start: its head, as a psalm title
                head = f"\\Loquens{{{text}}}"
                out[-1] = caput()
            else:
                out.append(f"\n\n\\Loquens{{{text}}}\n")
                start = True                     # the poem or paragraph after it opens without a blank line
            continue
        if marker == "qa":                       # an acrostic's Hebrew letter (Lamentations 1-4): set at the right
            letter = content                     # edge of the next line (2026-12-09: on a line of its own it pushed
            continue                             # the chapter's first line below the numeral)
        if marker == "cls":                      # a letter's subscription, set apart after the last verse
            close_poem()
            text = re.sub(r"\\\+?[a-z]+\d*\*?\s?", "", content)
            out.append(f"\n\n\\Subscriptio{{{unicode_to_latex(text)}}}")
            continue
        if marker == "b":
            out.append("\n\n")                   # a stanza break: the line before it has no \\
            stanza, closed_at = True, None
            continue
        if marker in ("p", "m", "nb"):                # \nb: a chapter that opens mid-sentence (KJV 6:22 | 7:1)
            closed_at = None
            close_poem()
            if not start:
                out.append("\n\n" if marker == "p" else "\n")
        elif not poem:
            closed_at = None                     # a poem opens a new block: a \qt closed before it stays closed
            levels = []
            for later, _ in body[index:]:
                if later in ("b", "qa"):
                    continue
                if not later.startswith("q") or later == "qa":
                    break
                levels.append(str(int(later[1:]) - 1))
            opens = caput_at == len(out) - 1     # the chapter opens in verse: the numeral goes in its first line
            if opens:
                out[-1] = caput(verse_first=True)
            out.append(("" if start else "\n\n") + f"\\indentpattern{{{''.join(levels)}}}\n"
                       "\\begin{verse}\n\\begin{patverse*}\n" + ("\\NumerusCapitis\n" if opens else ""))
            poem = True
        elif not stanza:
            out.append("\\\\\n")
        start = stanza = False
        if letter:                               # at the line's start, so that it stands beside its first line
            out.append(f"\\Littera{{\\Hebraice{{{letter}}}}}")
            letter = None
        for position, (kind, value) in enumerate(content):
            if kind == "v":
                verse += 1
                if value != verse:
                    raise LatexError(f"\\v {value} where verse {verse} was expected")
                verse = value.last                 # a range (\v 12-83) stands for all its verses
                if position and not poem:
                    out[-1] = out[-1].rstrip(" ")
                    out.append("\n")
                out.append(f"\\VersusUsque{{{value.last}}}" if value.is_range else "\\Versus ")   # {83} ends the macro: no space
            elif kind == "note":                    # a footnote: lettered, small type at the foot (preamble)
                reference, text = value
                out.append(f"\\footnote{{{f'\\textbf{{{reference}}} ' if reference else ''}{note_to_latex(text)}}}")
                continue
            elif kind == "char":
                if value not in ("qt", "qt*"):
                    raise LatexError(f"no LaTeX for \\{value}")
                if value == "qt*":
                    closed_at = len(out)
                    out.append("}")
                elif closed_at is not None:
                    out[closed_at] = ""            # \qt was closed only for a line or verse: one \emph{…}
                else:
                    out.append("\\emph{")
                continue
            elif value.strip():
                out.append(unicode_to_latex(value))
            else:
                out.append(value)
                continue
            closed_at = None if kind == "text" else closed_at
    close_poem()
    return "".join(out).rstrip() + "\n"


# ---------------------------------------------------------------- the round trip

NORMAL_TOKEN = re.compile(r"¶| |\\(?:begin|end|indentpattern)\{[^}]*\}|\\[A-Za-z]+\*?|\\\\|\\-|[{}]|[^\s\\{}¶]+")


def normalize(latex):
    """What prints, as a list of tokens: comments and `{}` dropped, whitespace collapsed, each \\indentpattern written
    out to one digit per line of its poem, blank lines before a poem or after \\Caput dropped, and two
    \\emph{…} that meet across a line break or a verse number joined into one (they print the same)."""
    latex = strip_comments(latex).replace("{}", "")

    def expand(match):
        digits, poem = match.group(1), match.group(2)
        lines = poem.count("\\\\") + len(re.findall(r"\n[ \t]*\n", poem)) + 1     # stanza breaks end lines too
        return "\\indentpattern{" + ((digits * lines)[:lines] if digits else "") + "}" + poem

    latex = re.sub(r"\\indentpattern\{(\d*)\}(.*?\\end\{verse\})", expand, latex, flags=re.DOTALL)
    latex = re.sub(r"\n[ \t]*\n\s*(?=\\indentpattern)", "\n", latex)
    latex = re.sub(r"(\\Caput)\s+", r"\1\n", latex)
    latex = re.sub(r"\n[ \t]*\n\s*", "¶", latex)
    # Spaces are kept as tokens, except where TeX ignores them: after a command word or \\, and before \\, a
    # paragraph end or an environment.
    tokens = NORMAL_TOKEN.findall(re.sub(r"\s+", " ", latex).strip())
    command = lambda token: token == "¶" or re.match(r"\\[A-Za-z\\]", token) is not None
    tokens = [token for i, token in enumerate(tokens)
              if token != " " or not (i and command(tokens[i - 1]) or i + 1 < len(tokens) and
                                      (tokens[i + 1] in ("\\\\", "¶") or tokens[i + 1].startswith(("\\begin", "\\end", "\\indentpattern"))))]
    out = []
    for token in tokens:
        if token == "{" and out[-1:] == ["\\emph"]:
            back = len(out) - 2
            while back >= 0 and out[back] in ("\\\\", "\\Versus", " "):
                back -= 1
            if back >= 0 and out[back] == "}":
                del out[back]
                out.pop()
                continue
        out.append(token)
    while out and out[-1] == "¶":
        out.pop()
    return out


def compare(original, regenerated):
    """[(original tokens, regenerated tokens, context)] for every place where the two differ."""
    a, b = normalize(original), normalize(regenerated)
    diffs = []
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if tag != "equal":
            diffs.append((a[i1:i2], b[j1:j2], " ".join(a[max(0, i1 - 6):i1])))
    return diffs, len(a)


def live_latex(source):
    """The book's LaTeX with its draft chapters (commented-out \\Caput onward) removed."""
    return re.split(r"^[ \t]*%[ \t]*\\Caput\b", source, maxsplit=1, flags=re.MULTILINE)[0]


def draft_latex(source):
    """The book's draft chapters, uncommented, under the \\Liber line (to compare with the draft USFM)."""
    head = source.split("\n", 1)[0]
    _, _, chapters = split_book(source)
    return head + "\n" + "".join(f"\n\\Caput{body}\n" for _, body, draft in chapters if draft)
