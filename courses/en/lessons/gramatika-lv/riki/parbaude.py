"""python3 riki/parbaude.py: uzbūve, zvaigznītes, atkārtoti teikumi, vārdi, kuru nav nodarbībās, 1. lapā un pašas lapas skaidrojumos"""
import json,re,glob,os,csv
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
tok=lambda s:set(re.findall(r"[a-z']+",re.sub("[’]","'",s.lower())))
K=set()
def w(o):
    if isinstance(o,dict):
        for k,v in o.items():K.update(tok(v)) if k=='en' and isinstance(v,str) else w(v)
    elif isinstance(o,list):[w(v) for v in o]
for f in glob.glob('../lv/*.json'):w(json.load(open(f,encoding='utf-8')))
V=list(csv.DictReader(open('../../verbs/verbs-en.tsv',encoding='utf-8'),delimiter='\t'))
for v in V:
    if v['infinitive'] in K:
        for k in('present','continuous','past','perfect'):K|=tok(v[k])
N=set("one two three four five six seven eight nine ten i'll i'd i've won't couldn't shouldn't mustn't hasn't haven't didn't wasn't weren't can't wouldn't".split());A={}
for f in sorted(glob.glob('[0-9]*.json')):
    d=json.load(open(f,encoding='utf-8'));E=[];S=[];own=set()
    if [k for k in('id','title','subtitle','intro','sections','pec') if not d.get(k)]:E.append('trūkst lauka')
    T=[s['title'] for s in d['sections']]
    if 'Vārdiņi' not in T:E.append('nav Vārdiņi')
    if T[-1]!='Pārtulko':E.append('beigās nav Pārtulko')
    if re.search('lekcij',json.dumps(d,ensure_ascii=False)):E.append('lekcija')
    for t in [d['intro']]+T:
        if t.count('*')%2:E.append('* '+t)
    for s in d['sections']:
        for b in s['b']:
            if b['t']=='text':
                if b['s'].count('*')%2:E.append('* '+b['s'][:70])
                own|=tok(' '.join(re.findall(r'\*(.+?)\*',b['s'])));continue
            for r in b['rows']:
                if any(c.count('*')%2 for c in r):E.append('* '+str(r))
                if b['t'] in('ex','cards') and len(r)!=2 or b['t']=='list' and len(r) not in(2,3) or b['t']=='forms' and len(r)!=len(b['head']):E.append('rinda '+str(r))
                if b['t']=='ex':S.append((r[0],r[1]))
                elif b['t']=='cards':S.append((r[1],r[0]))
                elif b['t']=='list':own|=tok(r[0])
    for en,lv in S:
        if en in A:E.append(f'atkārtojas ({A[en]}): {en}')
        A[en]=f
        if re.search('[āčēģīķļņšūž]',en) or not re.search('[a-zā-ž]',lv):E.append('valoda: '+en)
        if not re.search(r'[.?!]$',en):E.append('beigu zīme: '+en)
    if f.startswith('01'):K|=own|tok(' '.join(x for x,_ in S))
    nz=sorted(x for x in set().union(*(tok(x) for x,_ in S))-K-own-N)
    print(f,'teikumi',len(S),'KĻŪDAS',len(E),*(['\n   '+x for x in E]),'\n   nezināmi:',', '.join(nz) or '—')
print('kopā teikumi',len(A))
