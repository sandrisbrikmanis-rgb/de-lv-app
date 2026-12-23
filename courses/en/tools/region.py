#!/usr/bin/env python3
"""Reģiona pārbaude: kursa vārdi, ko PONS vai Vikivārdnīca atzīmē kā britu/amerikāņu, bet ASV slāņa rindas nav (vai pamatā ir amerikāņu vārds).
python3 region.py PARTIJA PONS.json VARDNICA.sqlite"""
import sys,json,re,os,sqlite3,collections
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');part,pj,db=sys.argv[1:]
P=json.load(open(pj,encoding='utf-8'));cl=lambda s:re.sub(r'[|·*¹²³⁴]','',s).strip().lower()
EN=collections.defaultdict(list);DE=collections.defaultdict(list)
for x in P['en']: EN[cl(x[1])].append(x)
for x in P['de']:
    for v in cl(x[1]).split(','): DE[v.strip()].append(x)
V=sqlite3.connect(db)
us={l.split('|')[0] for l in open(f'{R}/work/dec/us-{part}.txt',encoding='utf-8')} if os.path.exists(f'{R}/work/dec/us-{part}.txt') else set()
UK={'UK','British','Britain','England','Commonwealth'};US={'US','North-America','American','Canada'}
for l in list(open(f'{R}/work/out/en-{part}.tsv',encoding='utf-8'))[1:]:
    f=l.split('\t')
    if f[7] in('DUP','R3-SKIP') or f[0] in us: continue
    ev=[]
    for w in f[2].split(' • '):
        q=re.escape(w.lower())
        for x in DE.get(re.sub(r'^sich ','',f[1].lower()),[]):
            t=re.sub(r'\[(?!or )(.*?)\]',r'\1',x[3])
            for m in re.finditer(r'(?i:(?<![a-z])'+q+r'(?![a-z]))[^;.]{0,14}\b(BRIT|AM)\b[^;.]{0,30}|\b(BRIT|AM)\b[^;.]{0,8}(?i:'+q+r')(?![a-z])',t): ev.append('PONS DE: '+m.group(0)); break
        for x in EN.get(w.lower(),[]):
            m=re.match(r'[^a-zäöü]{0,12}(?:n |vt |vi |adj )?(?:\d\. )?(?:esp |usu )?(BRIT|AM)\b.{0,45}',x[3])
            if m: ev.append(f'PONS EN {w}: '+m.group(0))
        for sk,va in V.execute('select sk,valstis from nozimes where v=? and pos in (%s) order by rowid limit 1'%{'n':"'noun'",'v':"'verb'",'adj':"'adj'",'adv':"'adv'"}.get(f[6],"'phrase'"),(w,)):
            s=set(va.split(', '))
            if (s&UK and not s&US) or (s&US and not s&UK): ev.append(f'Wikt {w}: <{va}> {sk[:70]}')
    if ev: print(f[0],'|',f[1],'|',f[2],'|',' ## '.join(ev[:3]))
