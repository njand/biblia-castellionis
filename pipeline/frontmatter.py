"""The Latin front matter (text/FRT.usfm): Ad lēctōrem, the life, the translation, the edition's method, the signs
and the reading list, rendered for every format (PDF, EPUB, site, plain text).

The master uses the USFM introduction markers (\\is1 and \\is2 headings, \\ip paragraphs, \\ipr the signature, \\ili
the reading list, \\tr \\tc1 \\tc2 the table of signs) with \\it …\\it* for italics, and user markers (USFM's \\z…)
for what depends on the edition: \\zvt …\\zvt* is kept only when the selection holds Old Testament books, \\znt
only with the New, \\zboth with both, \\zntonly with the New alone, \\zaponly with the Apocrypha alone (2026-12-19), \\zapoc with the Apocrypha and \\zsong with the Song of Songs (its speakers).
Any other marker stops the build, as in publish.parse."""

import html
import re
import unicodedata
from dataclasses import dataclass, field

from pipeline import latex, paths, publish

PATH = paths.ROOT / "text" / "FRT.usfm"
MARKERS = {"id", "rem", "is1", "is2", "ip", "ipr", "ili", "tr"}
CONDITION = re.compile(r"\\z(vt|nt|both|ntonly|aponly|apoc|song) (.*?)\\z\1\*", re.S)
ITALIC = re.compile(r"\\it (.*?)\\it\*", re.S)


@dataclass
class Block:
    kind: str                                   # is1, is2, ip, ipr, ili, tr
    runs: list = field(default_factory=list)    # [(text, italic)]; for tr, [runs, runs] (the two cells)
    anchor: str = ""                            # is1: the section's id on the site and in the EPUB


def flags(selected):
    vetus = any(book.info.testament == "vetus" and not book.info.apocrypha for book in selected)
    novum = any(book.info.testament == "novum" for book in selected)
    apocrypha = any(book.info.apocrypha for book in selected)
    return {"vt": vetus, "nt": novum, "both": vetus and novum, "ntonly": novum and not vetus,
            "aponly": apocrypha and not vetus and not novum, "apoc": apocrypha,
            "song": any(getattr(book.info, "osis", "") == "Song" for book in selected)}


def resolve(text, on):
    """Keep or drop each conditional span (innermost first, until none is left)."""
    while True:
        new = CONDITION.sub(lambda m: m.group(2) if on[m.group(1)] else "", text)
        if new == text:
            if re.search(r"\\z\w", new):
                raise publish.UsfmError("text/FRT.usfm: an edition marker is not closed or not known")
            return new
        text = new


def tidy(text):
    text = re.sub(r"\s+", " ", text)
    return re.sub(r" (?=[,.;:])", "", text).strip()


def runs(text):
    """'a \\it b\\it* c' → [('a ', False), ('b', True), (' c', False)]."""
    out, at = [], 0
    for match in ITALIC.finditer(text):
        out += [(text[at:match.start()], False), (match.group(1), True)]
        at = match.end()
    out.append((text[at:], False))
    if "\\" in "".join(piece for piece, _ in out):
        raise publish.UsfmError(f"text/FRT.usfm: unknown marker in {text[:60]!r}")
    return [(piece, italic) for piece, italic in out if piece]


def anchor(title):
    plain = publish.strip_macrons(title).lower().replace("æ", "ae").replace("œ", "oe")
    plain = unicodedata.normalize("NFD", plain)
    return re.sub(r"[^a-z]+", "-", "".join(c for c in plain if not unicodedata.combining(c))).strip("-")


def load(selected, path=PATH):
    """[Block] for this selection of books."""
    text = resolve(path.read_text(encoding="utf-8"), flags(selected))
    blocks = []
    for line in text.split("\n"):
        if not line.strip():
            continue
        match = re.match(r"\\(\w+)\s*(.*)$", line)
        if not match or match.group(1) not in MARKERS:
            raise publish.UsfmError(f"text/FRT.usfm: not a front-matter line: {line[:60]!r}")
        kind, rest = match.groups()
        if kind in ("id", "rem"):
            continue
        if kind == "tr":
            cells = re.match(r"\\tc1 (.*?) \\tc2 (.*)$", rest)
            if not cells:
                raise publish.UsfmError(f"text/FRT.usfm: a \\tr needs \\tc1 and \\tc2: {rest[:60]!r}")
            blocks.append(Block("tr", [runs(tidy(cells.group(1))), runs(tidy(cells.group(2)))]))
            continue
        content = tidy(rest)
        if not content:
            continue
        block = Block(kind, runs(content))
        if kind == "is1":
            block.anchor = anchor(content)
        blocks.append(block)
    return blocks


def sections(blocks):
    """[(title, anchor)] of the main headings, for the contents."""
    return [("".join(t for t, _ in block.runs), block.anchor) for block in blocks if block.kind == "is1"]


# ---------------------------------------------------------------- HTML (site and EPUB)

def html_runs(pieces):
    # the marks shown alone ("inter “ ” posuī"): a no-break space, so they never part at a line's end (2026-12-19)
    return "".join(f"<i>{html.escape(t, quote=False)}</i>" if italic else html.escape(t, quote=False)
                   for t, italic in pieces).replace("“ ”", "“\u00a0”")


def contents_html(blocks, href="", filt=lambda text: text):
    """The sections as a row of buttons (the chapter grid's style on the site): the home page and the top of the
    front matter's own page."""
    links = "".join(f'<li><a href="{href}#{key}">{html.escape(filt(label), quote=False)}</a></li>'
                    for label, key in sections(blocks))
    return f'<ul class="chapters partes">{links}</ul>'


def to_html(blocks, level=2):
    """The front matter as HTML: each section's heading at `level`, the reading list's subheadings one below."""
    out, i = [], 0
    while i < len(blocks):
        block = blocks[i]
        if block.kind == "ili" or block.kind == "tr":
            group = []
            while i < len(blocks) and blocks[i].kind == block.kind:
                group.append(blocks[i])
                i += 1
            if block.kind == "ili":
                out.append('<ul class="libri">' + "".join(f"<li>{html_runs(b.runs)}</li>" for b in group) + "</ul>")
            else:
                out.append('<table class="notae">' + "".join(
                    f'<tr><td class="signum">{html_runs(b.runs[0])}</td><td>{html_runs(b.runs[1])}</td></tr>'
                    for b in group) + "</table>")
            continue
        text = html_runs(block.runs)
        if block.kind == "is1":
            out.append(f'<h{level} id="{block.anchor}">{text}</h{level}>')
        elif block.kind == "is2":
            out.append(f"<h{level + 1}>{text}</h{level + 1}>")
        elif block.kind == "ipr":
            out.append(f'<p class="signature">{text}</p>')
        else:
            first = i == 0 or blocks[i - 1].kind not in ("ip",)
            out.append(f'<p class="first">{text}</p>' if first else f"<p>{text}</p>")
        i += 1
    return "\n".join(out)


# ---------------------------------------------------------------- LaTeX (PDF)

GROUP = "Præfātiō"            # the front matter's name, as a book's title (Gaffiot: præfātĭō, a preface)

TEX_COMMANDS = r"""
% The front matter (pipeline/frontmatter.py), set as a book is: its name at the head of its first page in the
% books' own title (\LiberTitulus), that page without a running head, one entry in the contents. The sections run
% on as a book's chapters do, each under a centred heading in small caps, with nothing held back for them: a
% heading is kept with its paragraph's first two lines (\nopagebreak, \clubpenalty), and the signature with the
% paragraph before it. A reading list's subheading needs room for itself and two entries, and no entry stands alone
% at a list's start or end (to_tex; 2026-12-19, a book of the list alone on a page; Nathan). The running heads give
% the front matter's name on every page (Nathan, 2026-11-13).
\newcommand{\PraefatioNomen}{}
\makepagestyle{praefatio}
\makeevenhead{praefatio}{\thepage\hspace{1em}|\hspace{1em}\textsc{\PraefatioNomen}}{}{}
\makeoddhead{praefatio}{}{}{\textsc{\PraefatioNomen}\hspace{0.75em}|\hspace{0.75em}\thepage}
\newcommand{\PraefatioInitium}[1]{\clearpage\thispagestyle{empty}\phantomsection\addcontentsline{toc}{chapter}{#1}%
  \renewcommand{\PraefatioNomen}{#1}\renewcommand{\libernamelong}{#1}\LiberTitulus}
\newcommand{\Praefatio}[1]{\par\vspace{1.25\baselineskip}%
  {\centering\large\scshape #1\par}\nopagebreak\vspace{.6\baselineskip}\noindent\ignorespaces}
\newcommand{\PraefatioMinor}[1]{\par\needspace{4\baselineskip}\medskip{\centering\itshape #1\par}\nopagebreak\smallskip}
\newcommand{\SubscriptioEditoris}[1]{\par\nopagebreak\medskip{\raggedleft\itshape #1\par}}
\newcommand{\LiberLegendus}[1]{\par{\noindent\hangindent=1.5em\hangafter=1 #1\par}}
\newcommand{\IndexTitulus}[1]{\addtocontents{toc}{\protect\IndexSectio{#1}}}
"""


def tex_text(text):
    text = re.sub(r"([&%$#_{}])", r"\\\1", text)
    text = latex.unicode_to_latex(text.replace("~", r"\textasciitilde{}").replace("^", r"\textasciicircum{}"))
    # the marks shown alone ("inter “ ” posuī"): a no-break space between them, so they never part at a line's end
    text = text.replace("`` ''", "``~''")
    return text.replace("ᵃ", r"\textsuperscript{a}")


def tex_runs(pieces):
    return "".join(f"\\textit{{{tex_text(t)}}}" if italic else tex_text(t) for t, italic in pieces)


def to_tex(blocks):
    """The front matter's LaTeX, ready to follow the contents: its title page and entry in the contents, then the
    sections, with no widows or orphans and pages not stretched to the foot (\\raggedbottom; the books are
    \\flushbottom again)."""
    out = [f"\\PraefatioInitium{{{tex_text(GROUP)}}}",
           "\\begingroup\\raggedbottom\\widowpenalty=10000 \\clubpenalty=10000"]
    i = 0
    while i < len(blocks):
        block = blocks[i]
        if block.kind == "tr":
            rows = []
            while i < len(blocks) and blocks[i].kind == "tr":
                rows.append(f"{tex_runs(blocks[i].runs[0])} & {tex_runs(blocks[i].runs[1])} \\\\")
                i += 1
            # The signs as wide as the widest (*oblīquæ* wrapped in a fixed 2.5em, 2026-11-16), never broken; the
            # explanations take the rest of the line, a little apart, as on the site and in the EPUB.
            out.append("\\par\\noindent\\begin{tabularx}{\\textwidth}{@{}l@{\\hspace{1.2em}}X@{}}\n"
                       + "\n".join(rows) + "\n\\end{tabularx}\\par")
            continue
        text = tex_runs(block.runs)
        if block.kind == "is1":
            out.append(f"\\Praefatio{{{text}}}")
        elif block.kind == "is2":
            out.append(f"\\PraefatioMinor{{{text}}}")
        elif block.kind == "ipr":
            out.append(f"\\SubscriptioEditoris{{{text}}}")
        elif block.kind == "ili":
            # no page break after a list's first entry or before its last: none is left alone on a page
            runs_on = i > 0 and blocks[i - 1].kind == "ili"
            second = runs_on and (i < 2 or blocks[i - 2].kind != "ili")
            last = i + 1 == len(blocks) or blocks[i + 1].kind != "ili"
            out.append(("\\nopagebreak" if runs_on and (second or last) else "") + f"\\LiberLegendus{{{text}}}")
        else:
            out.append(text + "\n")
        i += 1
    out.append("\\clearpage\\endgroup\\flushbottom")
    return "\n".join(out) + "\n"


# ---------------------------------------------------------------- plain text

def to_text(blocks):
    out = []
    for block in blocks:
        if block.kind == "tr":
            out.append("".join(t for t, _ in block.runs[0]) + "  " + "".join(t for t, _ in block.runs[1]))
            continue
        text = "".join(t for t, _ in block.runs)
        if block.kind == "is1":
            out += ["", text.upper(), ""]
        elif block.kind == "is2":
            out += ["", text, ""]
        elif block.kind == "ili":
            out.append("- " + text)
        else:
            out += [text, ""]
    return "\n".join(out).strip("\n") + "\n"
