"""Stage 3: decide each stem key and compare with the edition (data/gold) and the drafts' previews; write decide.tsv."""
import re
from collections import Counter, defaultdict
from pathlib import Path

from verbs import ROOT, bare, key_of

HERE = Path(__file__).parent
# the context's pattern (survey, data/review/assimilation-survey.md): True = keep the prefix unassimilated
DEFAULT = {"adc": False, "adq": True, "adf": True, "adg": True, "adl": True, "adn": True, "adp": False, "adr": False,
           "adsp": False, "adsc": False, "adst": True, "ads": True, "adt": False, "conl": True, "conm": False,
           "conp": False, "conb": False, "conr": False, "inl": True, "inm": False, "inp": False, "inb": False,
           "inr": True, "obc": False, "obf": False, "obp": False, "subc": False, "subf": False, "subg": False,
           "subm": False, "subp": False, "subr": True}
PREFIXES = sorted(DEFAULT, key=len, reverse=True)


def clear(x, y, n):
    """'u' / 'a' where one side is at least twice the other with n hits in all, else None."""
    if x + y < n:
        return None
    return "u" if x >= 2 * y else "a" if y >= 2 * x else None


def decide(u, a, uc, ucic, ac, acic):
    ctx = next(p for p in PREFIXES if u.startswith(p))
    cl, ci = clear(uc, ac, 20), clear(ucic, acic, 10)
    if cl and not (ci and ci != cl):
        return cl == "u", "classical", ctx
    if ci and not cl:
        return ci == "u", "Cicero", ctx
    return DEFAULT[ctx], "pattern" + (" (classical and Cicero disagree)" if cl and ci else ""), ctx


counts = {}
for line in (HERE / "verbs.tsv").read_text(encoding="utf-8").splitlines()[1:]:
    u, a, *n = line.split("\t")
    counts[(u, a)] = list(map(int, n))
edition = defaultdict(Counter)   # key -> Counter of the edition's words
for p in (ROOT / "data/gold").glob("*.tsv"):
    for line in p.read_text(encoding="utf-8").splitlines()[1:]:
        f = line.split("\t")
        if len(f) > 1:
            for w in re.findall(r"[^\W\d_]+", f[1]):
                b = bare(w)
                k = key_of(b)
                if k:
                    edition[k][b] += 1
rows = []
for k, n in sorted(counts.items()):
    keep, why, ctx = decide(*k, *n)
    words = edition.get(k, Counter())
    u_tok = sum(c for w, c in words.items() if w.startswith(k[0]))
    a_tok = sum(c for w, c in words.items() if w.startswith(k[1]))
    want = k[0] if keep else k[1]
    flips = sum(c for w, c in words.items() if not w.startswith(want))
    rows.append((ctx, k[0], k[1], *n, "ad-" if keep else "assim", why, u_tok, a_tok, flips,
                 " ".join(sorted(w for w in words if not w.startswith(want)))[:300]))
with open(HERE / "decide.tsv", "w", encoding="utf-8", newline="\n") as f:
    f.write("ctx\tunassim\tassim\tu_class\tu_cic\ta_class\ta_cic\tdecision\tby\tgold_unassim\tgold_assim\tflips\tflip_words\n")
    for r in rows:
        f.write("\t".join(map(str, r)) + "\n")
tot = sum(r[11] for r in rows)
print(len(rows), "keys;", sum(1 for r in rows if r[11]), "keys with words to respell;", tot, "tokens")
for r in rows:
    if r[11]:
        print(f"{r[1]:9}/{r[2]:9} cl {r[3]}:{r[5]} cic {r[4]}:{r[6]} -> {r[7]:5} by {r[8]:10} gold {r[9]}:{r[10]} flips {r[11]}: {r[12][:90]}")
