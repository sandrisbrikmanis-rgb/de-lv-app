#!/usr/bin/env python3
"""Darba lapa partijai (ārpus repo, jo satur PONS fragmentus): python3 sheet.py PARTIJA PONS.json IZVADE"""
import sys,json,re,os,glob,collections
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');part,pj,out=sys.argv[1:]
P=json.load(open(pj,encoding='utf-8'));cl=lambda s:re.sub(r'[|·*¹²³⁴]','',s).strip()
D=collections.defaultdict(list)
for x in P['de']:
    for v in re.split(r',| o ',cl(x[1])): D[re.sub(r'\(.*?\)','',v).strip().lower()].append(x)
es={}
for f in glob.glob(R+'/../es/work/out/es-*.tsv'):
    for l in list(open(f,encoding='utf-8'))[1:]: x=l.split('\t');es[x[0]]=x[2]+(' ['+x[7]+']' if x[7] in('R2-DUP','R3-SKIP') else '')
with open(out,'w',encoding='utf-8') as o:
    for l in list(open(f'{R}/work/in/en-{part}.tsv',encoding='utf-8'))[1:]:
        i,de,art,pl,lvl,lv,old=l.rstrip('\n').split('\t');k=re.sub(r'^sich ','',de.lower())
        e=D.get(k,[]) or D.get(k+'r',[]) or (D.get(k[:-1],[]) if k.endswith('e') else [])
        t=' §§ '.join((re.sub(r'<.*?>|\[.*?\]','',x[2]).strip()+': '+re.split('▶',x[3])[0][:260]) for x in e[:2])
        o.write(f"{i} | {art+' ' if art else ''}{de} | LV: {lv} | old: {old} | es: {es.get(i,'')} | PONS: {t or '—'}\n")
