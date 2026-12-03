import sys
sys.path.insert(0, r"C:\Users\nathanjamesanderson\Documents\biblia-castellionis")
from pipeline import archive
leaf=int(sys.argv[1]); lo,hi=int(sys.argv[2]),int(sys.argv[3])
_, words, size = archive.pages("1738")[leaf]
from collections import defaultdict
d=defaultdict(list)
for w in words:
    if lo<=w.line<=hi: d[w.line].append(w)
for l in sorted(d):
    ws=d[l]; print(l, min(w.box[0] for w in ws), min(w.box[1] for w in ws), max(w.box[2] for w in ws), max(w.box[3] for w in ws), " ".join(w.text for w in ws)[:60])
