import subprocess,sys,re,json
from concurrent.futures import ThreadPoolExecutor
sys.stdout.reconfigure(encoding='utf-8')
G={'conloquor':'conloqu colloqu conlocut collocut','conlatus':'conlat collat','summitto':'submitt summitt submiss summiss submisi summisi submiser summiser','summoveo':'submou summou submot summot','submoneo':'submone summone submonu summonu submoni summoni','summergo':'submerg summerg submers summers','adrogo':'adrog arrog','inrigo':'inrig irrig','inremediabilis':'inremediab irremediab','inremissus':'inremiss irremiss','conlido':'conlid collid','adtrecto':'adtrect attrect','conlacrimo':'conlacrim collacrim','inlacrimo':'inlacrim illacrim','adligo':'adlig allig','adnexus':'adnex annex','inruo':'inrui irrui inrue irrue inruu irruu inruer irruer','inroro':'inror irror','inrequietus':'inrequiet irrequiet','conloco':'conloca colloca','conlaudo':'conlaud collaud','inlabor':'inlab illab inlaps illaps'}
ERA=('republican','classical','augustan','silver')
def run(*a): return subprocess.run([sys.executable,'-m','pipeline','latin',*a],capture_output=True,text=True,encoding='utf-8',timeout=55).stdout
def c(s):
    r=run('attest','--count',s+'*'); l=run('attest','--limit','9999',s+'*')
    e=re.search(r'eras (.*)',r); d={k:int(v) for k,v in re.findall(r'([\w-]+) (\d+)',e[1])} if e else {}
    return sum(d.get(k,0) for k in ERA),len(re.findall(r'^T[\d.]+ Cicero,',l,re.M))
W='collatio collatus adfabilis illacrimo inlacrimo annexus adnexus adnecto irruo inruo irrequietus inrequietus alligo irroro inroro irremissus submoneo summoneo'.split()
q=sorted({s for v in G.values() for s in v.split()})
with ThreadPoolExecutor(8) as ex:
    R=dict(zip(q,ex.map(c,q))); H=list(ex.map(lambda w:run('macron',w),W))
json.dump(R,open(sys.argv[1]+'/fam.json','w'))
for g,v in G.items():
    p=v.split(); t=[sum(R[s][i] for s in p[j::2]) for i in(0,1) for j in(0,1)]
    print(f'{g}: {t[0]}:{t[1]} C{t[2]}:{t[3]}   ',{s:R[s] for s in p})
for w,h in zip(W,H): print(w,'=>',' | '.join(x.strip() for x in h.splitlines() if 'Gaffiot' in x))
