from slan import *
R_=sltok.R;SRC=R_+'cards/tulk/src/';TG=R_+'cards/tulk/sl/'
rd=lambda q:{os.path.basename(p)[:-4]:open(p).read().split('\n') for p in glob.glob(q+'*.txt')}
FL=rd(SRC);SL=rd(TG)
def rows(Q):
    o={};c=None
    for s in Q:
        if s[:2]=='@ ':c=s[2:].split(' | ')[0].strip();cnt=collections.Counter();o[(c,'@',0)]=s
        elif s[:1] in 'XECTI' and s[1:2]==' ':cnt[s[0]]+=1;o[(c,s[0],cnt[s[0]])]=s
    return o
SR={k:rows(v) for k,v in FL.items()}
def adjl(l):
    """apstākļa vārds / divdabis → kur SSKJ to var atrast"""
    return l
SUB=None
def subidx():
    """apakšvirsraksti SSKJ lapās: „pogósto prisl.", „narejèn -êna -o:" → {vārds:(galvenais, fragments)}"""
    global SUB
    SUB={}
    for p in glob.glob(D+'fran/lapas/133-*.json'):
        h,t=json.load(open(p))
        for m in re.finditer(r' ([^\W\d_]{3,}) (?:in [^\W\d_]+ )?(?:-\S+(?: (?:in|tudi) -\S+)?(?: -\S+)*(?: \([^)]*\))*:|(?:tudi \S+ )?(?:in \S+ )?prisl\.[^:]{0,40}:)',t):
            w=burti(m[1])
            if w!=h and w[:3]==h.replace(' ','')[:3]:SUB.setdefault(w,(h,t[m.start()+1:m.start()+260]))
    # APSTĀKĻI: „dolgo” zem „dolg”
    for l,(k,f) in LEM.items():
        if k!='adverb' or l in SUB or ent(l):continue
        for a in {r[0] for r in A.get(l.lower(),[]) if r[1]=='adjective'}|{l[:-1],l[:-1]+'en'}:
            for h,t in (ent(a) or []):
                m=re.search(r' ([^\W\d_]+)( [^:.]{0,40})? prisl\.',t)
                for m in re.finditer(r' ([^\W\d_]+)((?: (?:in|tudi) [^\W\d_]+)?) prisl\.',t):
                    if l in burti(m[0]).split():SUB.setdefault(l,(h,t[m.start()+1:m.start()+260]))
    return SUB
def expl(m,z=420):
    p=re.sub(r'\s*\([^)]*\)','',m).strip();o=[]
    for w in cw(p)[:3]:
        l=lem(w)[0];a=sk(l,z)
        if not a or 'nav lasīts' in a:
            if l.lower() in SUB:a=f'[{SUB[l.lower()][0]}] '+SUB[l.lower()][1]
            else:
                q=ent(l.lower(),'134')
                if q:a='SP: '+q[0][1][:200]
        o.append(l+' = '+(a or 'NAV SSKJ')[:z])
    return ' ;; '.join(o)
if __name__=='__main__':
    subidx();seen=set();o0=[];o1=[];oc=[];oc0=[]
    for b,Q in sorted(SL.items(),key=lambda x:(x[0][:2]=='us',x[0])):
        en=None
        for i,s in enumerate(Q,1):
            if s[:2]=='@ ':
                en,_,h=s[2:].partition(' | ');en=en.strip();cnt=collections.Counter()
                q=SR[b].get((en,'@',0),'').split(' | ');lv=(q[3] if len(q)>3 else '').split(' • ')
                for j,m in enumerate(h.split(' • ')):
                    if (en,m) in seen:continue
                    seen.add((en,m));z=hit(en,m);l=lv[j] if j<len(lv) else str(lv)
                    (o0 if z else o1).append((f"{b}:{i}",en,m,l,z))
            elif s[:1]=='C' and s[1:2]==' ':
                cnt['C']+=1;src=SR[b].get((en,'C',cnt['C']),'');m=s[2:].split(' = ')[0];e=src[2:].split(' = ')
                if (e[0],m) in seen:continue
                seen.add((e[0],m));P=re.split('[;,] ',re.sub(r'\([^)]*\)','',m))
                z=any(hit(e[0],x) for x in P)
                (oc0 if z else oc).append((f"{b}:{i}",e[0],m,e[1] if len(e)>1 else '',''))
    full='-f' in sys.argv
    for fn,o in(('L0-virsraksti-ok',o0),('L1-virsraksti',o1),('L2c-nozimes',oc),('L2c0-nozimes-ok',oc0)):
        open(D+fn+'.txt','w').write('\n'.join('\t'.join(r[:4])+('\t'+' ;; '.join(expl(x) for x in re.split('[;,•] ',re.sub(r'\([^)]*\)','',r[2]))[:3])[:900] if full else '') for r in o));print(fn,len(o))
