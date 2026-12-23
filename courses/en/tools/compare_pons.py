#!/usr/bin/env python3
"""Salīdzina work/out/en-<partija>.tsv ar PONS (tikai pārbaudei; PONS dati nekad nav repo). python3 compare_pons.py PARTIJA PONS.json [--viss]
Izdrukā rindas, kur angļu vārda nav PONS šķirklī (DE→EN) un vācu vārda nav angļu šķirklī (EN→DE); atsevišķi visas AM norādes, kam nav US slāņa rindas."""
import sys,json,re,os,collections
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'); part=sys.argv[1]
P=json.load(open(sys.argv[2],encoding='utf-8'))
cl=lambda s:re.sub(r'[|·*\[\]¹²³⁴ˈˌ]','',s).strip()
def idx(k):
    d=collections.defaultdict(list)
    for x in P[k]:
        for v in re.split(r',| o ',cl(x[1])): 
            v=re.sub(r'\(.*?\)','',v).strip().lower()
            d[v].append(x); d[re.sub(r'^(sich) ','',v)].append(x)
    return d
D,EN=idx('de'),idx('en')
us={l.split('\t')[0] for l in open(R+'/variants/us/vardi.tsv',encoding='utf-8')} if os.path.exists(R+'/variants/us/vardi.tsv') else set()
lv={l.split('\t')[0]:l.split('\t') for l in open(f'{R}/work/in/en-{part}.tsv',encoding='utf-8')}
norm=lambda s:re.sub(r'\[.*?\]',lambda m:m.group(0)[1:-1],s).lower()
ok=0;okid=[];nav=[];mis=[];am=[]
for l in list(open(f'{R}/work/out/en-{part}.tsv',encoding='utf-8'))[1:]:
    f=l.rstrip('\n').split('\t');i,de,en=f[:3]
    if f[7]=='R3-SKIP':continue
    key=de.lower();key=re.sub(r'^sich ','',key)
    ent=D.get(key,[]) or D.get(key+'r',[]) 
    txt=' '.join(norm(x[3]) for x in ent)
    if not ent: nav.append((i,de,en));
    bad=[]
    for w in en.split(' • '):
        core=re.sub(r"^(be|have a|have|go for a) ",'',w.lower()) if False else w.lower()
        hit=re.search(r'(?<![a-z])'+re.escape(core)+r'(?![a-z])',txt)
        if not hit:
            back=' '.join(norm(x[3]) for x in EN.get(core,[]))
            hit=re.search(r'(?<![a-zäöüß])'+re.escape(re.sub(r'(e|en|er)$','',key))+r'[a-zäöüß]{0,3}(?![a-zäöüß])',back)
        if not hit: bad.append(w)
    if bad and ent: mis.append((i,de,lv[i][5],en,'/'.join(bad),re.sub(r'\s+',' ',ent[0][3])[:230]))
    elif bad: nav[-1]=nav[-1]+('NAV EN→DE',)
    else: ok+=1;okid.append(i)
    if i not in us and f[7]!='DUP':
        a=[m.group(0) for x in ent for m in re.finditer(r'[^;,]{0,50}\b(BRIT|AM)\b[^;]{0,45}',x[3])]
        if a: am.append((i,de,en,' ## '.join(a[:3])))
print('sakrīt',ok,'| nesakrīt',len(mis),'| nav PONS šķirkļa',len(nav))
for t,L in(('NESAKRĪT',mis),('NAV ŠĶIRKĻA un neapstiprina EN→DE',[x for x in nav if len(x)>3]),('AM/BRIT norādes bez US rindas',am)):
    print('==',t,len(L)); [print(' | '.join(x)) for x in L]

if '--ok' in sys.argv: open(sys.argv[sys.argv.index('--ok')+1],'w').write(' '.join(okid))
