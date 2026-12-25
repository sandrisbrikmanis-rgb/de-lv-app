"""L3: sameklē fjale.al (pamatformas no Vikivārdnīcas vai galotņu likumiem). -> sq/al.json {forma:[pamatforma, teksts]}"""
from sqan import *;import lem as LM
from concurrent.futures import ThreadPoolExecutor
K=collections.defaultdict(list)
for l in open('/home/claude/w/src/kaikki.org-dictionary-Albanian.jsonl'):
    d=json.loads(l);w=d['word'].lower()
    for f in d.get('forms',[]):
        if not set(f.get('tags',[]))&{'table-tags','inflection-template','romanization'}:K[f['form'].lower().split(' ')[-1]].append(w)
ws=[s.split('\t')[0] for s in open(D+'L3-nav.txt')]
def f(w):
    c=list(dict.fromkeys([w]+K.get(w,[])+LM.cands(w)))
    m=re.match(r'^(.+?)(oi|on|ova|ove|uam|uan|ohet|ohen|ohem|uar|oni|ojnë|ojmë|onte|ojë|osh|onin|ohej)$',w)
    if m:c.insert(1,m[1]+'oj')
    for x in c[:9]:
        if len(x)<2:continue
        t=fj.al(x)
        if t and re.match(re.escape(x),t,re.I):return w,[x,t]
    return w,None
with ThreadPoolExecutor(3) as P:R=dict(P.map(f,ws))
json.dump(R,open(D+'al.json','w'),ensure_ascii=False);print(len(ws),'atrasti',sum(v is not None for v in R.values()))
