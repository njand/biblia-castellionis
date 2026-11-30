"""Stage 4: from decide.tsv (with Claude's curation below), the settled words to respell (one Apply line per word),
the rule rows to reject and the stem/word rules to add. Writes items.md, rules-reject.tsv, rules-add.tsv here."""
import re
import unicodedata
from collections import defaultdict
from pathlib import Path

from verbs import ROOT, bare

HERE = Path(__file__).parent
# words that only look like compounds: names, other words (bare forms; prefixes match)
NOT = ("astaroth", "astoreth", "asthamoa", "assir", "assur", "adramelech", "adramytt", "adriel", "adria", "allon",
       "annas", "annam", "assuer", "collyr", "illac", "illoque", "illene", "allior", "assament", "assand", "collium",
       "asser", "asseres", "asseribus", "aggreg", "submoen", "adquir", "adquis", "acquir", "acquis")
NOT_EXACT = {"asser", "asseres", "asseribus"}   # assum: the noun/roast is not in the text, but keep exact
# Claude's calls where a key merges two words or the counts mislead (assimilation-survey.md, this pass)
OVERRIDE = {("adqui", "acqui"): "a",     # acquiēscō: Cicero 0 : 16; adquīrō is decision 81's (already ad-)
            ("adstri", "astri"): "u",    # adstringō 40 : 22, 9 : 7 (the key caught astrum)
            ("inmis", "immis"): "a"}     # immittō: inmitt-/inmis- 157 : 285 classical, Cicero 13 : 9: in + m's pattern
rows = [l.split("\t") for l in (HERE / "decide.tsv").read_text(encoding="utf-8").splitlines()[1:]]
want = {}
why = {}
for r in rows:
    ctx, u, a, uc, ucic, ac, acic, dec, by, gu, ga, flips, fw = r
    d = OVERRIDE.get((u, a), "u" if dec == "ad-" else "a")
    want[(u, a)] = d
    why[(u, a)] = f"classical {uc} : {ac}, Cicero {ucic} : {acic}; " + (
        "Claude's call (assimilation-survey.md)" if (u, a) in OVERRIDE else by)


def excluded(b):
    return b in NOT_EXACT or any(b.startswith(x) for x in NOT if x not in NOT_EXACT)


def respell(word, frm, to):
    """The word (with marks and capitals) with its first len(frm) letters (bare) replaced by `to`."""
    nfd = unicodedata.normalize("NFD", word)
    out, i, letters = [], 0, 0
    # walk letters, keeping combining marks attached to the letter after the prefix
    chars = list(nfd)
    k = 0
    while k < len(chars) and letters < len(frm):
        if unicodedata.category(chars[k]) != "Mn":
            letters += 1
        k += 1
    while k < len(chars) and unicodedata.category(chars[k]) == "Mn":   # a mark on the prefix's last letter (none expected)
        k += 1
    rest = unicodedata.normalize("NFC", "".join(chars[k:]))
    head = to if not word[0].isupper() else to[0].upper() + to[1:]
    return head + rest


from verbs import key_of  # noqa: E402
items = []
for p in sorted((ROOT / "data/gold").glob("*.tsv")):
    for line in p.read_text(encoding="utf-8").splitlines()[1:]:
        f = line.split("\t")
        if len(f) < 2:
            continue
        vid, text = f[0], f[1]
        for m in re.finditer(r"[^\W\d_]+", text):
            w = m.group(0)
            b = bare(w)
            k = key_of(b)
            if not k or k not in want or excluded(b):
                continue
            u, a = k
            good = u if want[k] == "u" else a
            bad = a if want[k] == "u" else u
            if not b.startswith(bad):
                continue
            # prefix letters to swap: the prefix part of the keys (keys share their last 2 letters)
            pb, pg = bad[:-2], good[:-2]
            new = respell(w, pb, pg)
            # context: the word with its neighbour so the Apply is unique in the verse
            s, e = m.start(), m.end()
            before = text[:s].split()[-1:] if text[:s].strip() else []
            ctx_old = (" ".join(before) + " " if before else "") + w
            ctx_new = (" ".join(before) + " " if before else "") + new
            if text.count(w) == 1:
                ctx_old, ctx_new = w, new
            if text.count(ctx_old) != 1:
                after = text[e:].split()[:1]
                ctx_old += (" " + after[0]) if after else ""
                ctx_new += (" " + after[0]) if after else ""
            items.append((vid, w, new, ctx_old.strip(), ctx_new.strip(), k))
by_key = defaultdict(list)
for it in items:
    by_key[it[5]].append(it)
with open(HERE / "items.md", "w", encoding="utf-8", newline="\n") as f:
    n = 0
    for k in sorted(by_key, key=lambda k: (k[0][:3], k)):
        u, a = k
        good = u if want[k] == "u" else a
        f.write(f"\n### *{good}-* (was *{a if good == u else u}-*): {why[k]}\n\n")
        for vid, w, new, co, cn, _ in by_key[k]:
            n += 1
            ref = vid.replace(".", " ", 1).replace(".", ":")
            f.write(f"{n}. **{ref}** *{w}* → *{new}*.\n    **Apply:** `{vid}` la: `{co}` → `{cn}`\n")
print(len(items), "words in", len({i[0] for i in items}), "verses;", len(by_key), "stems")
# rules: approved rows whose output now has the wrong prefix; and stems to add (old wrong stem -> right stem)
lines = (ROOT / "data/rules/orthography.tsv").read_text(encoding="utf-8").splitlines()
reject, add = [], []
for line in lines[1:]:
    f = line.split("\t")
    if len(f) < 4 or f[3] != "approved":
        continue
    k = key_of(bare(f[1]))
    if k and k in want and not excluded(bare(f[1])):
        good = k[0] if want[k] == "u" else k[1]
        if not bare(f[1]).startswith(good):
            reject.append(line)
for k, d in sorted(want.items()):
    if k not in by_key:
        continue
    u, a = k
    good, bad = (u, a) if d == "u" else (a, u)
    clean = all(not excluded(it[1].lower()) for it in by_key[k])
    add.append(f"{bad}\t{good}\tstem\tapproved\t{why[k]} (classical evidence; assimilation-survey.md, 2026-11-30)")
(HERE / "rules-reject.tsv").write_text("\n".join(reject) + "\n", encoding="utf-8")
(HERE / "rules-add.tsv").write_text("\n".join(add) + "\n", encoding="utf-8")
print(len(reject), "rule rows to reject;", len(add), "stem rules to add")
