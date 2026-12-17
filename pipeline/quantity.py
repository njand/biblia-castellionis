"""The audit's second pass (2026-12-17): words that differ from another form only by a vowel's length, where the words
around them decide which form is meant. The first pass traced every edited word to the printed one, and a macron
cannot fail that trace (*hoc* and *hōc* both trace to 1738's *hoc*), so these were missed (`data/review/hoc-ablative.md`).

Candidates, not decisions: each is a verse for a reader to check, with the reason it was picked.
    python -m pipeline.quantity [BOOK…]   → data/review/audit/<osis>-quantity.md and a count per book
"""
import re
import sys
import unicodedata

from pipeline import books, paths, tsv

WORD = re.compile(r"[A-Za-zÀ-ÿĀ-ž]+")
ABL_PREP = {"ā", "ab", "abs", "cum", "dē", "ē", "ex", "prō", "præ", "sine", "cōram", "tenus"}
ACC_PREP = {"ad", "per", "ob", "propter", "inter", "ante", "post", "trāns", "circā", "circum", "apud", "contrā",
            "adversus", "juxtā", "præter", "prope", "secundum", "ultrā", "intrā", "extrā", "suprā", "īnfrā", "ergā"}
# Third persons whose perfect differs from the present only by the stem vowel's length (venit / vēnit).
TENSE = {"venit", "invenit", "convenit", "pervenit", "advenit", "evenit", "devenit", "subvenit", "circumvenit",
         "supervenit", "intervenit", "obvenit", "provenit", "revenit", "fugit", "effugit", "profugit", "perfugit",
         "confugit", "refugit", "diffugit", "aufugit", "legit", "elegit", "collegit", "delegit", "perlegit", "relegit",
         "emit", "redemit", "coemit", "fodit", "effodit", "defodit", "suffodit", "comedit",
         # first persons plural (venimus / vēnimus)
         "venimus", "invenimus", "convenimus", "pervenimus", "advenimus", "evenimus", "fugimus", "effugimus",
         "confugimus", "refugimus", "profugimus", "legimus", "elegimus", "collegimus", "emimus", "redemimus", "fodimus"}
# edit / ēdit is left out: the settled text's 20 ēdit are all ēdere's present (puts forth), none edere's perfect.
PERFECT = re.compile(r"(?:āvit|ēvit|īvit|uit|xit|ssit|ērunt|ēre|āvimus|ēvimus|īvimus|uimus|ximus)$")
PRESENT = re.compile(r"(?:ant|ent|unt)$")
NOT_PRESENT = re.compile(r"(?:ērunt|erant|ssent|rent|ēbant|ābant|ēbunt|ābunt)$")
SHORT_WORDS = {"jūs", "rūs", "tūs", "plūs", "mūs", "sūs", "grūs", "pūs", "crūs", "ūs"}


def bare(word):
    return "".join(c for c in unicodedata.normalize("NFD", word) if unicodedata.category(c) != "Mn").lower()


def marked_long(word, i):
    """Is the vowel at letter index i of the word marked long?"""
    letters = unicodedata.normalize("NFC", word)
    return i < len(letters) and unicodedata.normalize("NFD", letters[i])[1:2] == "̄"


def fourth_stems(rows):
    """Stems of fourth-declension nouns, from the -ūs forms the settled text marks (manūs, spīritūs)."""
    stems = set()
    for row in rows:
        for w in WORD.findall(row["text"]):
            if w.endswith("ūs") and len(w) >= 5 and w.lower() not in SHORT_WORDS:
                stems.add(bare(w)[:-2])
    return stems


# An ablative after hoc must be a noun or adjective: the settled text must also have its stem in another case
# (tempore: temporis; diē: diem; cōnsiliō: cōnsilium), which a verb (teneō, facere, vidē) does not.
OTHER_CASES = {"ō": ("um", "ōrum", "us", "īs"), "ā": ("am", "ārum", "æ"), "ē": ("em", "ērum", "ēs"),
               "e": ("is", "ibus", "um")}


ADVERBS = {"certō", "prīmō", "subitō", "tantō", "quantō", "eō", "quō", "porrō", "ergō", "rārō", "crēbrō", "sērō",
           "meritō", "cōnsultō", "falsō", "immeritō", "postrēmō", "dēnuō", "ūnā", "intereā", "posteā", "anteā",
           "frūstrā", "contrā", "suprā", "īnfrā", "circā", "ultrā", "intrā", "extrā", "juxtā", "bene", "male", "valdē",
           "ferē", "facile", "prope", "saepe", "sine", "inde", "unde", "ante", "fortasse", "rūrsus", "deinde", "nē", "ē"}


def vocabulary(rows):
    return {w.lower() for row in rows for w in WORD.findall(row["text"])}


def ablative(word, vocab):
    """Is the word an ablative noun or adjective, judged by its ending and the other cases of its stem?"""
    ending = word[-1:]
    if ending not in OTHER_CASES or len(word) < 3 or (ending == "e" and word.endswith(("re", "isse"))):
        return False
    if word in ADVERBS:
        return False
    stem = word[:-1]
    if ending == "ō" and not any(stem + n in vocab for n in ("us", "ōrum")) \
            and any(stem + v in vocab for v in ("unt", "it", "ōte", "at", "et")):
        return False   # a verb: faciō (faciunt), scītō (scītōte); audītō has audītus, so stays
    if ending == "e" and any(stem + n in vocab for n in ("ia", "ium")):
        return False   # an i-stem neuter, nominative or accusative: omne (omnia), trīste; its ablative is -ī
    return any(stem + other in vocab for other in OTHER_CASES[ending])


ACCUSATIVE = re.compile(r"(?:um|em|ōs|ās|ēs|a)$")
PREP = ABL_PREP | ACC_PREP | {"in", "sub", "super", "subter"}
ESSE = {"sum", "es", "est", "sumus", "estis", "sunt", "esse", "erat", "fuit", "fuerat", "esset", "sit", "essem",
        "erit", "fierī", "fīat", "fit", "fuisse", "fuisset"}
PRESENCE = ("ades", "adsu", "adfu", "adest", "manē", "māns", "sedē", "stātis", "agis", "agitis")
HIC_NOUNS = {"homō", "populus", "locus", "sermō", "liber", "mundus", "vir", "puer", "diēs", "mēnsis", "annus",
             "fīlius", "numerus", "lapis", "mōns", "fundus", "terminus"}
SETTING = {"sōl", "sōlis", "sōle", "lūna", "lūnæ"}
MAL = {"mala", "malum", "malus", "malī", "malō", "malīs", "malōrum"}
MAL_LONG = {"mālum", "mālus", "māla", "mālī", "mālīs", "mālōrum"}
APPLE = ("pūnic", "aure", "putāmin", "silvestr", "arbor")
MEASURE = ("cubit", "ped", "digit", "palm", "stadi")
FREE = ESSE | {"servus", "sīve", "neque", "nec", "vocātus", "līberque"}


def object_before(prev, prev2):
    """Does an accusative stand just before (and not as a preposition's object)?"""
    return (bool(ACCUSATIVE.search(prev)) and len(prev) > 2 and not prev.endswith(("ōrum", "ārum", "ium"))
            and prev2 not in PREP)


def more_pairs(w, b, k, low, text):
    """The pairs added 2026-12-17 (docs/audit-plan.md §6): hic / hīc, occidō / occīdō, cadō / cædō, jacere / jacēre,
    solum / sōlum, latus / lātus, malum / mālum, liber / līber. Returns the reason, or ''."""
    prev, nxt = (low[k - 1] if k else ""), (low[k + 1] if k + 1 < len(low) else "")
    prev2 = low[k - 2] if k > 1 else ""
    near = {prev, nxt}
    if w == "hic":
        if nxt in ("ego", "tū", "nōs", "vōs"):
            return "hic before a pronoun subject: hīc (here, then)?"
        if any(x.startswith(PRESENCE) for x in near) or re.search(r"\bnōn est hic\s*[,.;:?!]", text, re.I):
            return "hic beside a verb of being here: hīc?"
    if w == "hīc" and nxt in HIC_NOUNS:
        return f"hīc before {nxt}: hic (this)?"
    if b.startswith("occid") and not b.startswith(("occident", "occidu")):
        setting = any(x in SETTING for x in low)
        if w.startswith("occid") and not setting:
            return f"{w} (falls, sets) with no sun or moon: occīd- (kills)?"
        if w.startswith("occīd") and setting:
            return f"{w} (kills) beside the sun or moon: occid- (sets)?"
    if b.startswith("cecid"):
        if w.startswith("cecid") and object_before(prev, prev2):
            return f"{w} (fell) after an accusative: cecīd- (struck)?"
        if w.startswith("cecīd") and not object_before(prev, prev2):
            return f"{w} (struck) with no object before it: cecid- (fell)?"
    if w == "jacere" and not object_before(prev, prev2):
        return "jacere (throw) with no object before it: jacēre (lie)?"
    if w == "jacēre" and object_before(prev, prev2):
        return "jacēre (lie) after an accusative: jacere (throw)?"
    if w == "sōlum" and (prev in ("in", "per", "ad", "super", "ejus", "nātāle", "omne", "tōtum", "plānum", "āridum")
                         or (len(prev) > 4 and prev.endswith(("æ", "ī")) and prev not in ("illī", "ipsī", "istī"))):
        return "sōlum (only) after a genitive or preposition: solum (ground)?"
    if w == "solum" and (prev in ("nōn", "nec", "neque", "mē", "tē", "eum", "eam") or nxt in ("sed", "vērum")):
        return "solum (ground) as only: sōlum?"
    if w == "lātus" and not near & ESSE:
        return "lātus (carried, wide) with no esse: latus (side)?"
    if w == "latus" and any(x.startswith(MEASURE) for x in near):
        return "latus (side) beside a measure: lātus (wide)?"
    if w in MAL and any(x.startswith(APPLE) for x in near):
        return f"{w} (evil) beside a fruit or tree word: māl- (apple, mast)?"
    if w in MAL_LONG and not any(x.startswith("pūnic") for x in near):
        return f"{w} (apple, mast, cheek): check the sense"
    if w == "liber" and near & FREE:
        return "liber (book) beside esse or servus: līber (free)?"
    return ""


def candidates(rows, stems, vocab=None):
    vocab = vocabulary(rows) if vocab is None else vocab
    out = []
    for row in rows:
        ws = WORD.findall(row["text"])
        low = [w.lower() for w in ws]
        perfects = sum(1 for w in low if PERFECT.search(w))
        presents = sum(1 for w in low if len(w) > 4 and PRESENT.search(w) and not NOT_PRESENT.search(w))
        for k, w in enumerate(low):
            prev, nxt = (low[k - 1] if k else ""), (low[k + 1] if k + 1 < len(low) else "")
            b = bare(w)
            why = more_pairs(w, b, k, low, row["text"])
            if why:
                pass
            elif w == "hoc" and (prev in ABL_PREP - {"cum"} or ablative(nxt, vocab)):
                why = "hoc beside an ablative: hōc?"
            elif w == "hōc" and (prev in ACC_PREP or nxt in ("est", "erat", "fuit", "sit", "esse")):
                why = "hōc as accusative or nominative: hoc?"
            elif b in TENSE and w == b and perfects and not presents:
                why = f"present {w} among perfects: perfect?"
            elif b in TENSE and w != b and presents and not perfects:
                why = f"perfect {w} among presents: present?"
            elif b.endswith("us") and b[:-2] in stems and w.endswith("us"):
                if prev in ACC_PREP or nxt.endswith(("ās", "ōs")) or prev.endswith(("ās", "ōs")):
                    why = f"{w} with an accusative plural beside it: -ūs?"
            elif b.endswith("us") and b[:-2] in stems and w.endswith("ūs") and ws[k][:1].islower():
                if (prev in ABL_PREP - {"cum"}) or (nxt.endswith("us") and not nxt.endswith(("ūs", "mus", "bus", "jus")) and len(nxt) > 3):
                    why = f"{w} beside a nominative singular or an ablative: -us?"
            if why:
                out.append((row["id"], ws[k], why, row["text"]))
    return out


def write(osis, vocab=None):
    rows = tsv.read(paths.DATA / "gold" / f"{osis}.tsv")
    found = candidates(rows, fourth_stems(rows), vocab)
    path = paths.DATA / "review" / "audit" / f"{osis}-quantity.md"
    if not found:
        path.unlink(missing_ok=True)
        return 0
    lines = [f"# {osis}: words whose length decides their form (the audit's second pass)", "",
             "Candidates from `python -m pipeline.quantity` (`docs/audit-plan.md` §6): check each verse; most will be right.",
             f"{len(found)} candidates.", ""]
    for vid, word, why, text in found:
        lines.append(f"- **{vid}** *{word}*: {why}  \n  {text}")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    return len(found)


def main(argv):
    chosen = books.select(argv) if argv else books.BOOKS
    golds = [g for g in (paths.DATA / "gold").glob("*.tsv")]
    vocab = set().union(*(vocabulary(tsv.read(g)) for g in golds))   # every settled book's words
    total = 0
    for book in chosen:
        if (paths.DATA / "gold" / f"{book.osis}.tsv").exists():
            n = write(book.osis, vocab)
            total += n
            print(f"{book.osis:8} {n}")
    print("total", total)


if __name__ == "__main__":
    main(sys.argv[1:])
