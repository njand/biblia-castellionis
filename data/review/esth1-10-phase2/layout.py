"""Build data/decisions/Esth.layout.tsv: each row is the draft's own verse with the changes listed here (each old text
must match once), so that its words are the draft's. Run from the repository root; --write writes."""
import re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
V, c, v = {}, "", None
for line in (ROOT / "text/draft/EST.usfm").read_text(encoding="utf-8").splitlines():
    if line.startswith("\\c "):
        c, v = line[3:].strip(), None
    elif line.startswith("\\v "):
        _, v, rest = line.split(" ", 2); V[(c, v)] = rest.strip()
    elif v and line and not line.startswith("\\"):
        V[(c, v)] += " " + line.strip()
T = "(Claude, 2026-11-30)"
R = []
def row(ref, marks, changes, note):
    c, v = ref.split(":")
    t = V[(c, v)]
    for a, b in changes:
        assert t.count(a) == 1, (ref, a, t.count(a))
        t = t.replace(a, b)
    R.append((f"Esth.{c}.{v}", marks, t, f"{note} {T}"))
P = "paragraph, "
row("1:9-11", "p", [], P + "the seventh day: KJV ¶ 1:10, the BSB's break 1:9–10, a sentence start")
row("1:15", "=", [("hos inquam interrogat", "hos, inquam, interrogat")], "commas round *inquam*, as 9:26")
row("1:16", "=", [("sententiam: non", "sententiam: “Non")], "Memucan's speech direct to 1:20 (*tibi, rēx*; *verba facit in hanc sententiam:*), as the BSB")
row("1:19", "=", [("persica et medica", "Persica et Medica")], "inside the speech; *Persicā, Mēdicā* capitals, adjectives of peoples (1738 lower case), as Ezra's *Persicum*")
row("1:20", "=", [("sive parvus.", "sive parvus.”")], "Memucan's speech closes")
row("2:8", "p", [], P + "KJV ¶ and the BSB's break, a sentence start")
row("2:12", "p", [], P + "KJV ¶ and the BSB's break, a sentence start")
row("2:15", "p", [("oculis grata fuit:", "oculis grata fuit.")], "a full stop for 1738's colon before 2:16's *Atque* (1554 *grata fuit . Atque*, hOCR, canvas 301; proofreader p1); " + P + "KJV ¶ and the BSB's break, a sentence start (in place of the draft's at 2:17)")
row("2:17", "-", [], "no paragraph: the BSB's 2:17 falls inside Castellio's sentence (*Atque ubi … ille eam*)")
row("3:7", "p", [], P + "KJV ¶ and the BSB's break, a sentence start")
row("3:8", "=", [("Est quaedam", "“Est quaedam")], "Haman to the king, direct (*tibi, rēx*), 3:8–9, as the BSB")
row("3:9", "=", [("fiscum referantur.", "fiscum referantur.”")], "the speech closes")
row("3:12", "p", [], P + "the BSB's break, a sentence start; 3:7–15 would be one of 480 words")
row("3:13", "=", [("diriperentur. Est autem", "diriperentur. \\\\p Est autem"), ("exemplum. REX MAGNUS", "exemplum. \\\\p “REX MAGNUS"), ("tranquillasque praestent.", "tranquillasque praestent.”")],
    "the king's first letter (Castellio's addition from the Greek) set apart: its heading a paragraph, the letter another, quoted as Ezra's letters; *RĒX MAGNUS ARTAXERXĒS* in capitals as printed")
row("3:14", "p", [], P + "the narrative taken up after the letter")
row("4:4", "p", [], P + "KJV ¶ and the BSB's break, a sentence start")
row("4:10", "p", [], P + "KJV ¶ and the BSB's break, a sentence start")
row("4:11", "=", [("sciunt omnes", "“Sciunt omnes"), ("sum arcessita.", "sum arcessita.”")], "Esther's message direct (*ego … nōn sum arcessīta*), as the BSB")
row("4:13", "=", [("noli putare", "“Noli putare")], "Mordecai's answer direct, 4:13–14, as the BSB")
row("4:14", "=", [("adepta sis.", "adepta sis.”")], "the answer closes")
row("4:15", "p", [], P + "KJV ¶ and the BSB's break, a sentence start")
row("4:16", "=", [("i convocatum", "“I convocatum"), ("pereo, peream.", "pereo, peream.”")], "Esther's message direct (imperative *ī*), as the BSB")
row("4:17", "=", [("haec verba: Domine rex", "haec verba: \\\\p “Domine rex"), ("aboleveris, Domine. Omnes", "aboleveris, Domine.” \\\\p Omnes"),
    ("his verbis: Domine mi", "his verbis: \\\\p “Domine mi"), ("conciliaturos admirabilitatem. Noli, Domine", "conciliaturos admirabilitatem. \\\\p “Noli, Domine"), ("Habes omnium cognitionem", "\\\\p “Habes omnium cognitionem"), ("metu libera.", "metu libera.”")],
    "the two prayers (Castellio's addition from the Greek) quoted and set apart, as 2 Chr 33:13's; Esther's in three paragraphs (about 290 words), each reopened with “, split at sentence starts (Vulg. 14:11, 14:15)")
row("5:1", "=", [("ante regem. Rex ut", "ante regem. \\\\p Rex ut"), ("placidis: quid est Estera? inquit: ego", "placidis: “Quid est, Estera?” inquit. “Ego"), ("imperium est: accede.", "imperium est: accede.”")],
    "¶ where the king comes in (5:1–4 would be one of 260 words); his words direct, the tag outside the marks; a comma before the vocative and a stop after *inquit*, as Neh 2:3")
row("5:2", "=", [("Tum rex, loquere mihi, inquit.", "Tum rex: “Loquere mihi,” inquit."), ("Cui illa, quum te divini similem angeli vidissem, inquit, turbata", "Cui illa: “Quum te divini similem angeli vidissem,” inquit, “turbata"), ("habes vultum. Haec", "habes vultum.” Haec")],
    "the king's and Esther's words direct (*X: words, inquit*)")
row("5:3", "=", [("quid vis, rex inquit, Estera", "“Quid vis,” rex inquit, “Estera"), ("dimidium impetrabis.", "dimidium impetrabis.”")], "the king's words direct, as the BSB")
row("5:4", "=", [("Estera: hodiernus mihi dies, inquit, insignis", "Estera: “Hodiernus mihi dies,” inquit, “insignis"), ("tibi paravi.", "tibi paravi.”")], "Esther's words direct, as the BSB")
row("5:5", "p", [], P + "the BSB's break, a sentence start")
row("5:6", "=", [("adloquitur: quod est", "adloquitur: “Quod est"), ("tamen id fiet.", "tamen id fiet.”")], "the king's words direct, as the BSB")
row("5:7", "=", [("Cui Estera, peto, inquit respondens, oroque,", "Cui Estera: “Peto,” inquit respondens, “oroque,")], "Esther's words direct, 5:7–8, as the BSB")
row("5:8", "=", [("quod jubes.", "quod jubes.”")], "the speech closes")
row("5:12", "=", [("Quinetiam nullum, inquit, cum rege", "“Quinetiam nullum,” inquit, “cum rege")], "Haman's words direct (*mē*), 5:12–13, as the BSB")
row("5:13", "=", [("Mardochaeum Judaeum.", "Mardochaeum Judaeum.”")], "the speech closes")
row("6:6", "=", [("adlocutus: quid homini", "adlocutus: “Quid homini"), ("vult adfici? Hic", "vult adfici?” Hic")], "the king's question direct, as the BSB; Haman's thought is reported (accusative and infinitive)")
row("6:7", "=", [("respondet: cui rex", "respondet: “Cui rex")], "Haman's answer direct, 6:7–9, as the BSB")
row("6:9", "=", [("proclametur: sic fit homini, cui rex honorem vult haberi.", "proclametur: ‘Sic fit homini, cui rex honorem vult haberi.’”")], "the cry inside the speech; both close")
row("6:10", "=", [("Et rex: cape,", "Et rex: “Cape,"), ("sunt a te dicta.", "sunt a te dicta.”")], "the king's words direct; the parenthesis *(inquit Amānī,)* kept inside the quotation, as Job 1:8")
row("6:11", "=", [("proclamavit: sic fit homini, cui rex honorem vult haberi.", "proclamavit: “Sic fit homini, cui rex honorem vult haberi.”")], "the cry direct")
row("6:12", "p", [], P + "KJV ¶ and the BSB's break, a sentence start")
row("7:2", "=", [("adlocutus: quod rogabis", "adlocutus: “Quod rogabis"), ("dimidium, id fiet.", "dimidium, id fiet.”")], "the king's words direct, as the BSB")
row("7:3", "=", [("Cui illa, si quid apud te, rex, valeo, inquit, et si", "Cui illa: “Si quid apud te, rex, valeo,” inquit, “et si")], "Esther's words direct, 7:3–4, as the BSB")
row("7:4", "=", [("hoc adferri.", "hoc adferri.”")], "the speech closes")
row("7:5", "p", [("Tum rex, quis est, inquit Esterae reginae, aut ubi", "Tum rex: “Quis est,” inquit Esterae reginae, “aut ubi"), ("animum induxit?", "animum induxit?”")], P + "KJV ¶ and the BSB's break; the king's question direct")
row("7:6", "=", [("Hic est, (inquit", "“Hic est, (inquit"), ("hostis Aman. Hic, Amane", "hostis Aman.” \\\\p Hic, Amane")], "Esther's words direct, the parenthesis kept as 6:10; ¶ at *Hīc, Āmāne …*, where the sentence of KJV 7:7's ¶ begins")
row("7:7", "-", [], "no paragraph: the sentence begins in 7:6, which has it")
row("7:8", "=", [("loquitur: etiamne", "loquitur: “Etiamne"), ("domi comprimat? Haec", "domi comprimat?” Haec")], "the king's words direct, as the BSB")
row("7:9", "=", [("adloquitur: quin hoc", "adloquitur: “Quin hoc"), ("quinquaginta cubitorum. Tum", "quinquaginta cubitorum.” Tum")], "Harbonah's words direct (*dē tē, rēx*), as the BSB")
row("8:3", "p", [], P + "KJV ¶ and the BSB's break, a sentence start")
row("8:5", "=", [("si tibi, rex, ita", "“Si tibi, rex, ita")], "Esther's words direct, 8:5–6, as the BSB")
row("8:6", "=", [("adspicere potero?", "adspicere potero?”")], "the speech closes")
row("8:7", "p", [("adloquitur: en ego", "adloquitur: “En ego")], P + "KJV ¶ and the BSB's break; the king's words direct, 8:7–8")
row("8:8", "=", [("annulo signate. Quod", "annulo signate.” Quod")], "the speech closes at *signāte.*: *Quod enim … scrībēbātur … erat irrevocābile* is in the imperfect, the narrator's (the BSB quotes it)")
row("8:9", "p", [], P + "the BSB's break, a sentence start")
row("8:12", "=", [("Adar. Est autem ejus", "Adar. \\\\p Est autem ejus"), ("scriptum: REX MAGNUS", "scriptum: \\\\p “REX MAGNUS"), ("remedio. Neque vero", "remedio. \\\\p “Neque vero"), ("translaturum. Nos vero", "translaturum. \\\\p “Nos vero")],
    "the king's second letter (Castellio's addition from the Greek and, at *Neque vērō … intellegātis*, the Vulgate) set apart and quoted as 3:13's, in three paragraphs, each reopened with “; it closes at 8:13's end")
row("8:13", "=", [("ulcisci adversarios.", "ulcisci adversarios.”")], "the letter closes here: *prōpōnantur … sintque … parātī* are its last commands (Castellio's *H.* comes only at 8:14)")
row("8:14", "p", [], P + "the narrative taken up after the letter")
row("8:15", "p", [("susensi civitate", "Susensi civitate")], P + "KJV ¶ and the BSB's break; *Sūsēnsī* capital, an adjective of a place (1738 lower case), as Ezra's *Hierosolymītānum*")
row("9:12", "=", [("Susis interfecere", "“Susis interfecere"), ("quod petes, fiet.", "quod petes, fiet.”")], "the king's words direct, as the BSB")
row("9:13", "=", [("Estera: si tibi", "Estera: “Si tibi"), ("susensibus Judaeis", "Susensibus Judaeis"), ("crucem tollere.", "crucem tollere.”")], "Esther's words direct; *Sūsēnsibus* capital, as 8:15")
row("9:15", "=", [("Judaei susenses", "Judaei Susenses")], "*Sūsēnsēs* capital, as 8:15")
row("9:18", "p", [("At susenses", "At Susenses")], P + "the BSB's break (the draft's); *Sūsēnsēs* capital, as 8:15")
row("9:20", "p", [], P + "KJV ¶ and the BSB's break, a sentence start")
row("9:29", "p", [], P + "the BSB's break, a sentence start")
row("9:31", "=", [("phuraeos", "Phuraeos")], "*Phūræōs* capital, as the book's other four (1738 lower case here)")
row("10:3", "=", [("Assuero secundus inter", "Assuero secundus, inter"), ("consulens. Quod sequitur, id", "consulens. \\\\p Quod sequitur, id"), ("adjecimus. Anno secundo", "adjecimus. \\\\p Anno secundo"), ("tribu benjaminensi", "tribu Benjaminensi"), ("ad noctem. Quum autem in aula", "ad noctem. \\\\p Quum autem in aula"),
    ("conatus est. Dixit autem Mardochaeus: divinitus", "conatus est. \\\\p Dixit autem Mardochaeus: “Divinitus"), ("agentur in perpetuum. Quod sequitur, ab", "agentur in perpetuum.” \\\\p Quod sequitur, ab"), ("constaret. Anno quarto", "constaret. \\\\p Anno quarto"), ("filium, hierosolymitanum", "filium, Hierosolymitanum")],
    "a comma after *secundus* (two predicates, as the Hebrew; proofreader p1); Castellio's notice before the dream a paragraph (Nathan, 2026-11-30, point 6), the dream and the plot, Mordecai's interpretation quoted to *in perpetuum* (*meī populārēs, nōs*), the end notice and the colophon as 1738's two paragraphs; *Benjāmīnēnsī, Hierosolymītānum* capitals, as settled")
R.sort(key=lambda r: [int(x) for x in re.findall(r"\d+", r[0])][:2])
assert len({r[0] for r in R}) == len(R)
print(len(R), "rows")
if "--write" in sys.argv:
    (ROOT / "data/decisions/Esth.layout.tsv").write_text("id\tmarks\ttext\tnote\n" + "".join("\t".join(r) + "\n" for r in R), encoding="utf-8")
