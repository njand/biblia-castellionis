"""EPUB 3 (with an NCX for older readers and Kindle), following epub-kit's package layout: a title page, the
front matter (text/FRT.usfm, pipeline/frontmatter.py), one XHTML file per book with an anchor at each chapter's
drop cap, a colophon, nav.xhtml and toc.ncx nested book → chapter. Plain CSS, no script, no web fonts: Kindle-friendly.

The zip is reproducible apart from dcterms:modified: fixed file times, mimetype first and stored."""

import html
import uuid
import zipfile

from pipeline import books, frontmatter, publish, site

FIXED_ZIP_TIME = (2000, 1, 1, 0, 0, 0)

CSS = """body { font-family: serif; line-height: 1.45; margin: 0 .3em; }
h1 { font-weight: normal; text-align: center; font-variant: small-caps; margin: 1.5em 0 1em; line-height: 1.3; }
h1 span.mt1, h1 span.mt2 { display: block; }
h1 span.mt2 { font-size: .55em; letter-spacing: .06em; }
p { margin: 0; text-indent: 1.2em; text-align: justify; }
p.first, p.m, p.nb { text-indent: 0; }
p.argumentum { font-style: italic; text-indent: 0; margin: 1em 0 .5em; }
p.cls { font-style: italic; text-indent: 0; font-size: .9em; margin-top: 1em; }
sup.fn { font-size: .6em; line-height: 0; font-style: italic; }
sup.fn a { text-decoration: none; }
aside.fn { font-size: .8em; margin: .2em 0 0; }
aside.fn p { text-indent: 0; margin: 0; }
p.d { font-style: italic; text-indent: 0; margin: .5em 0; }
span.qa { float: right; font-size: 1.05em; line-height: 1.2; margin-left: .8em; opacity: .75; }
p.sp { text-indent: 0; font-variant: small-caps; letter-spacing: .04em; font-size: .9em; margin: .8em 0 .1em; }
p.ms { text-align: center; text-indent: 0; font-variant: small-caps; letter-spacing: .06em; margin: .5em 0 1em; }
div.poem { margin: .4em 0; }
div.q1, div.q2, div.q3 { margin-left: 2em; text-indent: -1em; }
div.q2 { margin-left: 3.5em; }
div.q3 { margin-left: 5em; }
div.b { height: .6em; }
div.poem > div.b:first-child, div.poem > div.b:last-child { display: none; }   /* at a poem's edge its margin is the space, as on the site */
span.c { float: left; font-size: 3em; line-height: .9; margin: .05em .12em 0 0; }
/* A chapter that opens in verse: the numeral stands before the poem's first line, at the column's edge as in prose,
   and each line beside it starts .12em clear of it, the lines' -1em first-line indent made up in the numeral's margin
   (in em of the numeral, a third of the text's). It had stood inside the first line, whose indent pulled that line
   and the next into it (Psalm 148). */
div.poem > span.c { margin-right: .4533em; }
div.chapter { clear: both; margin-top: .8em; }
sup.v { font-size: .6em; line-height: 0; vertical-align: super; }
i.qt { font-style: italic; }
.title { text-align: center; margin-top: 30%; }
.title .series { font-size: 2em; font-variant: small-caps; text-indent: 0; text-align: center; }
.title p { text-indent: 0; text-align: center; margin: .4em 0; }
.colophon p { text-indent: 0; text-align: left; margin: .6em 0; font-size: .85em; }
.colophon ul { font-size: .85em; }
.praefatio h2 { font-size: 1.05em; font-weight: normal; font-variant: small-caps; letter-spacing: .04em;
  text-align: center; margin: 1.6em 0 .6em; }
.praefatio h3 { font-size: 1em; font-weight: normal; font-style: italic; text-align: center; margin: 1em 0 .4em; }
.praefatio p.signature { text-align: right; font-style: italic; text-indent: 0; margin-top: .8em; }
.praefatio table { border-collapse: collapse; margin: .4em 0; }
.praefatio td { vertical-align: top; padding: .15em .8em .15em 0; }
.praefatio td.signum { white-space: nowrap; }
.praefatio ul.libri { list-style: none; padding-left: 1.5em; margin: .3em 0; }
.praefatio ul.libri li { text-indent: -1.5em; margin: .2em 0; }
"""


def xhtml(title, body, lang="la"):
    return f"""<?xml version="1.0" encoding="utf-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" xml:lang="{lang}" lang="{lang}">
<head>
<meta charset="utf-8"/>
<title>{html.escape(title)}</title>
<link rel="stylesheet" type="text/css" href="style.css"/>
</head>
<body>
{body}
</body>
</html>
"""


def book_xhtml(book):
    parts = [site.title_h1(book)]
    for chapter in book.chapters:
        parts.append(f'<div class="chapter">\n'
                     + site.chapter_html(chapter, lambda n, c=chapter.number: f"c{c}v{n}", f"c{chapter.number}",
                                         verse_link=False)
                     + "\n</div>")
    return xhtml(book.short, "\n".join(parts))


def title_xhtml(title, version):
    edition = f'<p>{site.esc(version)}</p>' if version else ""
    return xhtml(title, f"""<div class="title">
<p class="series">Biblia Sacra</p>
<p>ex</p>
<p>{site.esc("Sēbastiānī Castelliōnis")}</p>
<p>{site.esc("interpretātiōne")}</p>
<p>&#160;</p>
<p>{site.esc(title)}</p>
{edition}
</div>""")


def colophon_xhtml(selected):
    info = publish.credits(selected)

    def link(url):                      # on a line of its own, shown without "https://"
        return f'<br/><a href="{html.escape(url)}">{site.esc(publish.short_url(url))}</a>'

    return xhtml(info["title"], f"""<div class="colophon">
<h1>{site.esc(info["title"])}</h1>
<p>{site.esc(info["about"])}</p>
<p>{site.esc(info["bases"])}</p>
<p>{site.esc(info["edited"])}</p>
<p>{site.esc(info["licence"])}{link(info["licence_url"])}</p>
<p>{site.esc(info["wikisource"])}</p>
<p>{site.esc(info["wikisource_list_lead"])}{link(info["wikisource_list_url"])}</p>
{f'<p>{site.esc(info["sblgnt"])}{link(info["sblgnt_url"])}</p>' if info["sblgnt"] else ""}
<p>{site.esc(info["source_lead"])}{link(info["repository"])}</p>
</div>""")


def praefatio_xhtml(blocks):
    """The front matter (text/FRT.usfm), one file: its name as a book's title (h1), its sections h2."""
    name = frontmatter.GROUP
    return xhtml(name, f'<h1>{site.esc(name)}</h1>\n'
                       f'<div class="praefatio">\n{frontmatter.to_html(blocks, level=2)}\n</div>')


def sections(selected):
    """The books grouped by section, as the site's index and the PDF's contents (decision 55): [(name, [(index,
    book)])], index the book's file number (book<index>.xhtml); one group with no name when all are of one section."""
    indexed = list(enumerate(selected, 1))
    keys = list(dict.fromkeys(book.info.section for book in selected))
    if len(keys) < 2:
        return [(None, indexed)]
    return [(books.SECTIONS[key], [(index, book) for index, book in indexed if book.info.section == key])
            for key in keys]


def pars_targets(selected):
    """{the osis of the book an entry follows: [(title, href)]}: the passages of canonical books that the KJV prints in
    its Apocrypha, as pointers to where Castellio set them (decision 152)."""
    index_of = {book.info.osis: index for index, book in enumerate(selected, 1)}
    out = {}
    for after, found in books.partes(selected).items():
        for pars, host in found:
            _, chapter, verse = pars.verses[0].split(".")
            out.setdefault(after, []).append(
                (pars.title, f"book{index_of[host.info.osis]}.xhtml#c{chapter}v{verse}"))
    return out


def nav_xhtml(selected, front=()):
    items = []
    targets = pars_targets(selected)
    for name, group in sections(selected):
        entries = []
        for index, book in group:
            chapters = "".join(f'<li><a href="book{index}.xhtml#c{c.number}">{c.number}</a></li>'
                               for c in book.chapters)
            entries.append(f'<li><a href="book{index}.xhtml">{site.esc(book.short)}</a><ol>{chapters}</ol></li>')
            entries.extend(f'<li><a href="{href}"><i>{site.esc(title)}</i></a></li>'
                           for title, href in targets.get(book.info.osis, ()))
        if name:                                        # the section links to its first book
            items.append(f'<li><a href="book{group[0][0]}.xhtml">{site.esc(name)}</a><ol>{"".join(entries)}</ol></li>')
        else:
            items.extend(entries)
    return xhtml("Index", f"""<nav epub:type="toc" id="toc">
<h1>Index</h1>
<ol>
<li><a href="title.xhtml">{site.esc("Titulus")}</a></li>
{f'<li><a href="praefatio.xhtml">{site.esc(frontmatter.GROUP)}</a><ol>' + "".join(f'<li><a href="praefatio.xhtml#{key}">{site.esc(label)}</a></li>' for label, key in front) + "</ol></li>" if front else ""}
{chr(10).join(items)}
<li><a href="colophon.xhtml">{site.esc(publish.credits(selected)["title"])}</a></li>
</ol>
</nav>
<nav epub:type="landmarks" id="landmarks" hidden="hidden">
<ol>
<li><a epub:type="titlepage" href="title.xhtml">Titulus</a></li>
<li><a epub:type="bodymatter" href="book1.xhtml">{site.esc(selected[0].short)}</a></li>
</ol>
</nav>""")


def ncx(selected, uid, title, front=()):
    points, order, ids = [], 0, 0
    played = {}         # a target already listed keeps its playOrder (epubcheck RSC-005: a section and its first book)

    def point(label, src, children=""):
        nonlocal order, ids
        ids += 1
        if src not in played:
            order += 1
            played[src] = order
        return (f'<navPoint id="np{ids}" playOrder="{played[src]}"><navLabel><text>{site.esc(label)}</text></navLabel>'
                f'<content src="{src}"/>{children}</navPoint>')

    points.append(point("Titulus", "title.xhtml"))
    if front:                                           # the sections nested under the front matter's name
        head = point(frontmatter.GROUP, "praefatio.xhtml")
        children = "".join(point(label, f"praefatio.xhtml#{key}") for label, key in front)
        points.append(head.removesuffix("</navPoint>") + children + "</navPoint>")
    grouped = sections(selected)
    targets = pars_targets(selected)
    for name, group in grouped:
        if name:                                        # the section first, then its books inside it
            section_head = point(name, f"book{group[0][0]}.xhtml")
        entries = []
        for index, book in group:
            label = book.short
            head = point(label, f"book{index}.xhtml")   # numbered before its chapters, as playOrder requires
            children = "".join(point(f"{label} {c.number}", f"book{index}.xhtml#c{c.number}") for c in book.chapters)
            entries.append(head.removesuffix("</navPoint>") + children + "</navPoint>")
            entries.extend(point(title, href) for title, href in targets.get(book.info.osis, ()))
        points.append(section_head.removesuffix("</navPoint>") + "".join(entries) + "</navPoint>" if name
                      else "\n".join(entries))
    points.append(point(publish.credits(selected)["title"], "colophon.xhtml"))
    return f"""<?xml version="1.0" encoding="utf-8"?>
<ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" version="2005-1">
<head><meta name="dtb:uid" content="{uid}"/><meta name="dtb:depth" content="{3 if len(grouped) > 1 else 2}"/></head>
<docTitle><text>{site.esc(title)}</text></docTitle>
<navMap>
{chr(10).join(points)}
</navMap>
</ncx>
"""


def opf(selected, uid, title, modified, files):
    manifest = ['<item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/>',
                '<item id="ncx" href="toc.ncx" media-type="application/x-dtbncx+xml"/>',
                '<item id="css" href="style.css" media-type="text/css"/>']
    manifest += [f'<item id="{name.split(".")[0]}" href="{name}" media-type="application/xhtml+xml"/>'
                 for name in files]
    spine = "".join(f'<itemref idref="{name.split(".")[0]}"/>' for name in files)
    return f"""<?xml version="1.0" encoding="utf-8"?>
<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="uid" xml:lang="la">
<metadata xmlns:dc="http://purl.org/dc/elements/1.1/">
<dc:identifier id="uid">{uid}</dc:identifier>
<dc:title>{site.esc(title)}</dc:title>
<dc:language>la</dc:language>
<dc:creator>Sebastianus Castellio</dc:creator>
<dc:contributor id="editor">{site.esc(publish.EDITOR)}</dc:contributor>
<meta refines="#editor" property="role" scheme="marc:relators">edt</meta>
<dc:rights>CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/); textus partim ex Vicifonte sumptus, CC BY-SA 4.0</dc:rights>
<dc:source>{publish.REPOSITORY}</dc:source>
<meta property="dcterms:modified">{modified}</meta>
</metadata>
<manifest>
{chr(10).join(manifest)}
</manifest>
<spine toc="ncx">{spine}</spine>
</package>
"""


def write(selected, path, title, version, stamp):
    full_title = f"Biblia Sacra (Castellio): {title}"
    uid = "urn:uuid:" + str(uuid.uuid5(uuid.NAMESPACE_URL, f"{publish.REPOSITORY}#{path.stem}"))
    contents = {"title.xhtml": title_xhtml(title, version)}
    blocks = frontmatter.load(selected)
    contents["praefatio.xhtml"] = praefatio_xhtml(blocks)
    front = frontmatter.sections(blocks)
    for index, book in enumerate(selected, 1):
        contents[f"book{index}.xhtml"] = book_xhtml(book)
    contents["colophon.xhtml"] = colophon_xhtml(selected)
    files = {
        "META-INF/container.xml": """<?xml version="1.0" encoding="utf-8"?>
<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container">
<rootfiles><rootfile full-path="EPUB/content.opf" media-type="application/oebps-package+xml"/></rootfiles>
</container>
""",
        "EPUB/content.opf": opf(selected, uid, full_title, stamp.strftime("%Y-%m-%dT%H:%M:%SZ"), list(contents)),
        "EPUB/nav.xhtml": nav_xhtml(selected, front),
        "EPUB/toc.ncx": ncx(selected, uid, full_title, front),
        "EPUB/style.css": CSS,
        **{f"EPUB/{name}": text for name, text in contents.items()},
    }
    path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as epub:
        # The mimetype entry must come first and be stored uncompressed.
        epub.writestr(zipfile.ZipInfo("mimetype", FIXED_ZIP_TIME), "application/epub+zip", zipfile.ZIP_STORED)
        for name, text in files.items():
            epub.writestr(zipfile.ZipInfo(name, FIXED_ZIP_TIME), text.encode("utf-8"), zipfile.ZIP_DEFLATED)
    return path
