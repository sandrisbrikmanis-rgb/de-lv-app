"""an(w) → [(pamatforma, vārdšķira, birka, norm, avots, dzimte, id)]; dalas(w) → salikteņa daļas (COR)"""
import sqlite3,functools,re
KC=sqlite3.connect('/home/claude/w/da/cor.sqlite',check_same_thread=False)
def ps(g):
    p=g.split('.')[0];return {'sb':'N','vb':'V','adj':'A','adv':'R','præp':'S','konj':'C','pron':'P','talord':'M','udråbsord':'I','prop':'Np','fork':'F','flerord':'W','iflerord':'W','lydord':'I','præfiks':'X'}.get(p,p)
def dz(g):
    s=g.split('.');return 'en' if s[0]=='sb' and 'fk' in s else 'et' if s[0]=='sb' and 'itk' in s else ''
@functools.lru_cache(None)
def an(w):
    q=KC.execute('select form,lemma,gr,norm,src,id from f where lf=?',(w.lower(),)).fetchall()
    o=[(l,ps(g),g,n,s,dz(g),i) for f,l,g,n,s,i in q]
    return sorted(o,key=lambda x:'NKEU'.index(x[3]))
@functools.lru_cache(None)
def okw(w):
    A=an(w);return any(x[3] in 'NKE' for x in A)
@functools.lru_cache(None)
def first_ok(p):
    """salikteņa pirmā daļa: sms forma, sb/adj/vb pamatforma, + s/e savienojums"""
    for a in an(p):
        if a[3] in 'NE' and (a[2].endswith('sms') or a[1] in 'NAVMRSFPX' and a[2] in('sb.fk.sg.ubest','sb.itk.sg.ubest','sb.sg.ubest','sb.pl.ubest','sb.fk.pl.ubest','sb.itk.pl.ubest','vb.inf.akt','vb.imp','adj.sg.ubest.fk','adv','præp','præfiks','talord.kard','prop')):return True
    return False
@functools.lru_cache(None)
def dalas(w,dzil=0):
    w=w.lower()
    if '-' in w.strip('-'):
        p=[x for x in w.split('-') if x]
        if all(okw(x) or (dzil<2 and dalas(x,dzil+1)) for x in p):return tuple(p)
    best=None
    for i in range(2,len(w)-2):
        a,b=w[:i],w[i:]
        if not any(x[1] in 'NAV' and x[3] in 'NKE' for x in an(b)):continue
        for z,c in((a,0),(a[:-1] if a.endswith('s') and len(a)>3 else '',.5),(a[:-1] if a.endswith('e') and len(a)>3 else '',.8)):
            if z and first_ok(z):
                sc=(min(len(z),len(b))>2,-c,min(len(z),len(b)),len(b))
                if best is None or sc>best[0]:best=(sc,(z,b))
    if best:return best[1]
    if dzil<1:
        for i in range(3,len(w)-2):
            a,b=w[:i],w[i:]
            if any(x[1] in 'NAV' and x[3] in 'NKE' for x in an(b)):
                for z in(a,a[:-1] if a.endswith('s') else ''):
                    if len(z)>4 and dalas(z,1) :return dalas(z,1)+(b,)
    return ()
if __name__=='__main__':
    import sys
    for w in sys.argv[1:]:print(w,an(w)[:6],dalas(w))
