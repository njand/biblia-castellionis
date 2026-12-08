"""Apply fixes.py's FIXES to text/draft/EZK.usfm (the versified draft), each once, in its verse (Claude, 2026-12-08).

A fix whose new words are already in the verse (a read-line correction carried by the rebuild) is skipped.
Run without --write to check.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(Path(__file__).parent))
from fixes import FIXES  # noqa: E402

BS = chr(92)
path = ROOT / "text/draft/EZK.usfm"
text = path.read_text(encoding="utf-8")
parts = re.split("(" + BS + BS + "c " + BS + "d+|" + BS + BS + "v " + BS + "S+)", text)
chapter = verse = None
index = {}
for i, piece in enumerate(parts):
    if piece.startswith(BS + "c "):
        chapter, verse = piece[3:], None
    elif piece.startswith(BS + "v "):
        verse = piece[3:].strip()
    elif chapter and verse:
        index.setdefault(f"Ezek.{chapter}.{verse}", []).append(i)
problems, done = [], 0
for vid, old, new in FIXES:
    hits = [i for i in index.get(vid, []) if old in parts[i]]
    if len(hits) == 1 and parts[hits[0]].count(old) == 1:
        parts[hits[0]] = parts[hits[0]].replace(old, new)
        done += 1
    elif not hits and any(new in parts[i] for i in index.get(vid, [])):
        continue
    else:
        problems.append(f"{vid}: {old!r} not found once")
print("\n".join(problems) or "no problems", f"({done} applied)")
if "--write" in sys.argv and not problems:
    path.write_text("".join(parts), encoding="utf-8", newline="\n")
    print("written")
