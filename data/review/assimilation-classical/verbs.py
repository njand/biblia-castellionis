"""Stage 2: for every stem key (prefix + 2 letters) found in the edition's words, both spellings counted in the corpus
(classical eras and Cicero), cached in verbs.tsv; resumable."""
import re
import subprocess
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path("C:/Users/nathanjamesanderson/Documents/biblia-castellionis")
HERE = Path(__file__).parent
CLASSICAL = ("republican", "classical", "augustan", "silver")
MAP = [("acc", "adc"), ("acq", "adq"), ("aff", "adf"), ("agg", "adg"), ("all", "adl"), ("ann", "adn"), ("app", "adp"),
       ("arr", "adr"), ("asp", "adsp"), ("asc", "adsc"), ("ast", "adst"), ("ass", "ads"), ("att", "adt"),
       ("coll", "conl"), ("comm", "conm"), ("comp", "conp"), ("comb", "conb"), ("corr", "conr"), ("ill", "inl"),
       ("imm", "inm"), ("imp", "inp"), ("imb", "inb"), ("irr", "inr"), ("occ", "obc"), ("off", "obf"), ("opp", "obp"),
       ("succ", "subc"), ("suff", "subf"), ("sugg", "subg"), ("summ", "subm"), ("supp", "subp"), ("surr", "subr")]


def bare(w):
    w = unicodedata.normalize("NFD", w.replace("æ", "ae").replace("œ", "oe").replace("Æ", "Ae"))
    return "".join(c for c in w if unicodedata.category(c) != "Mn").lower().replace("j", "i").replace("v", "u")


def key_of(w):
    """(unassimilated key, assimilated key) of a word, or None."""
    for a, u in MAP:
        if w.startswith(a) and len(w) >= len(a) + 2:
            rest = w[len(a):len(a) + 2]
            return u + rest, a + rest
        if w.startswith(u) and len(w) >= len(u) + 2:
            rest = w[len(u):len(u) + 2]
            return u + rest, a + rest
    return None


def counts(stem):
    out = subprocess.run([sys.executable, "-m", "pipeline", "latin", "attest", "--count", "--near", "0", stem + "*"],
                         capture_output=True, text=True, encoding="utf-8", cwd=ROOT).stdout
    eras = {}
    if "eras" in out:
        eras = {k: int(v) for k, v in re.findall(r"(\w+) (\d+)", out.split("eras", 1)[1].split("by author")[0])}
    cic = re.search(r"Cicero (\d+)", out)
    return sum(eras.get(e, 0) for e in CLASSICAL), int(cic[1]) if cic else 0


if __name__ == "__main__":
    words = set()
    for p in (ROOT / "data/gold").glob("*.tsv"):
        for line in p.read_text(encoding="utf-8").splitlines()[1:]:
            f = line.split("\t")
            if len(f) > 1:
                words.update(bare(w) for w in re.findall(r"[^\W\d_]+", f[1]))
    for p in (ROOT / "text/draft").glob("*.preview.usfm"):
        words.update(bare(w) for w in re.findall(r"[^\W\d_]+", p.read_text(encoding="utf-8")))
    for line in (ROOT / "data/rules/orthography.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        f = line.split("\t")
        if len(f) >= 2:
            words.update((bare(f[0]), bare(f[1])))
    keys = sorted({k for w in words if (k := key_of(w))})
    out = HERE / "verbs.tsv"
    done = set()
    if out.exists():
        done = {tuple(l.split("\t")[:2]) for l in out.read_text(encoding="utf-8").splitlines()[1:]}
    else:
        out.write_text("unassim\tassim\tu_class\tu_cic\ta_class\ta_cic\n", encoding="utf-8")
    print(len(keys), "keys;", len(done), "done", flush=True)
    with out.open("a", encoding="utf-8", newline="\n") as f:
        for u, a in keys:
            if (u, a) in done:
                continue
            cu, ca = counts(u), counts(a)
            f.write(f"{u}\t{a}\t{cu[0]}\t{cu[1]}\t{ca[0]}\t{ca[1]}\n")
            f.flush()
