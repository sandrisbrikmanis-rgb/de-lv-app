"""aiz „tähendab" kails nominatīvs → citāta forma pēdiņās „…" (kā jau 76 vietās un -ma formām)"""
import re,json,ettok,et_ord as O
from osa import fin
WL=set('raske tahke lämbe nüri kõva kiire kerge hale tihe mahe'.split())
EXC={('k-05',339),('k-10',439),('k-24',116),('k-16',359),('k-18',14)}
def nomonly(w):
    """visas analīzes nominatīvā vai -tud/-nud divdabis"""
    if re.search('(tud|dud|nud)$',w) or w in WL:return True
    a=O.look(w)
    if not a or any(z[1] in 'DKJIX' for z in a):return False
    if any(z[1]=='V' and z[2] in('ma','da') for z in a):return False
    f={z[2] for z in a if z[1] in 'SACUPNOH'}
    return bool(f&{'sg n','pl n'}) and not f&{'sg p','pl p','adt'}
def nomp(ph):
    """frāzes pēdējais vārds katrā komata daļā"""
    return all(nomonly(re.findall(r'[^\W\d_]+',p)[-1]) for p in re.split(', ',ph) if re.findall(r'[^\W\d_]+',p) and not p.endswith('-')) and not ph.endswith('-')
STOPR=re.compile(r'\s*(olla|olema|jääda|jääma|minna|saada|saama|käes|tegema)\b')
def fix(t):
    out='';last=0;n=0
    for m in re.finditer(r'\btähenda(?:b|vad|s|da|sid|ks)\b',t):
        i=m.end()
        if i<last:continue
        q=re.search(r'[.;:!?](?=\s|$)',t[i:]);seg=t[i:i+q.start()] if q else t[i:]
        d=0
        for k,ch in enumerate(seg):
            d+=(ch=='„')-(ch=='“')
            if d<0:seg=seg[:k];break
        q2=re.search(r'„',seg)
        cut=len(seg)
        for w in re.finditer(r'\*[^*]*\*|„[^“]*“|\([^)]*\)|[^\W\d_]+',seg):
            if w[0][0] in '*„(':continue
            if fin(w[0]) and w[0].lower() not in('aga','kuid','ei'):cut=w.start();break
        head=seg[:cut];res='';p=0
        for v in re.finditer(r'_([^_]+)_',head):
            if v.start()<p:continue
            pre=head[:v.start()]
            if pre.count('„')>pre.count('“') or pre.count('(')>pre.count(')') or pre.count('*')%2 or not nomp(v[1]) or STOPR.match(head[v.end():]):continue
            a,b=v.start(),v.end()
            # pa labi: ", mahe"
            r=re.match(r'((?:, (?:_[^_]+_|[^\W\d_]+(?: [^\W\d_]+)?))+)(?=$|[,;]| või| ja| aga| ehk)',head[b:])
            if r:
                for part in re.findall(r', (?:_[^_]+_|[^\W\d_]+(?: [^\W\d_]+)?)',r[1]):
                    s=part[2:].strip('_')
                    if nomp(s) and '_' not in part:b+=len(part)
                    else:break
            l=re.search(r'(?:(?<=\s))((?:[^\W\d_]+, )+)$',head[p:a])
            if l and all(nomonly(x) for x in l[1].strip(', ').split(', ')):a-=len(l[1])
            res+=head[p:a]+'„'+head[a:b]+'“';p=b;n+=1
        res+=head[p:]
        out+=t[last:i]+res;last=i+cut
    return out+t[last:],n
if __name__=='__main__':
    R=[]
    for x in list(ettok.cards())+list(ettok.lessons()):
        if x[2] not in 'XTIL':continue
        if (x[0],x[1]) in EXC:continue
        a,n=fix(x[4])
        if n:R.append([x[0],x[1],x[2],x[3],x[4],a])
    json.dump(R,open('et/tsit.json','w'),ensure_ascii=False)
    print(len(R))
    seen=set()
    for r in R:
        if r[4] in seen:continue
        seen.add(r[4]);print(f"{r[0]}:{r[1]} {r[5]}")
