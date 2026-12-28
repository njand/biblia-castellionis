import subprocess,sys,re,json,os,csv
from concurrent.futures import ThreadPoolExecutor
ERA=('republican','classical','augustan','silver')
rows=list(csv.DictReader(open('data/review/assimilation-classical/decisions.tsv',encoding='utf-8'),delimiter='\t'))
out=sys.argv[1]
R=json.load(open(out)) if os.path.exists(out) else {}
def cnt(s):
    try: r=subprocess.run([sys.executable,'-m','pipeline','latin','attest','--count','--near','0',s+'*'],capture_output=True,text=True,encoding='utf-8',timeout=50).stdout
    except subprocess.TimeoutExpired: return None
    if 'hit' not in r: return None
    e=re.search(r'eras (.*)',r); d={k:int(v) for k,v in re.findall(r'([\w-]+) (\d+)',e[1])} if e else {}
    old={k:int(v) for k,v in re.findall(r'(\w+) (\d+)',e[1])} if e else {}
    c=re.search(r'Cicero (\d+)',r)
    return sum(d.get(k,0) for k in ERA),int(c[1]) if c else 0,sum(old.get(k,0) for k in ERA)
q=[s for s in sorted({r[k] for r in rows for k in('unassim','assim')}) if s not in R]
with ThreadPoolExecutor(max(2,(os.cpu_count() or 4)//2)) as ex:
    for s,v in zip(q,ex.map(cnt,q)):
        if v is not None: R[s]=v
json.dump(R,open(out,'w')); print(len(q),'queried;',len(R),'held')
