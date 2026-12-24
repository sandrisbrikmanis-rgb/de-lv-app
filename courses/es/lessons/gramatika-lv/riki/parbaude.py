"""python3 parbaude.py NN-nosaukums.json … — uzbūve, darbības vārdu formas, nezināmie vārdi"""
import json,re,sys,glob
V={x['infinitivo']:x for x in json.load(open('/home/claude/sv/courses/es/verbs/verbs-es.json'))}
tok=lambda s:set(re.findall(r"[a-záéíóúüñ]+",s.lower()))
K=set()
def es(o):
    if isinstance(o,dict):
        for k,v in o.items():
            if k=='es' and isinstance(v,str): K.update(tok(v))
            else: es(v)
    elif isinstance(o,list): [es(x) for x in o]
for f in glob.glob('/home/claude/sv/courses/es/lessons/lv/*.json'): es(json.load(open(f)))
for v,x in V.items():
    if v in K:
        for t in x['table'].values(): K.update(w for c in t for w in tok(c))
        K.add(x['forms']['participio'])
for f in sys.argv[1:]:
    d=json.load(open(f)); E=[]
    for k in('id','title','subtitle','intro','sections','pec'):
        if not d.get(k): E.append('trūkst '+k)
    vd=set(); S=[]
    for s in d['sections']:
        for b in s['b']:
            if b['t'] not in('text','list','ex','forms','cards'): E.append('nezināms bloks '+b['t'])
            if b['t']=='text':
                if b['s'].count('*')%2: E.append('* nesakrīt: '+b['s'][:60])
                continue
            for r in b['rows']:
                if any(str(c).count('*')%2 for c in r): E.append('* nesakrīt: '+str(r))
                if b['t'] in('list','ex','cards') and len(r) not in (2,3): E.append('rinda: '+str(r))
                if b['t']=='forms' and len(r)!=len(b['head']): E.append('tabula: '+str(r))
                if b['t']=='ex': S.append(r[0])
                if b['t']=='cards': S.append(r[1])
                if b['t'] in('list','forms'): vd|=tok(' '.join(r))
            if b['t']=='forms':
                for j,h in enumerate(b['head'][1:],1):
                    v=h.strip('*'); col=[r[j] for r in b['rows']]
                    if v in V and len(col)==6 and col not in list(V[v]['table'].values()) and len(set(col))>1: E.append(f'forma neatbilst tabulai (pārbaudi): {v} {col}')
    if not any(s['title']=='Vārdiņi' for s in d['sections']): E.append('nav Vārdiņi')
    if d['sections'][-1]['title']!='Pārtulko': E.append('pēdējā nav Pārtulko')
    if len(S)!=len(set(S)): E.append('atkārtoti teikumi: '+str([x for x in S if S.count(x)>1]))
    nz=sorted(set().union(*map(tok,S))-K-vd) if S else []
    print(f,'KĻŪDAS',len(E),*E,sep='\n  ' if E else ' '); print('  teikumi',len(S),'| vārdi, kuru nav Kursā un lapā:',', '.join(nz) or '—')
