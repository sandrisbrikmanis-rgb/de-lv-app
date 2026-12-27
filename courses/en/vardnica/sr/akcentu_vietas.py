import json,re,subprocess,os,sys
P='/tmp/old/es/'; N='/home/claude/es/'
def load(p):
    if p.endswith('.js'):
        o=subprocess.run(['node','-e','const fs=require("fs");const s=fs.readFileSync(process.argv[1],"utf8");const window={};const r=new Function("window",s+";return window")(window);process.stdout.write(JSON.stringify(r))',p],capture_output=True,text=True)
        if o.returncode: print('ERR',p,o.stderr[-300:]);return None
        return json.loads(o.stdout)
    return json.load(open(p,encoding='utf8'))
def cards(x,k=''):
    if isinstance(x,dict):
        if 'sectionAccents' in x: yield k,x
        for a,b in x.items(): yield from cards(b,k+'/'+str(a))
    elif isinstance(x,list):
        for i,b in enumerate(x): yield from cards(b,k+'/'+str(i))
def paras(v):
    v=v if isinstance(v,list) else [v]
    return [t if isinstance(t,str) else json.dumps(t,ensure_ascii=False) for t in v]
def accs(a,n):
    """per-paragraph purple etc"""
    if isinstance(a,list): return a+[{}]*(n-len(a)),False
    return [a]*n,True
def flat(d,o=''):
    if isinstance(d,dict):
        for k,v in d.items(): yield from flat(v,k)
    elif isinstance(d,list):
        for v in d: yield from flat(v,o)
    elif isinstance(d,str): yield d
W=lambda s,t:re.search(r'(?<!\w)'+re.escape(s)+r'(?!\w)',t) is not None
def comp(name,k,to,ao,tn,an):
    for sec in tn:
        if sec not in an and sec not in (ao or {}): continue
        Tn=paras(tn[sec]);To=paras(to.get(sec,[]))
        A,sh=accs(an.get(sec,{}),len(Tn));B,_=accs((ao or {}).get(sec,{}),len(To))
        if Tn==To and A==B: continue
        full=' '.join(Tn)
        for i,t in enumerate(Tn):
            n=list(flat(A[i])) if i<len(A) else []; o=list(flat(B[i])) if i<len(B) else []
            tx=full if sh else t; ot=' '.join(To) if sh else (To[i] if i<len(To) else '')
            if sh and i: break
            for s in n:
                if not W(s,tx) and (s not in o or W(s,ot)): print('NAV TEKSTĀ',name,k,sec,i,repr(s),'| bija akcentā:',s in o)
            for s in o:
                if s not in n and W(s,tx): print('ZAUDĒTA',name,k,sec,i,repr(s),'|',[x for x in n if x not in o],'|',tx[:330])
    return
nc=0
def run(f,extra=None):
    global nc
    o=load(P+f) if os.path.exists(P+f) else load(N+f); n=load(N+f)
    if o is None or n is None: return
    co=dict(cards(o));c=0
    for k,x in cards(n):
        y=co.get(k)
        if y==x: continue
        c+=1; nc+=1
        comp(f,k,y or {},(y or {}).get('sectionAccents'),x,x['sectionAccents'])
    print('#',f,'mainītas kartītes ar akcentiem:',c)
for r,_,fs in os.walk(P):
    for q in sorted(fs):
        f=os.path.relpath(os.path.join(r,q),P)
        if f.endswith(('.js','.json')) and '/mx/' not in f: run(f)
mx='courses/es/variants/mx/'
G=lambda b,f: load((P if b and os.path.exists(P+mx+f) else N)+mx+f)
to,tn,ao,an=G(1,'teksti/sr.json'),G(0,'teksti/sr.json'),G(1,'akcenti/sr.json'),G(0,'akcenti/sr.json')
for k in tn:
    if to[k]!=tn[k] or ao.get(k)!=an.get(k): print('mx',k); comp('mx',k,to[k],ao.get(k),tn[k],an.get(k,{}))
z=load(N+mx+'nozimes/sr.json');print('mx nozimes atslēgas',[(k,type(v).__name__,len(v)) for k,v in z.items()][:8]);run(mx+'nozimes/sr.json')
print('kopā',nc)
