"""an(w) → [(pamatforma, vārdšķira, birka, norm, avots, dzimte, id)]; dalas(w) → salikteņa daļas (Norsk ordbank bokmål)
norm: N = Norsk ordbank/Bokmålsordboka norma; K = ģenitīvs (-s), atvasināts"""
import sqlite3,functools,re
KC=sqlite3.connect('/home/claude/w/nb/ord.sqlite',check_same_thread=False)
def ps(g):
    p=g.split('.')[0].split(':')[0];return {'sb':'N','vb':'V','adj':'A','adv':'R','præp':'S','konj':'C','pron':'P','talord':'M','udråbsord':'I','prop':'Np','fork':'F','flerord':'W','præfiks':'X','sms':'X','henv':'X'}.get(p,p)
def dz(g):
    s=g.split('.');return s[1] if s[0]=='sb' and s[1] in 'mfn' else ''
@functools.lru_cache(None)
def an(w):
    w=w.lower();q=KC.execute('select form,lemma,gr,norm,src,id from f where lf=?',(w,)).fetchall()
    o=[(l,ps(g),g,n,s,dz(g),i) for f,l,g,n,s,i in q]
    if not o and w.endswith(('s',"'",'’')) and len(w)>2:
        o=[(l,p,g+'.gen','K',s,d,i) for l,p,g,n,s,d,i in an(w[:-1]) if p in('N','Np') and n=='N']
    return o
def okw(w):return bool(an(w))
OKG=re.compile(r'(sb\.\w\.(sg|pl)\.ubest|vb\.(inf|imp)|adj\.mf|adv|præp|præfiks|sms|talord|prop\.\w|fork)$')
@functools.lru_cache(None)
def first_ok(p):return any(a[3]=='N' and OKG.match(a[2]) and a[2]!='henv' for a in an(p))
@functools.lru_cache(None)
def dalas(w,dzil=0):
    w=w.lower()
    if w in SPEC:return SPEC[w]
    r=KC.execute('select ledd from led where lemma=?',(w,)).fetchall()
    if r:
        a,_,b=r[0][0].split('|')
        if b and okw(b):return (a,b)
    if '-' in w.strip('-'):
        p=[x for x in w.split('-') if x]
        if all(okw(x) or (dzil<2 and dalas(x,dzil+1)) for x in p):return tuple(p)
    best=None
    for i in range(2,len(w)-2):
        a,b=w[:i],w[i:]
        if not any(x[1] in 'NAV' for x in an(b)):continue
        for z,c in((a,0),(a[:-1] if a.endswith('s') and len(a)>3 else '',.5),(a[:-1] if a.endswith('e') and len(a)>3 else '',.8),(a+a[-1]+'' if a[-1]==b[0] else '',.6)):
            if z and first_ok(z):
                sc=(min(len(z),len(b))>2,-c,min(len(z),len(b)),len(b))
                if best is None or sc>best[0]:best=(sc,(z,b))
    if best:return best[1]
    if dzil<1:
        for i in range(3,len(w)-2):
            a,b=w[:i],w[i:]
            if any(x[1] in 'NAV' for x in an(b)):
                for z in(a,a[:-1] if a.endswith('s') else ''):
                    if len(z)>4 and dalas(z,1):return dalas(z,1)+(b,)
    return ()
SPEC={'embetsperiode':('embete','periode'),'embetsperioden':('embete','perioden'),'alfalfaspirer':('alfalfa','spirer'),'encentmynt':('ett','cent','mynt'),'hovedord':('hoved-','ord'),'hovedordet':('hoved-','ordet'),'hovedtorg':('hoved-','torg'),'hovedtorget':('hoved-','torget'),'pommes':(),'frend':(),'noens':(),'viola':(),'cesis':(),'hoved':(),'myslibar':('mysli','bar')}
def bob(w):return KC.execute('select art from h where l=?',(w.lower(),)).fetchall()
def nyn(w):return bool(KC.execute('select 1 from nn where w=?',(w.lower(),)).fetchone())
def dansk(w):return bool(KC.execute('select 1 from da where w=?',(w.lower(),)).fetchone())
if __name__=='__main__':
    import sys
    for w in sys.argv[1:]:print(w,an(w)[:6],dalas(w),'BOB' if bob(w) else '','NN' if nyn(w) else '','DA' if dansk(w) else '')
