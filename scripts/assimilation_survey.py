"""Assimilation survey: for each prefix + following sound, stem pairs (unassimilated, assimilated) counted in the corpus
(`pipeline latin attest --count`, prefix match): classical-era hits (republican, classical, augustan, silver) and
Cicero's. Writes survey.tsv beside this script; prints progress."""
import re
import subprocess
import sys
from pathlib import Path

ROOT = "C:/Users/nathanjamesanderson/Documents/biblia-castellionis"
OUT = Path(ROOT) / "data/calibration/assimilation.tsv"
CLASSICAL = ("republican", "classical", "augustan", "silver")
# context: [(unassimilated stem, assimilated stem)]; stems chosen so that neither spelling starts another common word
GROUPS = {
    "ad+c": [("adcurr", "accurr"), ("adced", "acced"), ("adcess", "access"), ("adcip", "accip"), ("adcept", "accept"),
             ("adcend", "accend"), ("adcus", "accus"), ("adcommod", "accommod"), ("adcumb", "accumb"),
             ("adcumul", "accumul"), ("adcing", "accing"), ("adcid", "accid"), ("adcol", "accol")],
    "ad+f": [("adfer", "affer"), ("adfat", "affat"), ("adfect", "affect"), ("adfic", "affic"), ("adfig", "affig"),
             ("adfin", "affin"), ("adfirm", "affirm"), ("adflict", "afflict"), ("adflig", "afflig"), ("adflu", "afflu"),
             ("adflat", "afflat"), ("adfabil", "affabil"), ("adfing", "affing"), ("adfix", "affix"), ("adfulg", "affulg")],
    "ad+g": [("adgred", "aggred"), ("adgress", "aggress"), ("adglomer", "agglomer"), ("adgrav", "aggrav"),
             ("adgreg", "aggreg")],
    "ad+l": [("adloqu", "alloqu"), ("adlocut", "allocut"), ("adlic", "allic"), ("adlig", "allig"), ("adlat", "allat"),
             ("adlab", "allab"), ("adlev", "allev"), ("adluit", "alluit"), ("adlex", "allex")],
    "ad+m": [("admov", "ammov"), ("admir", "ammir"), ("admitt", "ammitt"), ("admon", "ammon"), ("adminis", "amminis")],
    "ad+n": [("adnunti", "annunti"), ("adnu", "annu"), ("adnot", "annot"), ("adnect", "annect"), ("adnex", "annex")],
    "ad+p": [("adpar", "appar"), ("adpell", "appell"), ("adpet", "appet"), ("adplic", "applic"), ("adprob", "approb"),
             ("adpon", "appon"), ("adport", "apport"), ("adprehend", "apprehend"), ("adprim", "apprim"),
             ("adpropinqu", "appropinqu"), ("adposit", "apposit")],
    "ad+r": [("adrog", "arrog"), ("adrip", "arrip"), ("adrid", "arrid"), ("adrect", "arrect"), ("adrig", "arrig")],
    "ad+s+vowel": [("adsent", "assent"), ("adserv", "asserv"), ("adsid", "assid"), ("adsuesc", "assuesc"),
                   ("adsuet", "assuet"), ("adsever", "assever"), ("adsimil", "assimil"), ("adsert", "assert"),
                   ("adsequ", "assequ"), ("adsign", "assign"), ("adsurg", "assurg"), ("adsist", "assist"),
                   ("adsum", "assum"), ("adsunt", "assunt"), ("adsit", "assit")],
    "ad+sp/sc/st": [("adspic", "aspic"), ("adspect", "aspect"), ("adsperg", "asperg"), ("adspir", "aspir"),
                    ("adscend", "ascend"), ("adscens", "ascens"), ("adscisc", "ascisc"), ("adscrib", "ascrib"),
                    ("adscript", "ascript"), ("adstring", "astring"), ("adstru", "astru"), ("adstit", "astit"),
                    ("adstant", "astant")],
    "ad+t": [("adtend", "attend"), ("adting", "atting"), ("adtent", "attent"), ("adtrib", "attrib"),
             ("adtoll", "attoll"), ("adtrah", "attrah"), ("adtract", "attract"), ("adtonit", "attonit")],
    "ad+q": [("adquir", "acquir"), ("adquisi", "acquisi"), ("adquiesc", "acquiesc")],
    "con+l": [("conloc", "colloc"), ("conlig", "collig"), ("conlect", "collect"), ("conlab", "collab"),
              ("conlaud", "collaud"), ("conleg", "colleg"), ("conloqu", "colloqu"), ("conlocut", "collocut"),
              ("conlat", "collat"), ("conlid", "collid"), ("conlis", "collis")],
    "con+m": [("conmov", "commov"), ("conmitt", "committ"), ("conmun", "commun"), ("conmemor", "commemor"),
              ("conmend", "commend"), ("conmod", "commod"), ("conmisc", "commisc"), ("conminat", "comminat")],
    "con+p": [("conpar", "compar"), ("conpon", "compon"), ("conposit", "composit"), ("conplect", "complect"),
              ("conplet", "complet"), ("conprehend", "comprehend"), ("conpell", "compell"), ("conpleb", "compleb")],
    "con+b": [("conbur", "combur"), ("conbust", "combust"), ("conbib", "combib")],
    "con+r": [("conrump", "corrump"), ("conrupt", "corrupt"), ("conrip", "corrip"), ("conrig", "corrig"),
              ("conrect", "correct"), ("conrog", "corrog"), ("conrad", "corrad")],
    "in+l": [("inlust", "illust"), ("inlig", "illig"), ("inlat", "illat"), ("inlumin", "illumin"),
             ("inlaes", "illaes"), ("inlecebr", "illecebr"), ("inlit", "illit"), ("inlabor", "illabor"),
             ("inlicit", "illicit"), ("inlud", "illudo"), ("inlex", "illex")],
    "in+m": [("inmort", "immort"), ("inmens", "immens"), ("inmund", "immund"), ("inmin", "immin"),
             ("inmol", "immol"), ("inmitt", "immitt"), ("inmun", "immun"), ("inmerit", "immerit"),
             ("inmodic", "immodic"), ("inmobil", "immobil"), ("inmatur", "immatur"), ("inman", "imman")],
    "in+p": [("inpi", "impi"), ("inpon", "impon"), ("inposit", "imposit"), ("inpell", "impell"), ("inpet", "impet"),
             ("inperat", "imperat"), ("inped", "imped"), ("inplic", "implic"), ("inple", "imple"), ("inpun", "impun"),
             ("inprob", "improb"), ("inpend", "impend"), ("inprud", "imprud"), ("inpot", "impot")],
    "in+b": [("inbecill", "imbecill"), ("inbu", "imbu"), ("inbell", "imbell")],
    "in+r": [("inrit", "irrit"), ("inrump", "irrump"), ("inrupt", "irrupt"), ("inrig", "irrig"), ("inris", "irris"),
             ("inrid", "irrid"), ("inrepar", "irrepar"), ("inrevoc", "irrevoc")],
    "ob+c": [("obcurr", "occurr"), ("obcid", "occid"), ("obcult", "occult"), ("obcup", "occup"), ("obcas", "occas"),
             ("obcurs", "occurs")],
    "ob+f": [("obfend", "offend"), ("obfens", "offens"), ("obfer", "offer"), ("obfic", "offic"), ("obfund", "offund")],
    "ob+p": [("obpon", "oppon"), ("obposit", "opposit"), ("obprim", "opprim"), ("obpress", "oppress"),
             ("obpugn", "oppugn"), ("obportun", "opportun"), ("obpet", "oppet")],
    "sub+c": [("subced", "succed"), ("subcess", "success"), ("subcurr", "succurr"), ("subcend", "succend"),
              ("subcumb", "succumb"), ("subcens", "succens")],
    "sub+f": [("subfic", "suffic"), ("subfer", "suffer"), ("subfrag", "suffrag"), ("subfund", "suffund"),
              ("subfoc", "suffoc"), ("subfug", "suffug")],
    "sub+g": [("subger", "sugger"), ("subgest", "suggest")],
    "sub+m": [("submov", "summov"), ("submitt", "summitt"), ("submiss", "summiss"), ("submot", "summot")],
    "sub+p": [("subplic", "supplic"), ("subplex", "supplex"), ("subple", "supple"), ("subpon", "suppon"),
              ("subposit", "supposit"), ("subped", "supped"), ("subprim", "supprim"), ("subpet", "suppet"),
              ("subport", "support")],
    "sub+r": [("subrip", "surrip"), ("subrig", "surrig"), ("subrept", "surrept"), ("subrog", "surrog")],
    "ex+s": [("exspect", "expect"), ("exsul", "exul"), ("exsil", "exil"), ("exsurg", "exurg"), ("exsist", "exist"),
             ("exsting", "exting"), ("exstinct", "extinct"), ("exsequ", "exequ"), ("exsecut", "execut"),
             ("exspir", "expir"), ("exsult", "exult"), ("exsangu", "exangu"), ("exstru", "extru"),
             ("exsuper", "exuper"), ("exsicc", "exicc"), ("exsolv", "exolv"), ("exsort", "exort")],
    "trans+": [("transduc", "traduc"), ("transduct", "traduct"), ("transiect", "traiect"), ("transic", "traic"),
               ("transmitt", "tramitt"), ("transnat", "tranat"), ("transpon", "trapon")],
    "-mpt-/-mt-": [("sumpt", "sumt"), ("sumpser", "sumser"), ("sumpsi", "sumsi"), ("contempt", "contemt"),
                   ("contempsi", "contemsi"), ("empt", "emt"), ("prompt", "promt"), ("exempt", "exemt"),
                   ("redempt", "redemt"), ("tempt", "temt")],
}


def counts(stem):
    out = subprocess.run([sys.executable, "-m", "pipeline", "latin", "attest", "--count", "--near", "0", stem + "*"],
                         capture_output=True, text=True, encoding="utf-8", cwd=ROOT).stdout
    eras = {}
    if "eras" in out:
        eras = {k: int(v) for k, v in re.findall(r"(\w+) (\d+)", out.split("eras", 1)[1].split("by author")[0])}
    cic = re.search(r"Cicero (\d+)", out)
    total = re.search(r"(\d+) hit", out)
    return sum(eras.get(e, 0) for e in CLASSICAL), int(cic[1]) if cic else 0, int(total[1]) if total else 0


with OUT.open("w", encoding="utf-8", newline="\n") as f:
    f.write("context\tunassimilated\tclassical\tcicero\tall\tassimilated\tclassical\tcicero\tall\n")
    for ctx, pairs in GROUPS.items():
        for a, b in pairs:
            ca, cb = counts(a), counts(b)
            f.write(f"{ctx}\t{a}\t{ca[0]}\t{ca[1]}\t{ca[2]}\t{b}\t{cb[0]}\t{cb[1]}\t{cb[2]}\n")
            f.flush()
        print(ctx, "done", flush=True)
