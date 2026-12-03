import csv, re, sys
D = r"C:\Users\nathanjamesanderson\Documents\biblia-castellionis\data\witnesses\read-1738"
voted = {}
with open(D + r"\Song1-8.voted.tsv", encoding="utf-8") as f:
    for n, line in enumerate(f, 1):
        if n == 1: continue
        voted[str(n)] = line.rstrip("\n").split("\t")
rows = {}
for r in ("r1", "r2", "r3"):
    with open(D + rf"\partial\Song-{r}.tsv", encoding="utf-8") as f:
        for i, line in enumerate(f):
            if i == 0: continue
            p = line.rstrip("\n").split("\t")
            rows[p[0]] = p[1:5]
# overrides from the full-page checks (Song-*.notes.md)
DROP = {"54", "55", "102", "103", "104", "204", "205"}   # chapter headings and summaries: not text (decision 67)
for k in DROP: rows.pop(k, None)
rows["53a"] = ["752", "0", "44", "\c 2"]
rows["101a"] = ["752", "0", "93", "thrios."]
rows["104a"] = ["752", "1", "4", "\c 3"]
rows["27"][3] = rows["27"][3].replace("meretrice, Nam", "meretrice, nam")
FIX = {}
exec(open(sys.argv[1], encoding="utf-8").read()) if len(sys.argv) > 1 else None
for k, v in FIX.items():
    if v is None: rows.pop(k, None)
    else: rows[k] = v
def key(k):
    m = re.match(r"(\d+)(.*)", k); return (int(m.group(1)), m.group(2))
ORDER = sorted(rows, key=key)
# the book's last line (362) after 394; 395 ('vt') joins footnote 363
if "362" in rows and "394" in rows:
    ORDER.remove("362"); ORDER.insert(ORDER.index("394") + 1, "362")
if "395" in rows and "363" in rows:
    rows["363"][3] = rows["363"][3] + " " + rows["395"][3].lstrip("% ").strip(); ORDER.remove("395"); rows.pop("395")
with open(D + r"\Song1-8.tsv", "w", encoding="utf-8", newline="") as f:
    f.write("leaf\tcolumn\tline\ttext\n")
    for k in ORDER: f.write("\t".join(rows[k]) + "\n")
with open(D + r"\Song1-8.corrections.tsv", "w", encoding="utf-8", newline="") as f:
    f.write("row\tvoted\tread\n")
    for k in sorted(set(voted) | set(rows), key=key):
        v = voted.get(k, [""] * 4)[3]; r = rows[k][3] if k in rows else ""
        if v != r: f.write(f"{k}\t{v}\t{r}\n")
print(len(ORDER), "rows")
