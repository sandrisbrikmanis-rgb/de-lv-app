"""r*.tsv + p*.tsv (mani lēmumi) + papild.tsv -> g.tsv (galīgās rindas) un kartītes"""
import glob,os
from parb import C
from liek import rows,apply
NOR={('b1:2731','clavar'),('b1:1001','la tasa')}
NORL={('a2:353','girar','c0')}
Zadd={('b1:1001','la tasa'):'tasa kā nodeva Meksikā ir reta (derechos, cuota); paliek tikai „rādītājs, likme”',
('b1:2564','jurar'):None,('b1:2569','el juramento'):None,('b1:1293','el patio'):None,('b1:1491','la cuña'):None,('b2:2395','el/la teniente'):None,('b1:2553','hincharse'):None}
def fl(l): return l[:2] if l[0] in 'xetic' and l not in('es','f') else l
def old(k,l):
    c=C[k]; 
    if l=='virsraksts': return c['translation']
    if l=='f': return ', '.join(c['forms'])
    n=int(l[1]); return {'x':lambda:c['explanation'][n],'t':lambda:c['tip'][n],'i':lambda:c['important'][n],'e':lambda:c['examples'][n],'c':lambda:c['comparison'][n]}[l[0]]()
FR=[l.rstrip('\n').split('\t') for l in open('fr.tsv',encoding='utf-8')] if os.path.exists('fr.tsv') else []
FRD={}
for id,es,l,a,b in FR: FRD.setdefault((id,es,l),[]).append((a,b))
def mk(k,l,t,why):
    id,es=k; o=[]
    if l=='virsraksts': return [['V',id,es,'virsraksts',C[k]['translation'],t,why,'B']]
    if l=='f': return [['E',id,es,'f',old(k,'f'),t,why,'B']]
    O=old(k,l)
    if l[0]=='e':
        s,v=t.split(' = ')
        if v==O['lv']: return [['E',id,es,l,O['es'],s,why,'B']]
        return [['N',id,es,l,O['es']+' = '+O['lv'],t,why,'B']]
    if l[0]=='c':
        w,m,x=t.split(' = '); ow=O['example'].split(' – ')[0]; olv=O['example'][len(ow):]; nw=x.split(' – ')[0]; nlv=x[len(nw):]
        if m==O['meaning'] and nlv==olv:
            if w!=O['word']: o.append(['E',id,es,l+'w',O['word'],w,why,'B'])
            if nw!=ow: o.append(['E',id,es,l+'e',ow,nw,why,'B'])
            return o
        return [['N',id,es,l,f"{O['word']} = {O['meaning']} = {O['example']}",t,why,'B']]
    if (id,es,l) in FRD:
        x=O
        for a,b in FRD[(id,es,l)]: assert a in x,(k,l,a,x); x=x.replace(a,b); o.append(['F',id,es,l,a,b,why,'B'])
        assert x==t,(k,l,x,t); return o
    return [['T',id,es,l,O,t,why,'B']]
def main():
    G=[]
    for i in range(1,15): G+=rows(f'{i:02d}')
    P=[]
    for i in range(1,15): P+=[x.rstrip('\n').split('\t') for x in open(f'p{i:02d}.tsv',encoding='utf-8')]
    if os.path.exists('papild.tsv'): P+=[x.rstrip('\n').split('\t') for x in open('papild.tsv',encoding='utf-8') if x.strip()]
    for p in P:
        id,es,l,do,t,w=p[:6]; k=(id,es)
        if k in NOR and p[6:7]!=['M']: continue
        if (id,es,l) in NORL: continue
        if l=='kartīte':
            if do=='RĀDĪT': G=[r for r in G if not(r[0]=='Z' and (r[1],r[2])==k)]
            else: Zadd[k]=w
            continue
        L='v' if l=='virsraksts' else l
        G=[r for r in G if not((r[1],r[2])==k and r[0]!='Z' and (r[0]=='V' if L=='v' else (r[0]!='V' and fl(r[3])==L)))]
        if do!='ATCELT': G+=mk(k,l,t,w)
    for k,w in Zadd.items():
        G=[r for r in G if (r[1],r[2])!=k]
        if w: G.append(['Z',*k,'-',C[k]['translation'],'-',w,'A'])
    return G
if __name__=='__main__':
    G=main(); open('g.tsv','w').write('\n'.join('\t'.join(r) for r in G)+'\n')
    from collections import Counter; G and print(len(G),Counter(r[0] for r in G),len({(r[1],r[2]) for r in G}))
