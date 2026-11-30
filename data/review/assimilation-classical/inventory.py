"""Every word of the settled books (data/gold), the drafts' previews and the spelling rules whose start is a prefix
in either spelling, keyed by its unassimilated stem (6 letters after the prefix is undone), with counts."""
import re
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path("C:/Users/nathanjamesanderson/Documents/biblia-castellionis")


def bare(w):
    w = unicodedata.normalize("NFD", w.replace("æ", "ae").replace("œ", "oe").replace("Æ", "Ae"))
    return "".join(c for c in w if unicodedata.category(c) != "Mn").lower().replace("j", "i").replace("v", "u")


# (assimilated start, unassimilated start, context)
MAP = [("acc", "adc", "ad+c"), ("acq", "adq", "ad+q"), ("aff", "adf", "ad+f"), ("agg", "adg", "ad+g"),
       ("all", "adl", "ad+l"), ("ann", "adn", "ad+n"), ("app", "adp", "ad+p"), ("arr", "adr", "ad+r"),
       ("asp", "adsp", "ad+sp"), ("asc", "adsc", "ad+sc"), ("ast", "adst", "ad+st"), ("ass", "ads", "ad+s"),
       ("att", "adt", "ad+t"), ("coll", "conl", "con+l"), ("comm", "conm", "con+m"), ("comp", "conp", "con+p"),
       ("comb", "conb", "con+b"), ("corr", "conr", "con+r"), ("ill", "inl", "in+l"), ("imm", "inm", "in+m"),
       ("imp", "inp", "in+p"), ("imb", "inb", "in+b"), ("irr", "inr", "in+r"), ("occ", "obc", "ob+c"),
       ("off", "obf", "ob+f"), ("opp", "obp", "ob+p"), ("succ", "subc", "sub+c"), ("suff", "subf", "sub+f"),
       ("sugg", "subg", "sub+g"), ("summ", "subm", "sub+m"), ("supp", "subp", "sub+p"), ("surr", "subr", "sub+r")]
words = Counter()
where = defaultdict(set)
for p in (ROOT / "data/gold").glob("*.tsv"):
    for line in p.read_text(encoding="utf-8").splitlines()[1:]:
        f = line.split("\t")
        if len(f) > 1:
            for w in re.findall(r"[^\W\d_]+", f[1]):
                b = bare(w)
                words[b] += 1
                where[b].add(p.stem)
for p in (ROOT / "text/draft").glob("*.preview.usfm"):
    for w in re.findall(r"[^\W\d_]+", p.read_text(encoding="utf-8")):
        b = bare(w)
        words[b] += 0
        where[b].add(p.name.split(".")[0] + "(draft)")
rules = {}
for line in (ROOT / "data/rules/orthography.tsv").read_text(encoding="utf-8").splitlines()[1:]:
    f = line.split("\t")
    if len(f) >= 4:
        rules[bare(f[0])] = (bare(f[1]), f[2], f[3])
groups = defaultdict(lambda: {"assim": Counter(), "unassim": Counter(), "ctx": ""})
for w, n in words.items():
    for a, u, ctx in MAP:
        if w.startswith(a):
            key = u + w[len(a):]
            g = groups[key[:len(u) + 4]]
            g["assim"][w] += n
            g["ctx"] = ctx
            break
        if w.startswith(u):
            g = groups[w[:len(u) + 4]]
            g["unassim"][w] += n
            g["ctx"] = ctx
            break
with open(Path(__file__).with_name("inventory.tsv"), "w", encoding="utf-8", newline="\n") as f:
    f.write("ctx\tstem\tassim_tokens\tunassim_tokens\tassim_forms\tunassim_forms\n")
    for k in sorted(groups, key=lambda k: (groups[k]["ctx"], k)):
        g = groups[k]
        f.write(f"{g['ctx']}\t{k}\t{sum(g['assim'].values())}\t{sum(g['unassim'].values())}\t"
                f"{' '.join(sorted(g['assim']))[:200]}\t{' '.join(sorted(g['unassim']))[:200]}\n")
print(len(groups), "stems")
