"""python -m pipeline <command>

  fetch wikisource [BOOK…]      Wikisource transcription → data/witnesses/wikisource/<osis>.tsv
  fetch wordpress [BOOK…]       2019 WordPress edition → data/witnesses/wordpress/<osis>.tsv
  fetch archive [KEY…] [--hocr] archive.org OCR of each edition → sources/archive/<key>/
  fetch parallel [KEY…]         KJV, BSB, WEB, Vulgate, WLC, TR, LXX (+ SBLGNT, OSHB) → sources/parallel/;
                                KJV versification; the WLC's verse map (from the OSHB)
  fetch all                     all of the above (without hOCR)
  ledger refresh                rebuild data/status.tsv from the repo and the witnesses
  ledger set CHAPTER… --stage S [--note TEXT]
  status [BOOK…]                one line per book (stages, witness coverage); --chapters for one line per chapter
  latin CMD …                   read-only fur-fulminis lookups (macron, macron-check --text, ls, attest, …)
  gold [BOOK…]                  text/*.usfm → data/gold/<osis>.tsv, one row per verse (the harness's answer key)
  harness [BOOK…]               stages 3–4 on the settled chapters from Wikisource, scored against the gold
                                (leave-one-book-out) → data/calibration/harness.md
  align [WITNESS…] [--books B…] align the OCR witnesses (ocr-1681 … ocr-1758, ocr-1726 = TXT/1) to the settled
                                chapters → data/witnesses/<witness>/<osis>.tsv; data/calibration/witnesses.md
  versify BOOK [--apply]        renumber the USFM master to the KJV from data/versification/<osis>.edits.tsv
                                (--draft: text/draft/ from <osis>.draft.edits.tsv; --to FILE: a working copy):
                                preview and write <osis>.REVIEW.md; --apply (all edits approved) rewrites text/ and gold
  review check FILE…            check every Apply line of data/review/*.md (in order, on a copy): matches once?
  review apply FILE… [--write]  apply the accepted items (or --items N…, or --all) to text/ (or text/draft/, or
                                --to a working copy); a dry run unless --write; rebuilds data/gold
  lines BOOK CH-CH --leaves A-B phase 1: 1738's lines voted (OCR, 1750, Wikisource, 1726) → data/witnesses/read-1738/
                                <osis><CH-CH>.voted.tsv, with .doubts.tsv (the others agreeing against the vote);
                                --sheets: the reading sheets of the voted lines; --heads [--leaves A-B]: each leaf's
                                running head, book title and chapters, for finding a book's leaves
  draft BOOK CH-CH              stage 1: Wikisource's chapters → text/draft/<USFM>.usfm (BSB paragraphs; never overwrites)
                                (--from-ocr: 1738's lines read on the page, data/witnesses/read-1738/, ocrdraft.py)
  collate BOOK CH-CH [--base B] stage 2: every witness against the draft (or settled, wikisource, a USFM file), verse by
                                verse → data/calibration/<osis><CH-CH>-collation.tsv (places, sorted by kind)
  propose BOOK CH-CH [--rates]  stages 3–5 on an unmarked draft, one review item per verse (data/decisions/ for the
                                calls made by reading) → data/review/<osis>F-L-chNN.md and text/draft/<USFM>.preview.usfm
  build [BOOK…]                 stage 7: text/*.usfm → build/ (website, EPUB, PDF via generated LaTeX,
                                TXT/TSV/JSON, and the text as printed as TXT/TSV/JSON); every book with a USFM master if none is named. --only FORMAT…,
                                --parallel KEY,…|none, --sources DIR (for sources/parallel), --version LABEL, --no-compile;
                                --only print [--gutter 0.75in]: the PDF for binding → build/print/ (not on the site)
  rules [BOOK…]                 learn spelling rules, Wikisource vs the gold → data/rules/orthography.tsv (proposed),
                                data/rules/REVIEW.md, data/calibration/wikisource.tsv

BOOK is an OSIS code (Matt) or this repo's slug (matthaeus). Downloads are cached; --refresh re-downloads."""

import argparse
import collections
import datetime
import pathlib
import re
import sys

from pipeline import (align, archive, books, collate, gold, harness, latex, latin, ledger, mdz, notes, orig, parallel, paths,
                      publish, review, rules, structure, tsv, verses, versify, wikisource, wordpress)


def fetch_wikisource(names, refresh):
    manifest = []
    for book in books.select(names):
        result = wikisource.fetch(book, refresh)
        if result is None:
            continue
        rows, revid = result
        verses = sum(1 for vid, _, _ in rows if not vid.endswith(".0"))
        flagged = sum(1 for _, _, flags in rows if wikisource.needs_review(flags))
        print(f"wikisource {book.osis:7} {verses:5} verses, {flagged} flagged")
        manifest.append((book.osis, wikisource.page_url(book), revid, verses, flagged))
    _merge_manifest(paths.WITNESSES / "wikisource" / "MANIFEST.tsv", manifest,
                    ("book", "url", "revid", "verses", "flagged", "fetched"))


def fetch_wordpress(names, refresh):
    manifest = []
    for book in books.select(names):
        rows = wordpress.fetch(book, refresh)
        if rows is None:
            continue
        verses = sum(1 for vid, _, _ in rows if not vid.endswith(".0"))
        print(f"wordpress  {book.osis:7} {verses:5} verses")
        manifest.append((book.osis, f"{wordpress.SITE}/{book.wp}/", "", verses, sum(1 for r in rows if r[2])))
    _merge_manifest(paths.WITNESSES / "wordpress" / "MANIFEST.tsv", manifest,
                    ("book", "url", "revid", "verses", "flagged", "fetched"))


def _merge_manifest(path, new_rows, header):
    """Update the rows for the books just fetched; keep the others."""
    today = datetime.date.today().isoformat()
    rows = {row["book"]: [row[h] for h in header] for row in tsv.read(path)} if path.exists() else {}
    for row in new_rows:
        rows[row[0]] = [*row, today]
    order = {book.osis: i for i, book in enumerate(books.BOOKS)}
    tsv.write(path, sorted(rows.values(), key=lambda r: order.get(r[0], 999)), header=header)


def fetch_archive(keys, hocr, refresh):
    selected = [archive.BY_KEY[key] for key in keys] if keys else archive.WITNESSES
    rows = []
    for witness in selected:
        rows.append(archive.fetch(witness, hocr=hocr, refresh=refresh))
        print(f"archive    {witness.key:7} {rows[-1][6]} pages  ({rows[-1][5]})")
    if not keys:
        archive.write_manifest(rows)


def fetch_parallel(keys, refresh):
    selected = [parallel.BY_KEY[key] for key in keys] if keys else parallel.TEXTS
    for text in selected:
        count = parallel.fetch(text, refresh)
        print(f"parallel   {text.key:7} {'%d books' % count if text.usfm else 'downloaded'}")
    if any(text.key == "kjv" for text in selected):
        rows = parallel.write_kjv_versification()
        print(f"versification: {len(rows)} chapters, {sum(r[2] for r in rows)} verses → data/versification/kjv.tsv")
    if any(text.key == "oshb" for text in selected):
        rows = parallel.write_wlc_map()
        print(f"versification: {len(rows)} WLC ranges numbered otherwise → data/versification/wlc.map.tsv")


def align_witnesses(keys, names):
    """Align each OCR witness to the settled chapters (gold), write its verse rows, and measure it."""
    sources = [align.BY_SOURCE[k] for k in keys] if keys else align.SOURCES
    reference = [("wikisource", "Wikisource (1760 NT, 1738 OT)"), ("wordpress", "WordPress 2019 (your macrons)")]
    loaded, summary = {}, []
    settled = [b for b in books.select(names) if gold.load(b.osis)]
    for source in [*sources, *reference]:
        key, label = (source.key, source.label) if isinstance(source, align.Source) else source
        for book in settled:
            base = [(vid, row["text"]) for vid, row in gold.load(book.osis).items()]
            if isinstance(source, align.Source):
                files = align.texts(source, book, paths)
                witnesses = [loaded[f] if f in loaded else loaded.setdefault(
                    f, mdz.witness() if f == "mdz-1573" else align.Witness(f.read_text(encoding="utf-8"))) for f in files]
            else:
                path = paths.WITNESSES / key / f"{book.osis}.tsv"
                witnesses = [align.Witness("\n".join(r["text"] for r in tsv.read(path)))] if path.exists() else []
            if not witnesses:
                continue
            chapters = align.align_book(witnesses, base)
            s = align.score(chapters)
            if s["found"] < s["words"] * 0.05:
                continue                                   # the book is not in this witness
            seen, agree = align.number_agreement(chapters)
            summary.append((key, label, book.osis, s, seen, agree, align.disagreements(chapters)))
            print(f"{key:11} {book.osis:5} found {s['found'] / s['words']:6.1%}  agree {s['exact'] / max(1, s['found']):6.2%}"
                  f"  f/s-blind {s['fs'] / max(1, s['found']):6.2%}  verse numbers {agree}/{seen}")
            if isinstance(source, align.Source):
                rows = []
                for chapter in chapters:
                    found = collections.Counter(vid for vid, _, w in chapter.matches if w is not None)
                    total = collections.Counter(vid for vid, _, _ in chapter.matches)
                    for vid in total:
                        rows.append((vid, chapter.verses.get(vid, ""), align.row_flags(chapter, vid, found[vid], total[vid])))
                tsv.write(paths.WITNESSES / key / f"{book.osis}.tsv", rows, header=("id", "text", "flags"))
    path = align.write_report(summary, paths)
    print(f"→ {path.relative_to(paths.ROOT).as_posix()}")


def review_files(action, files, write, numbers, everything, to):
    """`review check` / `review apply`: see pipeline/review.py."""
    texts, outcomes = {}, []
    target = pathlib.Path(to) if to else None
    if target is not None and not target.exists():
        raise SystemExit(f"{to}: no such file (copy the master there first)")
    for name in files:
        items = review.parse(pathlib.Path(name).read_text(encoding="utf-8"))
        selected = items if action == "check" else review.select(items, numbers, everything)
        print(f"{name}: {len(items)} items, {sum(len(i.replacements) for i in items)} Apply lines; "
              f"{len(selected)} selected")
        done, texts = review.apply(selected, texts, target)
        outcomes += done
    counts = collections.Counter(o.status for o in outcomes)
    for o in outcomes:
        if o.status not in ("ok", "already"):
            r = o.replacement
            print(f"  {o.status:9} line {r.line} {o.item.label}: `{r.vid}` `{r.old}` ({o.count} matches)")
    print(", ".join(f"{n} {status}" for status, n in sorted(counts.items())) or "nothing selected")
    failed = sum(n for status, n in counts.items() if status not in ("ok", "already"))
    if action == "apply":
        if failed:
            print("not written: every selected replacement must match once (all or nothing)")
            return 1
        if not write:
            print("dry run: add --write to write " + ", ".join(sorted({p.relative_to(paths.ROOT).as_posix() if p.is_relative_to(paths.ROOT) else str(p) for p in texts})))
            return 0
        rebuilt = review.write({p: t for p, t in texts.items() if counts["ok"]})
        print("written" + (f"; data/gold rebuilt for {', '.join(rebuilt)}" if rebuilt else ""))
    return 1 if failed else 0


def _span(text):
    first, _, last = text.partition("-")
    return range(int(first), int(last or first) + 1)


def lines_command(args):
    """`pipeline lines`: phase 1's voted lines (PLAN.md §4), their doubts, the sheets to read them on, or the leaves'
    running heads."""
    from pipeline import archive, ocrdraft
    if args.heads:
        leaves = _span(args.leaves) if args.leaves else range(len(archive.pages("1738")))
        for leaf, head, title, chapters in ocrdraft.heads(leaves):
            print(f"{leaf}	{head}	{title}	{' '.join(str(c) for c in chapters)}")
        return 0
    if not (args.name and args.chapters):
        raise SystemExit("lines: name a book and its chapters (or --heads)")
    book = books.select([args.name])[0]
    if book.testament != "vetus":
        raise SystemExit("lines: 1738's lines are for the Old Testament")
    chapters = _span(args.chapters)
    span = f"{chapters.start}-{chapters.stop - 1}" if len(chapters) > 1 else str(chapters.start)
    folder = paths.WITNESSES / "read-1738"
    voted, read = folder / f"{book.osis}{span}.voted.tsv", folder / f"{book.osis}{span}.tsv"
    if args.sheets:
        if not voted.exists():
            raise SystemExit(f"no {voted.relative_to(paths.ROOT).as_posix()}: run `pipeline lines` first")
        out = archive.CROPS / "sheets" / "lines"
        out.mkdir(parents=True, exist_ok=True)
        for path, rows in ocrdraft.reading_sheets(voted, out):
            print(f"→ {path.relative_to(paths.ROOT).as_posix()}  rows {rows[0]}–{rows[-1]}")
        return 0
    if not args.leaves:
        raise SystemExit("lines: give the book's leaves (--leaves A-B; `pipeline lines --heads` lists them)")
    if read.exists() and not args.force:
        raise SystemExit(f"{read.relative_to(paths.ROOT).as_posix()} exists: these lines were read on the page. "
                         "Add --force to vote again (the read file is not touched).")
    text, how, found = ocrdraft.make_lines(book.osis, _span(args.leaves), chapters, vote=not args.no_vote)
    folder.mkdir(parents=True, exist_ok=True)
    voted.write_text(text, encoding="utf-8", newline="\n")
    doubts = folder / f"{book.osis}{span}.doubts.tsv"
    doubts.write_text("leaf\tcolumn\tline\tocr\tvoted\tothers\n"
                      + "".join("\t".join(map(str, row)) + "\n" for row in found), encoding="utf-8", newline="\n")
    rows = text.count("\n") - 1
    found_chapters = sorted({int(r.split()[-1]) for r in text.splitlines()
                             if r.split("\t")[-1].startswith("\\c ") and r.split()[-1].isdigit()})
    print(f"{rows} lines, chapters {found_chapters}")
    if how:
        print("words from: " + ", ".join(f"{k} {n}" for k, n in how.most_common()))
    print(f"{len(found)} doubts (the others agree against the vote)")
    print(f"→ {voted.relative_to(paths.ROOT).as_posix()}, {doubts.relative_to(paths.ROOT).as_posix()}")
    return 0


def main(argv):
    sys.stdout.reconfigure(encoding="utf-8")
    if argv and argv[0] == "latin":
        return latin.run(argv[1:])
    parser = argparse.ArgumentParser(prog="python -m pipeline", description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)

    fetch = sub.add_parser("fetch")
    fetch.add_argument("source", choices=["wikisource", "wordpress", "archive", "parallel", "all"])
    fetch.add_argument("names", nargs="*")
    fetch.add_argument("--hocr", action="store_true", help="archive: also download hOCR word boxes")
    fetch.add_argument("--refresh", action="store_true", help="re-download instead of using the cache")

    led = sub.add_parser("ledger")
    led.add_argument("action", choices=["refresh", "set"])
    led.add_argument("chapters", nargs="*")
    led.add_argument("--stage")
    led.add_argument("--note")

    status = sub.add_parser("status")
    status.add_argument("names", nargs="*")
    status.add_argument("--chapters", action="store_true")

    gld = sub.add_parser("gold")
    gld.add_argument("names", nargs="*")
    rul = sub.add_parser("rules")
    rul.add_argument("names", nargs="*")
    har = sub.add_parser("harness")
    har.add_argument("names", nargs="*")
    aln = sub.add_parser("align")
    aln.add_argument("witnesses", nargs="*")
    aln.add_argument("--books", nargs="*", default=[])
    ver = sub.add_parser("versify")
    ver.add_argument("name")
    ver.add_argument("--apply", action="store_true", help="rewrite text/<USFM>.usfm (every edit must be approved)")
    ver.add_argument("--draft", action="store_true", help="the drafted chapters (text/draft/), from <osis>.draft.edits.tsv")
    ver.add_argument("--to", help="renumber this working copy instead (approved or not)")

    rev = sub.add_parser("review")
    rev.add_argument("action", choices=["check", "apply"])
    rev.add_argument("files", nargs="+")
    rev.add_argument("--write", action="store_true", help="apply: write the files (default: a dry run)")
    rev.add_argument("--items", nargs="*", type=int, default=[], help="apply these item numbers, whatever their decision")
    rev.add_argument("--all", action="store_true", help="apply every item (for a preview on a working copy)")
    rev.add_argument("--to", help="apply to this file (a working copy) instead of text/")

    drf = sub.add_parser("draft")
    drf.add_argument("name")
    drf.add_argument("chapters", help="e.g. 6-16")
    drf.add_argument("--from-ocr", action="store_true",
                     help="from 1738's lines read on the page (data/witnesses/read-1738/<osis><chapters>.tsv, "
                          "pipeline/ocrdraft.py), for chapters Wikisource lacks")
    col = sub.add_parser("collate")
    col.add_argument("name")
    col.add_argument("chapters", help="e.g. 14-28")
    col.add_argument("--base", default="draft", help="draft (default), settled, wikisource, or a USFM file")

    lns = sub.add_parser("lines", help="phase 1: 1738's lines voted, for reading on the page → data/witnesses/read-1738/")
    lns.add_argument("name", nargs="?")
    lns.add_argument("chapters", nargs="?", help="e.g. 1-24")
    lns.add_argument("--leaves", help="1738's leaves (the hOCR's numbers), e.g. 318-345")
    lns.add_argument("--heads", action="store_true",
                     help="only list each leaf's running head, book title and chapter headings (all leaves if no --leaves)")
    lns.add_argument("--sheets", action="store_true", help="only draw the reading sheets of the voted lines")
    lns.add_argument("--no-vote", action="store_true", help="the OCR's words as they are, unrepaired and unvoted")
    lns.add_argument("--force", action="store_true",
                     help="vote again although the lines were read (the read file and its corrections are not touched)")

    org = sub.add_parser("orig", help="Castellio's text as printed (1573 spelling) from settled chapters → text/orig/draft/")
    org.add_argument("name")
    org.add_argument("chapters", help="e.g. 14-28")
    org.add_argument("--force", action="store_true",
                     help="build a draft even where text/orig/<book>.usfm is approved (for comparison; the approved "
                          "file and its review are never touched)")
    org.add_argument("--sheets", action="store_true",
                     help="only draw contact sheets of the doubt words on the page images (Old Testament, 1738), "
                          "to read them into data/decisions/<osis>.orig.tsv")
    org.add_argument("--read-lines", action="store_true",
                     help="build from 1738's lines read on the page (data/witnesses/read-1738/<osis><CH-CH>.tsv), for "
                          "chapters drafted from them (Exodus 31-40), instead of aligning the OCR")
    org.add_argument("--pages", action="store_true",
                     help="only record each verse's page (data/orig/<osis>.pages.tsv), for the site's page links; "
                          "allowed for an approved book")

    prp = sub.add_parser("propose", help="stages 3–5 on an unmarked draft, one review item per verse")
    prp.add_argument("name")
    prp.add_argument("chapters", help="e.g. 6-16")
    prp.add_argument("--rates", action="store_true", help="also measure each flag kind on the settled chapters")

    bld = sub.add_parser("build", help="stage 7: every published format from text/*.usfm into build/")
    bld.add_argument("names", nargs="*")
    bld.add_argument("--only", nargs="+", choices=["site", "epub", "pdf", "txt", "print"],
                     default=["site", "epub", "pdf", "txt"],
                     help="formats to build (default: all but print). print: the PDF laid out for binding, in "
                          "build/print/, never offered on the site or released")
    bld.add_argument("--gutter", help="the print edition's inside margin (default 0.875in, the widest KDP asks for)")
    bld.add_argument("--parallel", default="all",
                     help="texts offered beside the Latin on the website: all (default), none, or keys of site.REFERENCES "
                          "(kjv,bsb,web,orig,lxx,vulgate)")
    bld.add_argument("--sources", help="the folder holding parallel/<key>/<osis>.tsv (default: sources/)")
    bld.add_argument("--version", default="", help="edition label printed on the title pages, e.g. v1.0")
    bld.add_argument("--out", help="write here instead of build/")
    bld.add_argument("--no-compile", action="store_true", help="write the LaTeX but do not run TeX")
    bld.add_argument("--printed-drafts", action="store_true",
                     help="offer Castellio's text as printed from text/orig/draft/ too (a preview; not reviewed)")

    nts = sub.add_parser("notes", help="candidates for light notes (NT and OT) → data/review/<book>-notes-candidates.md")
    nts.add_argument("names", nargs="+")

    aud = sub.add_parser("audit", help="the final audit's checks and reading packets → data/review/audit/, build/audit/")
    aud.add_argument("names", nargs="*", help="books (default: every settled book)")
    aud.add_argument("--no-packets", action="store_true", help="the flags only")
    aud.add_argument("--proposals", action="store_true",
                     help="the readers' verses (data/review/audit/<osis>/r*.tsv) → data/review/<osis>-audit.md")

    sub.add_parser("latin", help="read-only Latin lookups (see `python -m pipeline latin --help`)")

    args = parser.parse_args(argv)
    if args.command == "fetch":
        if args.source in ("wikisource", "all"):
            fetch_wikisource(args.names if args.source == "wikisource" else [], args.refresh)
        if args.source in ("wordpress", "all"):
            fetch_wordpress(args.names if args.source == "wordpress" else [], args.refresh)
        if args.source in ("parallel", "all"):
            fetch_parallel(args.names if args.source == "parallel" else [], args.refresh)
        if args.source in ("archive", "all"):
            fetch_archive(args.names if args.source == "archive" else [], args.hocr, args.refresh)
        if args.source != "archive":
            ledger.refresh()
    elif args.command == "build":
        made = publish.build(args.names, pathlib.Path(args.out) if args.out else None,
                             (None if args.parallel == "all" else () if args.parallel == "none"
                              else tuple(args.parallel.split(","))),
                             pathlib.Path(args.sources) if args.sources else None, args.version, args.only,
                             not args.no_compile, args.printed_drafts, args.gutter)
        for kind, items in made.items():
            for item in items:
                if isinstance(item, pathlib.Path):
                    shown = item.relative_to(paths.ROOT).as_posix() if item.is_relative_to(paths.ROOT) else item
                    print(f"{kind:4} → {shown}")
                else:
                    print(f"{kind:4}   {item}")
    elif args.command == "audit":
        from pipeline import audit
        if args.proposals:
            for book in books.select(args.names):
                audit.proposals(book.osis)
        else:
            audit.run(args.names, with_packets=not args.no_packets)
    elif args.command == "notes":
        for name in args.names:
            print(f"→ {notes.write(name).relative_to(paths.ROOT).as_posix()}")
            book = books.select([name])[0]
            if book.testament != "novum":
                from pipeline import otnotes
                for key in otnotes.unchecked(book.osis):
                    print(f"warning: the {otnotes.NAMES[key]}'s numbering is unchecked for {book.osis} "
                          f"(data/versification/{key}.map.tsv): check it before reading the candidates")
    elif args.command == "gold":
        for osis, rows in gold.build(args.names).items():
            chapters = len({vid.rsplit(".", 1)[0] for vid, *_ in rows})
            print(f"gold {osis:6} {chapters:3} chapters, {len(rows):5} verses → data/gold/{osis}.tsv")
    elif args.command == "harness":
        totals, per_book = harness.run(args.names)
        for variant, t in totals.items():
            print(f"{variant} {harness.NAMES[variant]:26} words {t.word_ok / t.words:7.2%}  spelling "
                  f"{t.spelling_ok / max(1, t.spelled):7.2%}  vowels {t.vowels_ok / max(1, t.vowels):7.2%}")
        path = paths.DATA / "calibration" / "harness.md"
        path.write_text(harness.report(totals, per_book), encoding="utf-8", newline="\n")
        print(f"→ {path.relative_to(paths.ROOT).as_posix()}")
    elif args.command == "align":
        align_witnesses(args.witnesses, args.books)
    elif args.command == "lines":
        return lines_command(args)
    elif args.command == "orig":
        book = books.select([args.name])[0]
        first, _, last = args.chapters.partition("-")
        chapters = range(int(first), int(last or first) + 1)
        approved = orig.approved_path(book)
        if args.sheets:
            witness = orig.base_witness(book.osis)
            built = orig.build(book.osis, chapters, witness, orig.testament_lexicon(book.testament, witness))
            for path, items in orig.sheets(book, built, witness):
                print(f"→ {path.relative_to(paths.ROOT).as_posix()}")
                for label, *_ , leaf, line in items:
                    print(f"   {label} (line {line})")
            return 0
        if args.pages:
            witness = orig.base_witness(book.osis)
            built = orig.build(book.osis, chapters, witness, {})
            written = orig.write_pages(book, built)
            print(f"→ {written.relative_to(paths.ROOT).as_posix()}" if written else "no pages for this book")
            return 0
        if approved.exists() and not args.force:
            raise SystemExit(f"{approved.relative_to(paths.ROOT).as_posix()} is approved: it is never rewritten by code. "
                             "Add --force for a draft beside it, for comparison.")
        if args.read_lines:
            for written in orig.write_from_read_lines(book, chapters):
                print(f"→ {written.relative_to(paths.ROOT).as_posix()}")
            return 0
        witness = orig.base_witness(book.osis)
        built = orig.build(book.osis, chapters, witness, orig.testament_lexicon(book.testament, witness))
        target = orig.path(book)
        target.parent.mkdir(parents=True, exist_ok=True)
        text = orig.usfm(book, built, orig.header_lines(book))
        if target.exists():                               # other chapters' drafts stay (Exodus 1–20 beside 21–30)
            text = orig.merge_usfm(target.read_text(encoding="utf-8"), text)
        target.write_text(text, encoding="utf-8", newline="\n")
        orig.write_pages(book, built)
        span = f"{chapters.start}-{chapters.stop - 1}" if len(chapters) > 1 else str(chapters.start)
        review_path = paths.DATA / "review" / f"{book.osis.lower()}{span}-orig{'-draft' if approved.exists() else ''}.md"
        review_path.write_text(orig.report(book, chapters, built, target.relative_to(paths.ROOT).as_posix(),
                                           datetime.date.today().isoformat()), encoding="utf-8", newline="\n")
        kinds = collections.Counter(w.kind for c in built.values() for w in c.words)
        print(", ".join(f"{n} {k}" for k, n in kinds.most_common()))
        print(f"→ {target.relative_to(paths.ROOT).as_posix()}, {review_path.relative_to(paths.ROOT).as_posix()}")
    elif args.command in ("draft", "collate"):
        book = books.select([args.name])[0]
        first, _, last = args.chapters.partition("-")
        chapters = range(int(first), int(last or first) + 1)
        if args.command == "draft":
            target = latex.usfm_path(book, draft=True)
            if target.exists():
                raise SystemExit(f"{target.relative_to(paths.ROOT).as_posix()} exists: a draft is never overwritten")
            target.parent.mkdir(parents=True, exist_ok=True)
            if args.from_ocr:
                from pipeline import ocrdraft
                text, source = ocrdraft.draft_from_ocr(book.osis, chapters)
                target.write_text(text, encoding="utf-8", newline="\n")
                print(f"→ {target.relative_to(paths.ROOT).as_posix()}: {source.relative_to(paths.ROOT).as_posix()} "
                      "(1738 read on the page), BSB paragraphs")
                return 0
            target.write_text(collate.draft_usfm(book.osis, chapters), encoding="utf-8", newline="\n")
            print(f"→ {target.relative_to(paths.ROOT).as_posix()}: Wikisource {book.osis} {args.chapters}, BSB paragraphs")
            return 0
        base = args.base if args.base in ("draft", "settled", "wikisource") else pathlib.Path(args.base)
        places, witness_rows = collate.collate(book.osis, chapters, base)
        rows = [(p.vid, p.kind, p.sort, p.text, " | ".join(f"{','.join(who)}: {next(iter(who.values()))}"
                                                          for who in p.readings.values()), ",".join(p.support), p.context)
                for ps in places.values() for p in ps if p.kind != "noise"]
        # Verses the base witness does not cover were compared with nothing: listed first, to be read by hand.
        missed = witness_rows["uncovered"]
        rows = [(vid, "uncovered", "base", f"{share:.0%} of the words", "", "", "") for vid, share in missed] + rows
        path = paths.DATA / "calibration" / f"{book.osis}{args.chapters}-collation.tsv"
        tsv.write(path, rows, header=("id", "kind", "sort", "text", "readings", "support", "context"))
        counts = collections.Counter((r[1], r[2]) for r in rows)
        print(", ".join(f"{k} {s} {n}" for (k, s), n in sorted(counts.items())))
        if missed:
            print(f"the base witness covers less than {collate.COVERED:.0%} of {len(missed)} verses (kind `uncovered`): "
                  + ", ".join(vid.split(".", 1)[1].replace(".", ":") for vid, _ in missed) + " — read them by hand")
        print(f"→ {path.relative_to(paths.ROOT).as_posix()} (noise left out; crop with pipeline.mdz.find/fetch_crop)")
    elif args.command == "propose":
        book = books.select([args.name])[0]
        first, _, last = args.chapters.partition("-")
        found, written = verses.write(book.osis, range(int(first), int(last or first) + 1))
        kinds = collections.Counter(k for v in found for k, n in v.kinds.items() for _ in range(n))
        flags = collections.Counter(f.kind for v in found for f in v.flags)
        print(f"{len(found)} verses, {sum(kinds.values())} words; " + ", ".join(f"{k} {n}" for k, n in kinds.most_common()))
        print(f"flagged {sum(flags.values())}: " + ", ".join(f"{k} {n}" for k, n in flags.most_common()))
        layout = verses.load_layout(book.osis)
        print(f"layout lines applied (data/decisions/): {sum(v.vid in layout for v in found)}, of which "
              f"{sum(v.quotes for v in found)} change quotation marks, \\qt, poetry or paragraphs; with no flag: "
              f"{sum(not v.flags and not v.quotes for v in found)}")
        for path in written:
            print(f"→ {path.relative_to(paths.ROOT).as_posix()}")
        preview = next((p for p in written if p.name.endswith(".preview.usfm")), None)
        if preview:                                      # the quotation marks across the chapters, as the readers check
            ids = {v.vid for v in found}
            rows = {vid: row for vid, row in structure.layout_of(preview.read_text(encoding="utf-8"), book.osis).items()
                    if vid in ids}
            text = " ".join(row["text"] for row in rows.values())
            problems = structure.quotes(rows)
            print(f"quotation marks: {text.count('“')} “, {text.count('‘')} ‘, {sum(r['layout'].count(chr(92) + 'qt ') for r in rows.values())} \\qt; "
                  + ("balanced" if not problems else f"{len(problems)} to look at: "
                     + "; ".join(f"{vid} {why}" for vid, why, _ in problems[:6])))
        if args.rates:
            for label, (table, examples) in (("macrons", verses.rates()), ("spelling", verses.spelling_rates()),
                                             ("case", verses.case_rates())):
                for kind, (n, wrong) in sorted(table.items(), key=lambda kv: -kv[1][0]):
                    print(f"{label:9} {kind:38} {n:6} {wrong:5} {wrong / max(1, n):7.2%}  "
                          + "; ".join(examples.get(kind, [])[:3]))
    elif args.command == "review":
        return review_files(args.action, args.files, args.write, args.items, args.all, args.to)
    elif args.command == "versify":
        book = books.select([args.name])[0]
        path, edits = latex.usfm_path(book, draft=args.draft), versify.load_edits(book.osis, args.draft)
        edits_file = versify.edits_path(book.osis, args.draft)
        if not edits:
            parser.error(f"no {edits_file.relative_to(paths.ROOT).as_posix()}")
        if any(e["status"] == "applied" for e in edits):
            raise SystemExit(f"{book.osis}: these edits are already applied (their ids are in the old numbering); "
                             "list new edits in a fresh file")
        before = (pathlib.Path(args.to) if args.to else path).read_text(encoding="utf-8")
        after, changes = versify.apply_edits(before, book.osis, edits)
        if args.draft:                                    # the BSB's paragraphs on the new numbering
            after = collate.relay_paragraphs(after, book.osis)
        problems = versify.check(before, after, book.osis, edits)
        moved = sum(1 for _, _, how in changes if how != "renumbered")
        print(f"{book.osis}: {len(edits)} edits, {moved} boundaries moved, {len(changes) - moved} verses renumbered; "
              + ("checks passed (same words, KJV verse counts)" if not problems else "PROBLEMS: " + "; ".join(problems)))
        if args.to:                                       # a working copy: renumbered, approved or not
            pathlib.Path(args.to).write_text(after, encoding="utf-8", newline="\n")
            print(f"→ {args.to} renumbered (a working copy)")
            return 1 if problems else 0
        if not args.draft:                                # the draft's edits are reviewed in its stage-2 file
            review = versify.EDITS / f"{book.osis}.REVIEW.md"
            review.write_text(versify.report(before, book.osis, edits, gold.load(book.osis),
                                             {r["id"]: r["text"] for r in tsv.read(paths.SOURCES / "parallel" / "kjv" / f"{book.osis}.tsv")}),
                              encoding="utf-8", newline="\n")
            print(f"→ {review.relative_to(paths.ROOT).as_posix()}")
        if args.apply:
            waiting = [e["at"] for e in edits if e["status"] != "approved"]
            if waiting or problems:
                raise SystemExit(f"not applied: {'edits not approved: ' + ', '.join(waiting) if waiting else 'checks failed'}")
            path.write_text(after, encoding="utf-8", newline="\n")
            tsv.write(edits_file,
                      [(e["op"], e["at"], e["anchor"], "applied", e["note"]) for e in edits],
                      header=("op", "at", "anchor", "status", "note"))
            if not args.draft:
                gold.build([book.osis])
                ledger.refresh()
            print(f"→ {path.relative_to(paths.ROOT).as_posix()} renumbered"
                  + ("" if args.draft else f"; data/gold/{book.osis}.tsv rebuilt"))
    elif args.command == "rules":
        learned = rules.learn(args.names)
        kinds = {}
        for pair in learned.pairs:
            kinds[pair.kind] = kinds.get(pair.kind, 0) + 1
        print(f"{learned.gold_words} gold words: "
              + ", ".join(f"{kind} {n}" for kind, n in sorted(kinds.items(), key=lambda kv: -kv[1])))
        for path in (rules.write_rules(rules.rule_rows(learned)), rules.write_calibration(learned.pairs),
                     rules.write_review(rules.review(learned, args.names))):
            print(f"→ {path.relative_to(paths.ROOT).as_posix()}")
    elif args.command == "ledger":
        if args.action == "refresh":
            rows = ledger.refresh()
            print(f"data/status.tsv: {len(rows)} chapters")
        else:
            if not args.stage or not args.chapters:
                parser.error("ledger set needs CHAPTER… and --stage")
            ledger.set_stage(args.chapters, args.stage, args.note)
    elif args.command == "status":
        rows = list(ledger.load().values())
        if not rows:
            print("no ledger yet: run `python -m pipeline fetch all`")
            return 1
        selected = {book.osis for book in books.select(args.names)} if args.names else None
        if args.chapters:
            for row in rows:
                if selected is None or row["chapter"].rsplit(".", 1)[0] in selected:
                    print("  ".join(f"{row[column]}" for column in ledger.HEADER).rstrip())
        else:
            print("\n".join(ledger.summary(rows, selected)))
    return 0
