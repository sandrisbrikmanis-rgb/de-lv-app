#!/usr/bin/env python3
"""Daudznozīmju vārdu darba lapa (ārpus repo): kursa angļu vārdi + PONS nozīmju saraksts. python3 poly_sheet.py PONS.json IZVADE_PREFIKSS DAĻAS"""
import sys,json,re,glob,os,collections
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');P=json.load(open(sys.argv[1],encoding='utf-8'))
L='a1 a2 b1 b2 c1 c2'.split();k=lambda i:(L.index(i[:2]),int(i[3:]))
lv={l.split('\t')[0]:l.split('\t')[5] for f in glob.glob(R+'/work/in/en-*.tsv') for l in open(f,encoding='utf-8')}
W=collections.defaultdict(list)
for f in glob.glob(R+'/work/out/en-*.tsv'):
    for l in list(open(f,encoding='utf-8'))[1:]:
        x=l.split('\t')
        if x[7] in('DUP','R3-SKIP'): continue
        for w in x[2].split(' • '): W[w].append((x[0],x[6]))
E=collections.defaultdict(list)
for x in P['en']: E[re.sub(r'[|·*¹²³⁴⁵]','',x[1]).strip().lower()].append(x)
def senses(x):
    t=x[3].split('▶')[0]; g=re.sub(r'^\[[^\]]*\]\s*|\[.*?\]\s*','',x[2],1) if x[2].startswith('[') else x[2]
    parts=re.split(r'(?=\b(?:I{1,3}|IV|V)\. )|(?=(?<![\d-])\b\d{1,2}\. )',t); out=[]
    for p in parts:
        p=p.strip()
        if len(p)>3: out.append(p.split(';')[0][:62])
    return (g[:14]+': ' if g else '')+' / '.join(out[:12]),len(out)
rows=[]
for w,v in W.items():
    ids=sorted(set(v),key=lambda a:k(a[0]));e=E.get(w.lower(),[]) if w.lower()!=w or True else []
    s=[senses(x) for x in e];n=sum(a[1] for a in s)
    if len(set(i for i,_ in ids))<2 and n<2: continue
    rows.append((k(ids[0][0]),f"{w} || "+'; '.join(f"{i} {lv[i]}" for i,_ in ids)+' || '+' §§ '.join(a[0] for a in s)[:620]))
rows.sort();N=int(sys.argv[3]);t=sum(len(r[1]) for r in rows);print(len(W),'vārdi; kandidāti',len(rows),'zīmes',t)
c=0;f=0;o=open(f'{sys.argv[2]}1.txt','w')
for r in rows:
    if c>t/N*(f+1) and f<N-1: f+=1;o=open(f'{sys.argv[2]}{f+1}.txt','w')
    o.write(r[1]+'\n');c+=len(r[1])
