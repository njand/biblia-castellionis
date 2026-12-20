"""The print PDF: build/pdf/<stem>.tex, generated from the USFM master, compiled with LuaLaTeX (else Tectonic or
pdfLaTeX; `engine`) when a TeX install is on the PATH (scripts/install-texlive.sh installs one).

The preamble is pipeline/templates/preamble.tex (memoir, A5, each book in two balanced columns, lettrine drop
caps, running heads giving the first verse on a verso, the last on a recto, \\Liber, \\Caput, \\Versus, \\FinisLibri), with
templates/title.tex inlined so the file stands alone. After the last book comes a page listing the Wikisource
pages and revisions used (`sources`). Each book's body is `latex.to_latex`, the same conversion the migration's round trip proved lossless. Added after the preamble: the commands for a
chapter summary (\\Argumentum) and a psalm title (\\Titulus), ȳ for inputenc, and the title and colophon pages. The
front matter (text/FRT.usfm, pipeline/frontmatter.py) follows the contents, in one column with roman page numbers."""

import pathlib
import re
import shutil
import subprocess

from pipeline import books, frontmatter, latex, paths, publish

MAIN = paths.ROOT / "pipeline" / "templates" / "preamble.tex"
TITLE = paths.ROOT / "pipeline" / "templates" / "title.tex"

ADDITIONS = r"""
% ---- added by pipeline/pdf.py (generated; never edit this file by hand)
\usepackage{iftex}
\ifPDFTeX\else
  % LuaLaTeX (the engine used: microtype then stretches or shrinks the letters up to 2% to even the spacing) or
  % XeTeX (Tectonic): Unicode fonts; TeX Gyre Pagella is the free Palatino
  \usepackage{fontspec}
  \setmainfont{texgyrepagella}[Extension=.otf, UprightFont=*-regular, BoldFont=*-bold,
    ItalicFont=*-italic, BoldItalicFont=*-bolditalic]
  % The footnotes' Greek in GFS Didot (the Greek Font Society's, OFL), whose Latin is Palatino's kin
  \newfontfamily\GraecaFont{GFSDidot}[Extension=.otf, Scale=MatchLowercase]
  \renewcommand{\Graece}[1]{{\GraecaFont #1}}
  % The footnotes' Hebrew in Ezra SIL (OFL; pipeline/fonts/castellio-hebrew.ttf, copied beside the .tex), right to
  % left; under LuaLaTeX shaped by HarfBuzz, which places the vowel points
  \ifLuaTeX
    \newfontfamily\HebraeaFont{castellio-hebrew}[Path=./, Extension=.ttf, Script=Hebrew, Renderer=HarfBuzz,
      Scale=MatchLowercase]
    \renewcommand{\Hebraice}[1]{\mbox{\HebraeaFont\textdir TRT #1}}
  \else
    \newfontfamily\HebraeaFont{castellio-hebrew}[Path=./, Extension=.ttf, Script=Hebrew, Scale=MatchLowercase]
    \TeXXeTstate=1
    \renewcommand{\Hebraice}[1]{\mbox{\HebraeaFont\beginR #1\endR}}
  \fi
  \usepackage{newunicodechar}        % Pagella has no precomposed ȳ: y with a macron accent
  \newunicodechar{ȳ}{\=y}
  \newunicodechar{Ȳ}{\=Y}
\fi
\ifPDFTeX
  \DeclareUnicodeCharacter{0232}{\=Y}
  \DeclareUnicodeCharacter{0233}{\=y}
\fi
% Latin hyphenation (classical patterns, which know the macron vowels): without it the A5 measure gave 186
% overfull lines in the Gospels, with it 16, and with \emergencystretch 3. babel would rename the contents to
% "Index": the preamble's own heading is put back.
\usepackage[classiclatin]{babel}
\let\CastellioContentsname\contentsname
\AtBeginDocument{\let\contentsname\CastellioContentsname}
% Fewer hyphens (2026-11-12, measured on the whole Bible with Tectonic): babel's Latin allows a break two letters
% from either end of a word (de-inde, lo-quuntur), and 40% of the column lines ended in a hyphen, up to 13 in a row.
% At least three letters on each side, a moderate cost per hyphen and a high one for two in a row: 24%, at most 7,
% the spacing a little looser (set as the document begins, after babel has set its own minimums). Under LuaLaTeX,
% whose font expansion takes up the slack, the cost per hyphen is raised from 300 to 2000 (Nathan, 2026-11-14): 14% of the lines end in
% a hyphen, a little looser than at 1000, far tighter than Tectonic (engine() below; HUMAN.md has the numbers).
\setlength{\emergencystretch}{3em}
\AtBeginDocument{\lefthyphenmin=3 \righthyphenmin=3 \hyphenpenalty=2000 \exhyphenpenalty=2000
  \doublehyphendemerits=300000 }
\urlstyle{same}                     % web addresses in the text face, not typewriter type
% A chapter's heads, set by \Caput[…] between its blank line and its numeral (preamble.tex), which spaces them
\newcommand{\Argumentum}[1]{{\small\itshape #1\par}}
\newcommand{\Titulus}[1]{{\itshape #1\par}}
\newcommand{\Pars}[1]{\par\bigskip{\centering\scshape #1\par}\nobreak\medskip\global\PostPartemtrue}
\newcommand{\Loquens}[1]{\ifInCapite\else\par\smallskip\fi{\noindent\small\scshape #1\par}\ifInCapite\else\nobreak\fi}
% An acrostic's letter (Lamentations 1-4), at the column's right edge beside the first line of its stanza: set
% after that line by \vadjust, in a box of no height raised to the line's baseline (the line given a strut's depth
% by an invisible rule, so the raise is exact), so the line keeps its place and length however it breaks
% (2026-12-09; on a line of its own it pushed the chapter's first line below the numeral, and at the line's end it
% fell on the line's last part, or on a line by itself, in the columns). Not before the line (\vadjust pre): a
% column could break between the letter and its line (Lamentations 2:11's letter alone at a column's foot), and a
% column opening with the letter's box set its first line a line's space too low, \topskip measured from the box.
\newcommand{\Littera}[1]{\leavevmode\vrule width0pt height0pt depth\dp\strutbox
  \vadjust{\hbox to\hsize{\hfil\smash{\raise\dp\strutbox\hbox{\small #1}}}}}
\newcommand{\Subscriptio}[1]{\par\medskip{\small\itshape\noindent #1\par}}
"""


# The print edition (2026-11-14): the same book, laid out for binding, written to build/print/ and never offered on
# the site or attached to a release (those take build/pdf/). A perfect-bound book needs a wider inside margin the
# thicker it is; the screen PDF keeps the preamble's 0.5in inside, 0.6in outside. KDP's minimum inside margin by
# page count (its paperback guidelines; other printers' differ, so check the one used):
GUTTERS = ((150, "0.375in"), (300, "0.5in"), (500, "0.625in"), (700, "0.75in"), (828, "0.875in"))
PRINT_GUTTER = "0.875in"        # the widest: safe for any page count a paperback allows
PRINT_OUTER = "0.5in"


def print_layout(gutter=PRINT_GUTTER, outer=PRINT_OUTER):
    """The print edition's additions: the inside margin widened, the layout fixed again to whole lines (the line
    spacing is already set), and the links unboxed and uncoloured."""
    return rf"""
% ---- the print edition (build/print/): margins for binding
\setlrmarginsandblock{{{gutter}}}{{{outer}}}{{*}}
\checkandfixthelayout[lines]
\hypersetup{{hidelinks}}
"""


def gutter_for(pages):
    """KDP's minimum inside margin for a book of `pages` pages; None past its paperback limit."""
    return next((gutter for limit, gutter in GUTTERS if pages <= limit), None)


def preamble():
    """The preamble (up to any \\begin{document}), with \\input{title.tex} replaced by the file's text."""
    main = MAIN.read_text(encoding="utf-8")
    head = main.split("\\begin{document}", 1)[0]
    title = TITLE.read_text(encoding="utf-8")
    return head.replace("\\input{title.tex}", title.rstrip() + "\n")


def tex_escape(text):
    text = re.sub(r"([&%$#_{}])", r"\\\1", text)
    return latex.unicode_to_latex(text.replace("~", r"\textasciitilde{}").replace("^", r"\textasciicircum{}"))


def colophon(selected):
    """The title page's verso: the edition, its bases, editor and licence, the credit, and a link to the list of
    Wikisource pages and revisions (decision 54: no longer printed on a last page)."""
    info = publish.credits(selected)
    wikisource = info["wikisource"]

    def link(url):
        # Each address starts a line of its own and is printed without "https://", so it is never split (a full
        # \url broke after "https:", 2026-11-12); the link itself keeps the whole address.
        return rf"\\\href{{{url}}}{{\nolinkurl{{{publish.short_url(url)}}}}}"

    sblgnt = (f"\n\\medskip\n{tex_escape(info['sblgnt'])}\n{link(info['sblgnt_url'])}\n" if info["sblgnt"] else "")
    return rf"""\newpage
\vspace*{{\fill}}
{{\footnotesize\raggedright
{tex_escape(info["about"])}

\medskip
{tex_escape(info["bases"])}

\medskip
{tex_escape(info["edited"])}

\medskip
{tex_escape(info["licence"])}
{link(info["licence_url"])}

\medskip
{tex_escape(wikisource)} {tex_escape(info["wikisource_list_lead"])}
{link(info["wikisource_list_url"])}
{sblgnt}
\medskip
{tex_escape(info["source_lead"])}
{link(info["repository"])}
\par}}
"""


def page_name(url):
    """The page's name under the work: …/Biblia_Sacra_interprete_Sebastiano_Castellione/Evangelium_auctore_Marco
    → "…/Evangelium auctore Marco"."""
    return "…/" + url.rsplit("/", 1)[-1].replace("_", " ")


# Where a book's loosening (preamble.tex, \FinisPrope … \FinisDesine) begins and ends, as letters of its LaTeX before
# the end (a page of two columns holds some 3,800): from about two pages before it to a third of a page,
# so a last page that would hold only a few lines gets more, and its own paragraphs keep their spacing.
TAIL = (8000, 1500)
# Where a book still short once loosened may first have its verse lines split between columns (\FinisFinde): about a
# page before its end, to the end.
SPLIT = 3800
# An opening quotation mark that ends a verse, before the next verse's number (Lev 4:1 "inquit, “"): TeX could break
# the line there and leave the mark at its end (Nathan, 2026-12-19). It is set after that number, against the word it
# opens ("inquit, ²“sī quis"), as Bibles set it: kept where the USFM puts it, with the space unbreakable, it stood
# apart from its word ("inquit, “ ²sī"; Nathan, 2026-12-20).
OPENING_QUOTE = re.compile(r"(``|`)\n(\\Versus(?:Usque\{[^}]*\})?) ?")


def book_latex(body):
    """A book's LaTeX (latex.to_latex) for the PDF: no line ends with an opening quotation mark, and \\FinisPrope and
    \\FinisDesine at the paragraph breaks TAIL before its end, \\FinisFinde at the one SPLIT before it (or its
    first, after \\Liber, in a short book)."""
    body = OPENING_QUOTE.sub(r"\n\2\1", body)
    breaks = [match.start() for match in re.finditer(r"\n\n", body)]

    def before(letters):
        return next((at for at in reversed(breaks) if len(body) - at >= letters), breaks[0] if breaks else len(body))

    marks = sorted([(before(TAIL[0]), 0, "\\FinisPrope"), (before(SPLIT), 1, "\\FinisFinde"),
                    (before(TAIL[1]), 2, "\\FinisDesine")])
    out, at = [], 0
    for position, _, mark in marks:
        out += [body[at:position], "\n" + mark]
        at = position
    return "".join(out) + body[at:]


def document(selected, title, version, gutter=None, loosen=(), split=(), split_wide=()):
    """The whole .tex file; with `gutter` (an inside margin, e.g. "0.875in"), the print edition. `loosen`: the numbers
    (in order, from 1) of the books whose last page is to be given more lines (preamble.tex, \\LiberLaxandus);
    `split`: those, still short once loosened, whose last verse lines may be split between columns (\\LiberFindendus);
    `split_wide`: those still short even so, the same over their loosened stretch (\\LiberLateFindendus)."""
    parts = [preamble(), ADDITIONS, print_layout(gutter) if gutter else "", frontmatter.TEX_COMMANDS,
             "".join(f"\\LiberLaxandus{{{number}}}\n" for number in sorted(loosen)),
             "".join(f"\\LiberFindendus{{{number}}}\n" for number in sorted(split)),
             "".join(f"\\LiberLateFindendus{{{number}}}\n" for number in sorted(split_wide)),
             "\\begin{document}\n\\frontmatter\n\n\\begin{titlingpage}\n\\titleM\n",
             "{\\centering"                       # the selection's name, unless it is the title proper again
             + ("" if title == "Biblia Sacra" else f"\\Large {tex_escape(title)}\\par\\medskip")
             + (f"{{\\small {tex_escape(version)}}}\\par" if version else "") + "}\n",
             colophon(selected), "\\end{titlingpage}\n",       # the colophon on the title page's verso
             # the contents carry no running head on any of their pages
             "\n\\pagestyle{empty}\n\\tableofcontents*\n\\clearpage\n",
             # the front matter (text/FRT.usfm), in one column, roman page numbers, before the first book
             "\\pagestyle{praefatio}\n", frontmatter.to_tex(frontmatter.load(selected)),
             "\\clearpage\n\\pagestyle{plain}\n\n\\mainmatter\n"]
    sections = {book.info.section for book in selected}
    if len(sections) == 1:       # the books grouped under their section in the contents, as the front matter is
        parts.append(f"\\IndexTitulus{{{books.SECTIONS[next(iter(sections))]}}}\n")
    current = None
    for book in selected:       # the Apocrypha a section of their own between the Testaments (decision 55)
        if len(sections) > 1 and book.info.section != current:
            current = book.info.section
            parts.append("\n\\book{" + books.SECTIONS[current] + "}\n")
        usfm = latex.usfm_path(book.info).read_text(encoding="utf-8")
        parts.append(f"\n% ---- {book.info.osis}: generated from text/{book.info.usfm}.usfm\n")
        parts.append(book_latex(latex.to_latex(usfm)))
        parts.append("\\FinisLibri\n")                  # closes the book's columns (preamble.tex)
        # (no pointers to the KJV's Apocrypha passages, as on the site and in the EPUB: the contents list what the
        # volume holds, in order, and such an entry read as part of the book above it; Nathan, 2026-12-20)
    parts.append("\n\\end{document}\n")
    return "".join(parts)


def tex_errors(log_path, output, limit=40):
    """The lines that say why TeX stopped, for the build's own output (CI keeps no log file): each `! …` error with
    the two lines after it, and Tectonic's `error:` lines; else the output's last lines."""
    text = log_path.read_text(encoding="utf-8", errors="replace") if log_path.exists() else ""
    lines = (text or output).splitlines()
    picked = []
    for index, line in enumerate(lines):
        if line.startswith("!") or line.lower().startswith("error:"):
            picked += lines[index:index + 3]
    picked += [line for line in output.splitlines() if line.lower().startswith("error")]
    picked = picked or (text or output).splitlines()[-limit:]
    return "\n".join("    " + line for line in picked[:limit])


def engine(name):
    """The commands that compile <name>.tex, by the first engine on the PATH: LuaLaTeX (twice, for the contents
    and running heads), whose font expansion (microtype) evens the narrow columns' spacing; else Tectonic (XeTeX:
    protrusion only); else pdfLaTeX, with the preamble's own Palatino and TeX Greek fonts. Measured 2026-11-12 on
    the whole Bible (HUMAN.md): Tectonic, 23.9% of the column lines ending in a hyphen, 962 underfull, 4 overfull;
    LuaLaTeX with the same settings 21.4%, 157, 0; hyphen penalty 1000, 17.3%, 215, 0; 2000 (now), 13.7%, 241, 0."""
    lualatex, tectonic = shutil.which("lualatex"), shutil.which("tectonic")
    latexmk, pdflatex = shutil.which("latexmk"), shutil.which("pdflatex")
    flags = ["-interaction=nonstopmode", "-halt-on-error"]
    if lualatex:
        return [[lualatex, *flags, name]] * 2
    if tectonic:        # a single-file TeX engine (XeTeX); fetches the packages it needs on first use
        return [[tectonic, "--keep-logs", "--keep-intermediates", name]]
    if latexmk:
        return [[latexmk, "-pdf", *flags, name]]
    if pdflatex:
        return [[pdflatex, *flags, name]] * 2
    return []


SHORT_END = re.compile(r"^Finis brevis: (\d+) (.*?) \((not )?loosened\)", re.MULTILINE)


def compile_tex(commands, folder, stem):
    """Run TeX until the contents settle (at most four runs): the first run's contents are empty, so its page is
    shorter, and the front matter's roman page numbers would stay one short (found 2026-11-13: "ii" for "iii").
    Returns an error message, or None."""
    toc, previous, runs = folder / f"{stem}.toc", None, 0
    while True:
        command = commands[0] if runs < len(commands) else commands[-1]
        result = subprocess.run(command, cwd=folder, capture_output=True, text=True, encoding="utf-8",
                                errors="replace")
        runs += 1
        if result.returncode:
            return (f"TeX failed (exit {result.returncode}); see {folder / (stem + '.log')}\n"
                    + tex_errors(folder / f"{stem}.log", result.stdout + result.stderr))
        current = toc.read_text(encoding="utf-8", errors="replace") if toc.exists() else None
        if (runs >= len(commands) and current == previous) or runs >= 4 or len(commands) == 1 and runs == 1:
            return None
        previous = current


def write(selected, folder, stem, title, version, compile_pdf=True, gutter=None):
    """Write <stem>.tex; compile it if TeX is installed. Returns [paths and messages]. `gutter`: the print edition,
    with that inside margin (build/print/). A book whose last page holds only a few lines once the runs have settled
    is loosened, and the file compiled again (preamble.tex, \\FinisMetire); one still short then has its last verse
    lines (about a page's) let split between columns, and the file is compiled until its contents settle (the book
    may lose its last page, and the books after it move up); one short even so, those of its loosened stretch; one
    short after that is reported."""
    folder.mkdir(parents=True, exist_ok=True)
    tex = folder / f"{stem}.tex"
    tex.write_text(document(selected, title, version, gutter), encoding="utf-8", newline="\n")
    shutil.copyfile(paths.ROOT / "pipeline" / "fonts" / "castellio-hebrew.ttf", folder / "castellio-hebrew.ttf")
    made = [tex]
    if not compile_pdf:
        return made
    commands = engine(tex.name)
    if not commands:
        return made + ["no TeX install found (lualatex, tectonic or pdflatex): the LaTeX is written, the PDF is not"]
    log_path = folder / f"{stem}.log"
    error = compile_tex(commands, folder, stem)
    if error:
        return made + [error]
    short = SHORT_END.findall(log_path.read_text(encoding="utf-8", errors="replace"))
    if short:       # the same pages, but for the loosened books' last ones: the contents stay as they are
        tex.write_text(document(selected, title, version, gutter, {int(number) for number, _, _ in short}),
                       encoding="utf-8", newline="\n")
        error = compile_tex(commands[-1:], folder, stem)
        if error:
            return made + [error]
    loosened = {int(number) for number, _, _ in short}
    split = SHORT_END.findall(log_path.read_text(encoding="utf-8", errors="replace"))
    wide = []
    if split:
        numbers = {int(number) for number, _, _ in split}
        tex.write_text(document(selected, title, version, gutter, loosened, numbers), encoding="utf-8", newline="\n")
        error = compile_tex(commands[-1:] * 2, folder, stem)
        if error:
            return made + [error]
        wide = SHORT_END.findall(log_path.read_text(encoding="utf-8", errors="replace"))
        if wide:
            tex.write_text(document(selected, title, version, gutter, loosened, numbers,
                                    {int(number) for number, _, _ in wide}), encoding="utf-8", newline="\n")
            error = compile_tex(commands[-1:] * 2, folder, stem)
            if error:
                return made + [error]
    made.append(folder / f"{stem}.pdf")
    log = log_path.read_text(encoding="utf-8", errors="replace")
    overfull = len(re.findall(r"^Overfull \\hbox", log, re.MULTILINE))
    underfull = len(re.findall(r"^Underfull \\hbox", log, re.MULTILINE))
    missing = len(re.findall(r"Missing character", log))
    made.append(f"{overfull} overfull lines, {underfull} underfull, {missing} missing characters (from {stem}.log; "
                f"{pathlib.Path(commands[0][0]).stem})")
    if short:
        made.append("last page loosened, being short: " + ", ".join(name for _, name, _ in short))
    if split:
        made.append("last verse lines let split between columns, being short still: "
                    + ", ".join(name for _, name, _ in split))
    if wide:
        made.append("... over the whole loosened stretch, being short even so: " + ", ".join(name for _, name, _ in wide))
    still = [name for _, name, _ in SHORT_END.findall(log)]
    if still:       # a book's last page still holding only a few lines (preamble.tex, \FinisMetire)
        made.append("last page still short: " + ", ".join(still))
    pages = re.search(r"Output written on .*?\((\d+) pages?", log, re.DOTALL)
    if gutter and pages:
        count = int(pages.group(1))
        needed = gutter_for(count)
        made.append(f"{count} pages, inside margin {gutter}; KDP asks for at least "
                    + (f"{needed} (--gutter to change)" if needed else "… nothing: past its 828-page paperback limit"))
    return made
