"""Candidates for a paragraph at a change of speaker (Nathan's ruling 1, 2026-12-11).

In each paragraph (from a \\p, \\m or \\pi line to the next), find every outer opening quotation mark that comes
after an outer closing one, where a new sentence begins between them. The break goes at the start of the sentence
that holds the new quotation. Writes a TSV: id, where (start|mid), old, new, before, after.
Usage: speakers.py OUT.tsv BOOK...
"""
import os, re, sys
os.chdir(r"C:/Users/nathanjamesanderson/Documents/biblia-castellionis")
sys.path.insert(0, ".")
from pipeline import books

PARA = re.compile(r"^\\(p|m|pi\d?|nb)\b")


def strip_notes(s):
    # blank out footnotes and character markers, keeping offsets
    def blank(m):
        return " " * len(m.group(0))
    s = re.sub(r"\\f .*?\\f\*", blank, s, flags=re.S)
    s = re.sub(r"\\qt\*?|\\cls .*", blank, s)
    return s


def candidates(code, osis):
    text = open(f"text/{code}.usfm", encoding="utf-8").read()
    lines = text.split("\n")
    rows = []
    chapter, verse = 0, 0
    para = []          # [(line_index, line)] of the current paragraph

    def flush():
        if not para:
            return
        # join the paragraph's lines, remembering each char's (line, col)
        joined, where = "", []
        for li, ln in para:
            for ci, ch in enumerate(ln):
                joined += ch; where.append((li, ci))
            joined += "\n"; where.append((li, len(ln)))
        clean = strip_notes(joined)
        # verse at each position
        vat, v = [], para_start_verse[0]
        i = 0
        verse_marks = {m.start(): int(m.group(1)) for m in re.finditer(r"\\v (\d+)", clean)}
        for i in range(len(clean)):
            if i in verse_marks:
                v = verse_marks[i]
            vat.append(v)
        depth, last_close = 0, None
        for i, ch in enumerate(clean):
            if ch == "“":
                if depth == 0 and last_close is not None:
                    # sentence start before i, not before last_close
                    s0 = max(0, last_close - 3)
                    seg = clean[s0:i + 1]
                    ends = [m.end() for m in re.finditer(r"[.?!][”’]*\s+(?=(\\v \d+\s+)?[A-ZĀĒĪŌŪȲÆŒ“‘])", seg)
                            if s0 + m.end() > last_close - 1]
                    if ends:
                        b = s0 + ends[-1]
                        # skip a verse marker: break before it
                        mv = re.match(r"\\v (\d+)\s+", clean[b:])
                        rows.append(make(b, bool(mv), joined, clean, vat, mv))
                depth += 1
            elif ch == "”":
                depth = max(0, depth - 1)
                if depth == 0:
                    last_close = i + 1
        para.clear()

    def make(b, at_verse, joined, clean, vat, mv):
        if at_verse:
            v = int(mv.group(1))
            old = f"\\v {v} "
            new = f"\\p \\v {v} "
            where = "start"
        else:
            v = vat[b]
            # a few words of context on each side, from the raw text, on one line
            pre = re.sub(r"\s+", " ", joined[max(0, b - 40):b]).lstrip()
            pre = pre[pre.find(" ") + 1:] if " " in pre[:-1] else pre
            post = re.sub(r"\s+", " ", joined[b:b + 30])
            post = post[:post.rfind(" ")] if " " in post else post
            old = (pre + post).replace("\n", " ")
            new = (pre.rstrip() + " \\p " + post).replace("\n", " ")
            where = "mid"
        before = re.sub(r"\s+", " ", clean[max(0, b - 160):b])
        after = re.sub(r"\s+", " ", clean[b:b + 160])
        return (f"{osis}.{chapter}.{v}", where, old.strip(), new.strip(), before, after)

    para_start_verse = [0]
    for li, ln in enumerate(lines):
        mc = re.match(r"\\c (\d+)", ln)
        if mc:
            flush(); chapter = int(mc.group(1)); verse = 0
            continue
        if PARA.match(ln) or ln.startswith("\\cls") or ln.startswith("\\s") or ln.startswith("\\d"):
            flush()
            para_start_verse[0] = verse
            if not PARA.match(ln):
                continue
        if chapter:
            para.append((li, ln))
            for m in re.finditer(r"\\v (\d+)", ln):
                verse = int(m.group(1))
    flush()
    return rows


out = sys.argv[1]
with open(out, "w", encoding="utf-8", newline="\n") as f:
    f.write("id\twhere\told\tnew\tbefore\tafter\n")
    n = 0
    for name in sys.argv[2:]:
        b = books.get(name) if hasattr(books, "get") else None
        if b is None:
            b = next(x for x in books.BOOKS if x.osis == name)
        for r in candidates(b.usfm, b.osis):
            f.write("\t".join(r) + "\n"); n += 1
print(n, "candidates")
