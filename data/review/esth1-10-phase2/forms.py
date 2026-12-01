"""Build data/decisions/Esth.forms.tsv: macrons decided in context (A) and the names (N). --write writes."""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
T = "(Claude, 2026-11-30)"
R = []
def f(ref, form, note): R.append((f"Esth.{ref.replace(':', '.')}", form, f"{note} {T}"))
A = "ablative"
for ref, forms, note in [
 ("1:1", "Indiā", "ablative with *ab*"), ("3:13", "Indiā", "ablative with *ab*"), ("8:9", "Indiā", "ablative with *ab*"), ("8:12", "Indiā", "ablative with *ab*"),
 ("1:5", "īdem", "nominative masculine with *rēx* (*rēx īdem*)"),
 ("1:6", "hyacinthina", "nominative plural with *vēla*; the preview's ablative wrong"),
 ("1:6", "porphyrīticō pyrīticō", "ablative with *solō*; *pyrītēs* (Gaffiot, Wiktionary) and the Greek -ίτης, -ιτικός by Castellio's model *porphyrītēs*: no source has the words"),
 ("1:6", "multīcia", "the long *ī* of *multīcia* (Gaffiot, Wiktionary)"), ("8:15", "multīciīs", "as 1:6"),
 ("1:7", "magnā cōpiā", "ablative of manner (*magnā cōpiā*)"),
 ("1:8", "lēgitimā", "ablative with *pōtātiōne*"),
 ("1:9-11", "rēgiā", "ablative with *in* (the palace)"), ("1:9-11", "rēgiē", "the adverb (*rēgiē corōnātam*)"), ("5:1", "rēgiē", "the adverb (*sē rēgiē vestit*)"),
 ("1:13", "īrā", "ablative (*vehementī incēnsus īrā*)"), ("2:1", "sēdātā īrā", "ablative absolute"), ("3:5", "īrā", "ablative with *plēnus*"), ("5:9", "īrā", "ablative with *plēnus*"),
 ("1:15", "rēgīnā", "ablative (*quid sit rēgīnā Vastī faciendum*)"),
 ("1:17", "dīvulgātā rēgīnā fāmā", "ablative absolute *dīvulgātā hāc dē rēgīnā fāmā*"),
 ("1:18", "Mēdiæ", "Media the country, *Mēdia* (Gaffiot, the settled *in Mēdiā*)"), ("10:2", "Mēdiæ", "as 1:18"),
 ("1:19", "Persicā Mēdicā", "ablative with *lēge*"), ("1:19", "eā", "ablative of comparison (*alterī, eā meliōrī*)"),
 ("1:20", "tuā sententiā pūblicātā", "ablative absolute *Hāc tuā … audītā sententiā, et … pūblicātā*"),
 ("1:22", "linguā", "ablative (*vernāculā linguā*)"), ("8:9", "linguā", "ablative (*populī linguā*)"),
 ("2:3", "Sūsa", "accusative plural (*in Sūsa caput rēgnī*); the preview's *Susā* is a person"), ("2:8", "Sūsa", "accusative plural"), ("3:15", "Sūsa", "nominative with *urbs*"),
 ("2:6", "Jechoniā", "ablative with *cum*"), ("10:3", "Jechoniā", "ablative with *cum*"),
 ("2:7", "venustā fīliā", "ablative (*faciē venustā*, *prō fīliā*)"),
 ("2:9", "rēgiā", "ablative (*ex rēgiā*)"),
 ("2:11", "eā", "ablative (*quid eā fieret*)"), ("2:13", "eā", "ablative with *cum*"),
 ("2:20", "tūtēlā", "ablative with *in*"),
 ("3:6", "sōlī", "dative of *sōlus* (*sōlī Mardochæō*)"), ("4:17", "sōlī", "dative of *sōlus* (*mihi sōlī*)"),
 ("3:8", "dispersa", "nominative with *nātiō*"),
 ("3:13", "audāciā firmā", "ablative (*potentiæ audāciā*, *firmā fidē*)"), ("3:13", "causa", "nominative (*pessimōrum sit malōrum causa*)"), ("3:13", "ūllā misericordiā veniā", "ablative with *sine*"),
 ("3:14", "perscrīptā sententiā", "ablative absolute"),
 ("4:5", "causa", "nominative (*quæ ejus causa foret*)"),
 ("4:11", "fēminave", "*fēmina* with *-ve*"), ("4:11", "hōc", "ablative (*hōc jam trīduō*)"),
 ("4:13", "rēgiā", "ablative with *in*"), ("4:14", "patria", "nominative with *domus*, as Neh 1:6"),
 ("4:17", "superbiā arrogantiā", "ablative"), ("4:17", "meā", "ablative with *tribū*"), ("4:17", "ūllā", "ablative with *rē*"),
 ("5:1", "Hīc", "the adverb (*Hīc rēx … dēsilit*)"), ("5:1", "rēgiā", "ablative with *in*"),
 ("6:2", "patefactā", "ablative with *conjūrātiōne*"), ("6:3", "eā", "ablative (*ex eā rē*)"), ("6:6", "Hīc", "the adverb (*Hīc Amān cōgitāns*)"),
 ("7:7", "vītā", "ablative with *prō*"), ("7:8", "vultus obvēlātur", "nominative singular; *obvēlō*, no source has the verb: *vēlō*"), ("7:8", "lectum", "the bed, *lectus* (settled *lectō, lectum*; Gaffiot), not *lēctum* from *legō*"), ("8:12", "lautitiā", "ablative with *cum*"), ("7:9", "eā", "ablative (*in eā*, the cross)"),
 ("8:5", "rēgiā", "ablative with *diciōne*"),
 ("8:12", "maximā ineptā īnsolentiā nostrā hūmānitāte ūniversā tōtā familiā tantā", "ablatives (*maximā … benignitāte*, *ineptā … īnsolentiā*, *ā nostrā probitāte*, *nostrā … hūmānitāte*, *cum ūniversā … gente*, *cum tōtā suā familiā*, *tantā cum īrācundiā*)"),
 ("8:12", "optimē", "the adverb (*optimē … meritum*)"), ("8:12", "ūtī", "the infinitive of *ūtor*"), ("8:12", "Macedonas", "the Greek accusative plural, short"), ("8:12", "dēsertōs", "*dēserō*"),
 ("8:15", "corōnā aureā", "ablative (*ingentīque corōnā … aureā*)"), ("8:16", "ortā", "ablative absolute with *lūce*"),
 ("8:15", "Sūsēnsī", "of Susa (*Sūsa*, *-ēnsis*)"), ("9:13", "Sūsēnsibus", "as 8:15"), ("9:15", "Sūsēnsēs", "as 8:15"), ("9:18", "Sūsēnsēs", "as 8:15"),
 ("9:4", "aulā", "ablative with *in*"), ("9:25", "rēgīnā", "ablative with *ā*"), ("9:28", "familiā", "ablative with *in*"), ("9:31", "sua", "accusative plural with *jejūnia*"),
 ("10:2", "potentiā", "ablative with *dē*"),
 ("10:3", "Græcā linguā Hebræā", "ablative with *in*"), ("10:3", "aulā rēgiā", "ablative with *in* (three places)"), ("10:3", "angustia", "nominative in the list"), ("10:3", "sua", "accusative plural with *mala*"), ("10:3", "aquā", "ablative with *abundāns*"), ("10:3", "ortāque", "ablative absolute"), ("10:3", "habitā", "ablative absolute with *quæstiōne*"),
]:
    for w in forms.split(): f(ref, w, note)
f("2:4", "Vastī", "ablative of *Vastis* (וַשְׁתִּי, patah: short *a*; the preview's *Vāst-* is *vāstus*), as *Semeis*, *Semeī*")
for ref, w in [("1:9-11","Vastim"),("1:12","Vastis"),("1:15","Vastī"),("1:16","Vastis"),("1:17","Vastim"),("1:19","Vastis"),("2:1","Vastim"),("2:17","Vastī")]: f(ref, w, "Vashti (וַשְׁתִּי), short *a*, as 2:4")
# every occurrence of a name, by the plain word
NAMES = [
 ("Estera Esteræ Esteram", {"Estera":"Estēra","Esterae":"Estēræ","Esteram":"Estēram"}, "Esther (אֶסְתֵּר, Ἐσθήρ, Brenton): long *ē* (Nathan, 2026-11-30, point 10)"),
 ("", {"Amane":"Āmāne","Amani":"Āmānī","Aman":"Āmān","Amanem":"Āmānem","Amanemque":"Āmānemque","Amanis":"Āmānis"}, "Haman (הָמָן): *Āmān* (Wiktionary, and the Hebrew's two qamets); one form in the book"),
 ("", {"Amadathae":"Amadāthæ"}, "Hammedatha (הַמְּדָתָא)"),
 ("", {"Agagaeus":"Agāgæus","Agagaeum":"Agāgæum","Agagaeo":"Agāgæō","Agagaei":"Agāgæī"}, "the Agagite (אֲגָגִי); endings of *-us*"),
 ("", {"Mamuchan":"Mamūchān","Mamuchanisque":"Mamūchānisque"}, "Memucan (מְמוּכָן)"),
 ("", {"Maumani":"Maūmānī"}, "Mehuman (מְהוּמָן), dative; *a-ū* two syllables"),
 ("", {"Harbonae":"Harbōnæ","Harbona":"Harbōna"}, "Harbona (חַרְבוֹנָא)"),
 ("", {"Zethari":"Zētharī"}, "Zethar (זֵתַר), dative"),
 ("", {"Charchanti":"Charchantī"}, "Carcas (כַּרְכַּס; the Latin's own ending), dative"),
 ("", {"Sethar":"Sēthār"}, "Shethar (שֵׁתָר)"), ("", {"Admatha":"Admātha"}, "Admatha (אַדְמָתָא)"), ("", {"Mares":"Mares"}, "Meres (מֶרֶס), short; the preview's *Marēs* is the plural of *mās*"),
 ("", {"Hegaeus":"Hēgæus","Hegaei":"Hēgæī"}, "Hegai (הֵגַי)"),
 ("", {"Sasagazi":"Sasagazī"}, "Shaashgaz (שַׁעַשְׁגַז), genitive"),
 ("", {"Bagathan":"Bagathān"}, "Bigthan (בִּגְתָן)"),
 ("", {"Athachus":"Athāchus","Athachum":"Athāchum","Athacho":"Athāchō"}, "Hathach (הֲתָךְ)"),
 ("", {"Sivan":"Sīvān"}, "the month (סִיוָן); no dictionary marks it"),
 ("", {"Pharsandatham":"Pharsandātham"}, "Parshandatha (פַּרְשַׁנְדָּתָא)"), ("", {"Dalphonem":"Dalphōnem"}, "Dalphon (דַּלְפוֹן)"), ("", {"Asphatham":"Asphātham"}, "Aspatha (אַסְפָּתָא)"), ("", {"Phoratam":"Phōrātam"}, "Poratha (פּוֹרָתָא)"),
 ("", {"Aridatham":"Arīdātham"}, "Aridatha (אֲרִידָתָא)"), ("", {"Arisaim":"Arīsaim"}, "Arisai (אֲרִיסַי)"), ("", {"Jezatham":"Jezāth" "am"}, "Vaizatha (וַיְזָתָא)"),
 ("", {"Phuraei":"Phūræī","Phuraeis":"Phūræīs","Phuraeorum":"Phūræōrum","Phuraeos":"Phūræōs"}, "Purim (פּוּרִים): *ū*, endings of *-us*"),
 ("", {"Gabatha":"Gabathā","Tharra":"Tharrā"}, "the Greek's Gabatha and Tharra (Γαβαθὰ, Θάῤῥα, Brenton), ablative with *cum*"),
 ("", {"Bugaeus":"Būgæus"}, "Haman's surname in the Greek (Βουγαῖος)"),
 ("", {"Dositheus":"Dōsitheus"}, "Gaffiot's long *ō*"),
]
V, c, v = {}, "", None
import re
for line in (ROOT / "text/draft/EST.usfm").read_text(encoding="utf-8").splitlines():
    if line.startswith("\\c "): c, v = line[3:].strip(), None
    elif line.startswith("\\v "):
        _, v, rest = line.split(" ", 2); V[f"{c}:{v}"] = rest
    elif v and line and not line.startswith("\\"): V[f"{c}:{v}"] += " " + line
for _, d, note in NAMES:
    used = set()
    for ref, t in V.items():
        for w in dict.fromkeys(re.findall(r"[A-Za-z]+", t)):
            x = w[0].upper() + w[1:]
            if ref == '9:31' and w == 'Estera':
                if x in d: used.add(x)
                continue
            if x in d and w[0].isupper() or w == "phuraeos" and x in d:
                f(ref, d[x], note); used.add(x)
    assert used == set(d), (d, used)
f("9:31", "Estērā", "ablative with *ab* (*ab Estērā rēgīnā*)"); f("9:31", "rēgīnā", "ablative with *ab*")
import re as _r
tu = [m.start() for m in _r.finditer(r"\btua\b", V["4:17"])]
for n, at in enumerate(tu, 1):
    ctx = V["4:17"][at - 12:at + 22]
    if "in tua potestate" in ctx or "tua manu" in ctx: f(f"4:17#{n}", "tuā", "ablative (*in tuā potestāte*, *tuā manū*)")
    else: f(f"4:17#{n}", "tua", "not the ablative (*tua placita*, accusative; *neque ego tua*, I thy servant, nominative)")
f("4:17", "līberā", "the imperative (*mēque hōc metū līberā*)"); f("4:17#4", "hōc", "ablative with *metū*")
f("8:6", "meæne", "*meæ* with the interrogative *-ne* (short), joined (`esth1-10-draft-fixes.md` §5.4)")
# 7:6: "Hic est" the pronoun, then the adverb
f("7:6#1", "Hic", "the pronoun (*Hic est … Āmān*)"); f("7:6#2", "Hīc", "the adverb (*Hīc, Āmāne … perturbātō*)")
# the independent proofreader's rows (p1-forms.tsv, 2026-11-30), each checked by Claude
for line in (Path(__file__).parent / "p1-forms.tsv").read_text(encoding="utf-8").splitlines()[1:]:
    if line.strip() and not line.startswith("Esth.8.6\tne\t"):  # 8:6 is now meæne (draft-fixes §5.4)
        R.append(tuple(line.split("\t")))
def k(r):
    n = [int(x) for x in re.findall(r"\d+", r[0])]; return n[:2]
R.sort(key=k)
dup = [x for x in {(a, b) for a, b, _ in R} if sum((a, b) == x for a, b, _ in R) > 1] if False else []
keys = [(a, b) for a, b, _ in R]
assert len(keys) == len(set(keys)), [x for x in keys if keys.count(x) > 1]
print(len(R), "rows")
if "--write" in sys.argv:
    (ROOT / "data/decisions/Esth.forms.tsv").write_text("id\tform\tnote\n" + "".join("\t".join(r) + "\n" for r in R), encoding="utf-8")
