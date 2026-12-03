"""Castellio's 1554 speaker labels (notes.md §F) as \\sp lines in a copy of the Song's USFM (edition point 3, option A;
Nathan, 2026-12-03, "Yes, as recommended"). Each label goes before the line where its speaker begins; a stanza
break (\\b) just before it is replaced, since the label itself parts the speeches. The labels are his, written out
in the edition's spelling: S. and Solomo. → Solomō, A., Am. and Amica. → Amīca, F. and Fœm. → Fēminæ; at 1:2 his
key *Sulamitha Solomonis amica atq; sponsa.* 7:10 and 8:8 are where the page probably places them (notes.md §F).

    python data/review/song1-8-phase2/speakers.py FILE      # rewrites FILE"""

import re
import sys

S, A, F = "Solomō", "Amīca", "Fēminæ"
LABELS = [  # (chapter, verse, label, the line's start when the speaker changes inside a verse)
    (1, 2, "Sulamītha Solomōnis amīca atque spōnsa", None), (1, 8, S, None), (1, 12, A, None), (1, 15, S, None),
    (1, 16, A, None), (2, 2, S, None), (2, 3, A, None), (2, 7, S, None), (2, 8, A, None), (4, 1, S, None),
    (4, 16, A, None), (5, 1, S, None), (5, 2, A, None), (5, 2, S, "\\q1 “Aperī mihi"), (5, 3, A, None),
    (5, 9, F, None), (5, 10, A, None), (6, 1, F, None), (6, 2, A, None), (6, 4, S, None), (6, 11, A, None),
    (6, 13, F, None), (6, 13, S, "\\q1 Quid Sulamītham"), (7, 10, A, None), (8, 4, S, None), (8, 6, A, None),
    (8, 8, S, None), (8, 10, A, None), (8, 13, S, None), (8, 14, A, None),
]


def place(lines):
    chapter, verse, at = 0, 0, []
    for n, line in enumerate(lines):
        if m := re.match(r"\\c (\d+)", line):
            chapter, verse = int(m.group(1)), 0
        m = re.search(r"\\v (\d+)", line)
        for c, v, label, start in LABELS:
            if c != chapter:
                continue
            if start is None and m and int(m.group(1)) == v and v != verse:
                at.append((n, label))
            elif start is not None and verse == v and line.startswith(start):
                at.append((n, label))
        if m:
            verse = int(m.group(1))
    return at


def main(path):
    lines = open(path, encoding="utf-8").read().split("\n")
    if any(line.startswith("\\sp ") for line in lines):
        raise SystemExit(f"{path} has \\sp lines already")
    at = place(lines)
    if len(at) != len(LABELS):
        raise SystemExit(f"placed {len(at)} of {len(LABELS)} labels")
    for n, label in reversed(at):
        if lines[n - 1].strip() == "\\b":
            lines[n - 1] = f"\\sp {label}"
        else:
            lines.insert(n, f"\\sp {label}")
    open(path, "w", encoding="utf-8", newline="\n").write("\n".join(lines))
    print(f"{len(at)} labels set in {path}")


if __name__ == "__main__":
    main(sys.argv[1])
