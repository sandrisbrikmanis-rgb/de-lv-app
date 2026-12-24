import re,glob,collections,sys,json,time
sys.path.insert(0,'/home/claude/w');import lod
from concurrent.futures import ThreadPoolExecutor
def toks(l):
    if l[:1]=='@':l='@ '+l.split(' | ',1)[1]
    t=re.sub(r'\*[^*]+\*',' ',l[2:]).replace('_','');t=re.sub(r"\b([dDzZ])’",' ',t).replace('’',"'")
    return re.findall(r"[A-Za-zÀ-ÿ](?:[A-Za-zÀ-ÿ'-]*[A-Za-zÀ-ÿ])?",t)
W=collections.defaultdict(list)
for f in sorted(glob.glob('/home/claude/de-lv-app/courses/en/cards/tulk/lb/*.txt')):
    if 'NOTEIK' in f:continue
    for n,l in enumerate(open(f),1):
        if re.match(r'[@XECTI] ',l):
            for w in toks(l):W[w].append(f.split('/')[-1][:-4]+':'+str(n))
json.dump(W,open('lodW.json','w'),ensure_ascii=False)
try:S=json.load(open('lodS.json'))
except Exception:S={}
todo=[w for w in W if w not in S];print(len(W),len(todo),flush=True);t0=time.time()
def g(w):
    if time.time()-t0>560:return w,None
    return w,lod.status(w)
with ThreadPoolExecutor(8) as P:
    for w,s in P.map(g,todo):
        if s:S[w]=s
json.dump(S,open('lodS.json','w'),ensure_ascii=False)
print(len(S),collections.Counter(s[0] for s in S.values()),int(time.time()-t0))
