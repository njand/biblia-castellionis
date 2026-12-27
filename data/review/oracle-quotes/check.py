"""Check part files of God's words quoted: python data/review/oracle-quotes/check.py FILE…  (reads text/, writes nothing)"""
import re
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from pipeline import books, review

NOTE = re.compile(r"\\f .*?\\f\*", re.S)


def letters(s):
    return re.sub(r"[“”‘’.,;:?!]", "", s).lower().split()


def nesting(usfm, chapters):
    """Warnings where the marks do not nest; a mark reopening an open level right after a paragraph marker is fine."""
    s = NOTE.sub(lambda m: " " * len(m.group()), usfm)
    out, stack, ch, v = [], [], 0, 0
    for m in re.finditer(r"\\c (\d+)|\\v (\S+)|[“”‘]|’(?!\w)", s):
        if m[1]:
            ch = int(m[1]); v = 0; continue
        if m[2]:
            v = m[2]; continue
        t, where = m.group(), f"{ch}:{v} …{' '.join(s[max(0, m.start()-35):m.end()+20].split())}…"
        if t in "“‘":
            fresh = re.search(r"\\(?:p|m|pi\d?|nb)\s+(?:\\v \S+\s+)?(?:\\q\d?\s+)?[“‘]*$", s[max(0, m.start()-40):m.start()])
            if t in stack:
                if fresh:
                    continue
                msg = "" if t == "“" and stack[-1] == "‘" else f"{t} while already open"    # “ inside ‘ is a third level
            elif t == "‘" and "“" not in stack:
                msg = "‘ outside “"
            else:
                msg = ""
            stack.append(t)
        else:
            want = "“" if t == "”" else "‘"
            msg = "" if stack and stack[-1] == want else f"{t} closes nothing (open: {''.join(stack) or 'none'})"
            if want in stack:
                while stack.pop() != want:
                    pass
        if msg and (chapters is None or ch in chapters):
            out.append(f"{msg}: {where}")
    return out + ([f"still open at the book's end: {''.join(stack)}"] if stack else [])


def main(files):
    texts, bad = {}, 0
    before = {}
    chapters = {}
    for f in files:
        items = review.parse(Path(f).read_text(encoding="utf-8"))
        for it in items:
            for r in it.replacements:
                p = review.target(r.vid)
                before.setdefault(p, p.read_text(encoding="utf-8"))
                chapters.setdefault(p, set()).add(int(r.vid.split(".")[1]))
        outcomes, texts = review.apply(items, texts)
        for o in outcomes:
            if o.status != "ok":
                bad += 1
                print(f"{Path(f).name}:{o.replacement.line}: {o.status} ({o.count}) {o.replacement.vid} {o.replacement.old!r}")
        print(f"{Path(f).name}: {len(items)} items, {len(outcomes)} lines")
    for p, t in texts.items():
        if letters(before[p]) != letters(t):
            bad += 1
            a, b = letters(before[p]), letters(t)
            i = next((i for i, (x, y) in enumerate(zip(a, b)) if x != y), min(len(a), len(b)))
            print(f"{p.name}: LETTERS CHANGED near {' '.join(b[max(0, i-5):i+5])}")
        cs = chapters[p]
        for w in nesting(t, set(range(min(cs), max(cs) + 1))):
            bad += 1
            print(f"{p.name}: {w}")
    print("clean" if not bad else f"{bad} problems")
    return bad > 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
