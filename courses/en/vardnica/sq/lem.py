"""formas -> pamatformas: sq/lem.json {forma:[lemma]}, sq/how.json {forma:veids}"""
import json,re,collections,os,sys
sys.path.insert(0,'/home/claude/w');import fj
S,VV=json.load(open('sq/sm.json'));S0={}
for x in S:S0.setdefault(x.lower(),x)
W=json.load(open('sq/W.json'));lw=sorted({re.sub("’","'",w.lower()) for w in W})
M=collections.defaultdict(dict)  # forma -> {lemma:veids}
def leaves(x):
    if isinstance(x,dict):
        for v in x.values():yield from leaves(v)
    elif isinstance(x,list):
        for v in x:yield from leaves(v)
    elif isinstance(x,str):yield x
for p in os.listdir('vb-cache'):
    r=json.load(open('vb-cache/'+p))
    for d in r if isinstance(r,list) else [r]:
        if not isinstance(d,dict) or 'MOOD' not in d:continue
        v=d['VERB']
        for s in [d.get('PARTICIPLE','')]+list(leaves(d['MOOD'])):
            for t in re.split(r'[|/,]',s if isinstance(s,str) else ''):
                t=t.strip().lower().replace('’',"'").split(' ')[-1]
                if t:M[t].setdefault(v,'locīšana')
print('verbu formas',len(M))
VA=lambda w:w in M
for l in open('src/kaikki.org-dictionary-Albanian.jsonl'):
    d=json.loads(l);w=d['word'].lower()
    if w not in S0:continue
    for f in d.get('forms',[]):
        t=set(f.get('tags',[]))
        if t&{'table-tags','inflection-template','romanization'}:continue
        for x in f['form'].lower().split(' ')[-1:]:M[x].setdefault(S0[w],'Vikiv. formas')
for l in open('src/sqi'):
    p=l.split('\t')
    if len(p)>2 and p[0].lower() in S0:M[p[1].lower().split(' ')[-1]].setdefault(S0[p[0].lower()],'UniMorph')
CL=['jani','i','e','ma','na','u','ua','ia','më','më','ja','jua','ini','eni']
def cands(w):
    """likumi: galotne -> iespējamās pamatformas"""
    o=[]
    R=[('it',('','')),('in',('',)),('i',('',)),('u',('',)),('un',('',)),('ut',('',)),('në',('','')),('së',('',)),('ën',('ë','')),('ës',('ë','')),('a',('ë','','e','ër')),('et',('','ë','e')),('ët',('','ë')),('eve',('','ë')),('ëve',('','ë')),('ave',('ë','')),('at',('ë','','e')),('ash',('ë','')),('esh',('','ë')),('ësh',('','ë')),('sh',('',)),('t',('','ë')),('të',('','ë')),('ve',('','ë')),('n',('','ë')),('s',('','ë')),('e',('','ë')),('ë',('',)),('je',('','e')),('jes',('','e')),('jen',('','e')),('ja',('e','','je')),('jet',('','e')),
       ('ur',('oj','ur')),('ura',('ur',)),('uarit',('oj','uar')),('uarën',('uar',)),('uari',('uar',)),('uara',('uar',)),('imi',('im',)),('ime',('im',)),('imet',('im',)),('imeve',('im',)),('imit',('im',)),('imin',('im',)),
       ('ist',('ist',)),('istë',('ist',)),('istët',('ist',)),('rin',('r',)),('rit',('r',)),('nin',('r',)),('ri',('r','')),('ni',('n','')),('nj',('',)),('inj',('i','')),('injtë',('i','')),('njtë',('',)),('lli',('ll',)),('q',('k',)),('qit',('k',)),('qe',('k',)),('qet',('k',)),('qve',('k',)),('gj',('g',)),('gje',('g',)),('gjet',('g',)),('aj',('all','aj')),('ëra',('','ë')),('ërat',('','ë')),('ra',('','ë')),('rat',('','ë')),('rave',('','ë')),('dhe',('dhë',)),('sve',('s',)),('snin',('s',)),('shme',('shëm',)),('shmet',('shëm',)),('shmit',('shëm',)),('shmja',('shëm',)),('shmen',('shëm',)),('shmin',('shëm',)),('shmi',('shëm',)),('shmëve',('shëm',)),('ie',('i','je','ik','ije')),('ies',('i','ije')),('ien',('ije',)),('e',('ues','or'))]
    for a,b in R:
        if w.endswith(a) and len(w)-len(a)>1:o+=[w[:-len(a)]+z for z in b]
    return [x for x in dict.fromkeys(o) if x!=w]
L={};H={}
def red(w):
    r=fj.get(w,False)
    return r['v'] if r else None
def find(w,d=0):
    o={}
    if w in S0:o[S0[w]]='šķirklis'
    for l,k in M.get(w,{}).items():o.setdefault(l,k)
    r=red(w)
    if r:o.setdefault(r,'fjalorthi pāradrese')
    if o:return o
    if d==0:
        m=re.match(r"^(s|ç|t|m|n)'(.+)$",w)
        if m:return find(m[2]) 
        if '-' in w:
            a,b=w.rsplit('-',1)
            if a in S0 and len(b)<4:return {S0[a]:'galotne ar defisi'}
            if len(b)>2:
                x,y=find(a),find(b)
                if x and y:return {**{k:'saliktenis' for k in x},**{k:'saliktenis' for k in y}}
        m=re.match(r'^(.+?)(emi|eni|em|esh|et|en|ej|eshin|esha|eshe|eshim|eshit|u)$',w)
        if m:
            b=m[1];VS=set(VV);t={'thuh':'them','lyh':'lyej','shuh':'shuaj'}.get(b)
            for c in ([t] if t else [])+([b[:-1]+'j',b[:-1]+'n',b[:-1]] if b.endswith('h') else [])+[b,b+'ij',b+'oj',b+'ëj']:
                if c in VS:o.setdefault(c,'locīšana (pasīvs)')
            if o:return o
        for c in cands(w):
            if c in S0:o.setdefault(S0[c],'likums')
        if o:return o
        for c in sorted(CL,key=len,reverse=True):
            if w.endswith(c) and VA(w[:-len(c)]):
                return {l:'pavēle ar vietniekvārdu' for l in M[w[:-len(c)]]}
        for c in cands(w):
            if c in M:return {l:'likums+forma' for l in M[c]}
        for pre in('pa','ri','mos','para','nën','mbi','bashkë','vetë','gjysmë','mini','super'):
            if w.startswith(pre) and len(w)-len(pre)>3:
                x=find(w[len(pre):],1)
                if x:return {l:'priedēklis '+pre for l in x}
    return o
for w in lw:
    o=find(w)
    if o:L[w]=list(o);H[w]=list(o.values())
if __name__=='__main__':
    json.dump(L,open('sq/lem.json','w'),ensure_ascii=False);json.dump(H,open('sq/how.json','w'),ensure_ascii=False)
    print(len(lw),'atrastas',len(L),collections.Counter(v[0].split(' ')[0] for v in H.values()))
    r=[w for w in lw if w not in L];print(len(r))
    json.dump(r,open('sq/rest.json','w'),ensure_ascii=False);print(' '.join(r))
