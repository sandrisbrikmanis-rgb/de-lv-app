import re,json,sys,collections,ettok,et_ord as O
from estnltk.vabamorf.morf import synthesize
F={}
for s in open('src/et_full.txt'):
    p=s.split()
    if len(p)==2:F[p[0]]=int(p[1])
WR=re.compile(r"[^\W\d_]+(?:-[^\W\d_]+)*")
def best(c):return max(c,key=lambda x:F.get(x,0)) if c else None
def nom(w):
    return [(l,p,f) for l,p,f,_ in O.look(w) if p in 'SACUPNOH' and f in('sg n','pl n')]
def par(w):
    """nominatīvs → partitīvs"""
    a=nom(w)
    if not a:return None
    a.sort(key=lambda z:(z[2]!='sg n',{'A':0,'S':1}.get(z[1],2)))
    l,p,f=a[0]
    c=synthesize(l,f.replace(' n',' p'),p)
    return best(c)
def phrase(ph):
    """viena nominālfrāze nominatīvā → partitīvs; None, ja nevar"""
    ws=ph.split(' ')
    m=WR.fullmatch(ws[-1])
    if not m or ws[-1].endswith('-'):return None
    an=O.look(ws[-1])
    if any(z[1]=='V' and z[2] in('ma','da','b') for z in an):return None
    a=nom(ws[-1])
    if not a:return None
    pl=not any(z[2]=='sg n' for z in a)
    out=[]
    last=par(ws[-1])
    if ws[-1].endswith(('tud','nud','dud')) :last=ws[-1][:-1]+'t'
    if last is None:return None
    for w in ws[:-1]:
        if re.search('(tud|nud|dud|tav-|mata)$',w):out.append(w);continue
        b=[z for z in O.look(w) if z[2]==('pl n' if pl else 'sg n') and z[1] in 'ACUPNO']
        g=[z for z in O.look(w) if z[2]=='sg g' and z[1] in 'S']
        if b and not (g and not any(z[1]=='A' for z in b)):
            out.append(best(synthesize(b[0][0],('pl p' if pl else 'sg p'),b[0][1])) or w)
        else:out.append(w)
    return ' '.join(out+[last])
FIN={'b','vad','s','sid','n','me','ks','takse','ti','d','o'}
def fin(w):
    a=O.look(w);return w.lower() in('on','ei','oli','aga','kuid','et','kui','mis','kes','ehk') and w.lower() not in('ehk',) or (bool(a) and all(z[1]=='V' and z[2] in FIN for z in a))
def fix(t):
    o=t;ch=[]
    pos=0
    out='';last=0
    for m in re.finditer(r'\btähenda(?:b|vad|s|da|sid|ks)\b',t):
        if m.end()<last:continue
        i=m.end();e=len(t)
        q=re.search(r'[.;:!?–—](?=\s|$)',t[i:])
        if q:e=i+q.start()
        seg=t[i:e]
        # apcirst pie finītā verba (ārpus *…*)
        cut=len(seg)
        k=0
        for w in re.finditer(r'\*[^*]*\*|„[^“]*“|\([^)]*\)|[^\W\d_]+',seg):
            s=w[0]
            if s[0] in '*„(':continue
            if fin(s) and not (s.lower() in('ei',)):
                if s.lower() in('aga','kuid') :continue
                cut=w.start();break
        head=seg[:cut]
        def r(v):
            pre=head[:v.start()]
            if pre.endswith('„') or pre.count('(')>pre.count(')'):return v[0]
            parts=re.split(r'(, )',v[1]);n=[p if p==', ' else (phrase(p) or p) for p in parts];x=''.join(n)
            if x!=v[1]:ch.append((v[1],x))
            return '_'+x+'_'
        new=re.sub(r'_([^_]+)_',r,head)
        out+=t[last:i]+new;last=i+cut
    return out+t[last:],ch
if __name__=='__main__':
    n=0;R=[]
    for x in list(ettok.cards())+list(ettok.lessons()):
        if x[2] not in 'XTIL':continue
        a,c=fix(x[4])
        if c:R.append([x[0],x[1],x[2],x[3],x[4],a,c])
    json.dump(R,open('et/osa.json','w'),ensure_ascii=False)
    print(len(R),sum(len(r[6]) for r in R))
    seen=set()
    for r in R:
        if r[4] in seen:continue
        seen.add(r[4]);print(f"{r[0]}:{r[1]} {r[5]}")
