import json,re,collections,sys
sys.path.insert(0,'.');import lod
from concurrent.futures import ThreadPoolExecutor
d=json.load(open('/home/claude/de-lv-app/courses/en/lessons/i18n/lb.json'));S=json.load(open('lodS.json'))
W=collections.defaultdict(list)
for k,v in d.items():
    if not isinstance(v,str):print(k,type(v));continue
    t=re.sub(r"\b([dDzZ])[’']",' ',v).replace('’',"'")
    for w in re.findall(r"[A-Za-zÀ-ÿ](?:[A-Za-zÀ-ÿ'-]*[A-Za-zÀ-ÿ])?",t):W[w].append(k)
todo=[w for w in W if w not in S];print(len(W),len(todo))
with ThreadPoolExecutor(4) as P:
    for w,s in P.map(lambda w:(w,lod.status(w)),todo):
        if s:S[w]=s
json.dump(S,open('lodSles.json','w'),ensure_ascii=False)
n=[w for w in W if S.get(w,['NEI'])[0]=='NEI'];print(len(n),collections.Counter(S.get(w,['?'])[0] for w in W))
for w in sorted(n,key=str.lower):print(w,len(W[w]),'|',d[W[w][0]][:70].replace('\n',' '))
