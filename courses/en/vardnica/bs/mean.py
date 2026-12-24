"""virsraksta nozīme pret angļu Vikivārdnīcas (Serbo-Croatian) skaidrojumu un angļu→SC tulkojumiem"""
import json,re,sys,os,urllib.parse
sys.path.insert(0,'..');import bstok
G=json.load(open('kg.json'));B=json.load(open('best.json'));K=json.load(open('kf.json'));W=json.load(open('W.json'));X=json.load(open('lex.json'))
def lem(w):
    l=w.lower();return list(dict.fromkeys(([l] if l in G else [])+[k.split('|')[0] for k in X.get(l,{})]+K.get(l,[])))
def hj(w):
    p='../hjp-cache/'+urllib.parse.quote(w,safe='')+'.json';return json.load(open(p)) if os.path.exists(p) else None
rows=[];ok=0;tot=0
for f,n,t,en,h in bstok.cards():
    if t!='@':continue
    e0=re.sub(r'\(.*?\)','',en).strip().lower();st=re.escape(e0[:-1] if e0.endswith(('e','y')) and len(e0)>3 else e0)
    for m in h.split(' • '):
        m0=re.sub(r'\([^)]*\)','',m).strip();tot+=1
        ws=[w for w in bstok.WR.findall(m0) if w.lower() not in('se','si','na','u','za','s','sa','od','iz','po','do','o')]
        gl=[(w,g) for w in ws for l in lem(w) for g in G.get(l,[])]
        hit=any(re.search(r'\b'+st,g[1].lower()) for _,g in gl)
        if hit:ok+=1;continue
        rows.append((f,n,en,m,ws))
print('nozīmes',tot,'sakrīt',ok,'atlikums',len(rows))
json.dump(rows,open('mean.json','w'),ensure_ascii=False)
for r in rows:print(f'{r[2]}={r[3]}',end=' | ')
