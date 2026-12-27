"""tag.json (classla) + „Речко” → LEM.json {lemma:[vārdšķira,{forma:[vietas]}]}, UNK, heads"""
import re,json,collections,bgtok
from bgskan import an,D,pos,unacc
T=json.load(open(D+'tag.json'))
UP={'N':'N','A':'AMP','V':'VA','D':'RA','R':'SR','C':'CR','P':'P','M':'MAR','T':'QCR','I':'I','H':'N'}
def score(e,x,lm):
    l,t,ty,i=e;p=pos(ty);z=0
    if p[0] in UP.get(x[0],x[0]):z+=4
    if l.lower()==(lm or '').lower():z+=3
    if x[0]=='N' and p=='N' and len(x)>2 and {'m':'noun_male','f':'noun_female','n':'noun_neutral'}.get(x[2])==ty:z+=2
    if p=='Np' and not x.startswith('Np'):z-=5
    if p=='O':z-=1
    if ('зват' in t):z-=1
    return z
def run():
    kind={}
    for x in list(bgtok.cards())+list(bgtok.lessons()):
        t=re.sub(r'\*[^*]*\*','to',re.sub(r'\{[^}]*\}',' ',x[4])).replace('_','')
        if x[2]=='@':
            for q in t.split(' • '):kind[q.strip()]=1
        elif x[2]=='C':kind[t.split(' = ',1)[0].strip()]=1
        elif x[2]=='L' and len(t.split())<=3:kind[t.strip()]=1
    for o in T['O'].values():
        S=o['s'];j=0;nm=lambda s:re.sub(r'\s+','',s)
        for k in o['k']:
            target=len(nm(k));got=0;mine=[]
            while j<len(S) and got<target:got+=sum(len(nm(w[0])) for w in S[j]);mine.append(S[j]);j+=1
            yield k,T['U'][k],mine,kind.get(k,0),got==target
if __name__=='__main__':
    L={};U=collections.defaultdict(list);H=set();bad=0
    for k,V,S,h,ok in run():
        bad+=not ok
        for s in S:
            for w in s:
                f=w[0]
                if not re.match(r'[А-Яа-яѝЍ]',f):continue
                a=an(f)
                if not a:U[f]+=V;continue
                e=max(a,key=lambda e:score(e,w[2] or 'X',w[1] or ''))
                d=L.setdefault(e[0],[pos(e[2]),{}]);d[1].setdefault(f,[]).extend(V)
                if h:H.add(e[0])
    json.dump(L,open(D+'LEM.json','w'),ensure_ascii=False);json.dump(U,open(D+'UNK.json','w'),ensure_ascii=False);json.dump(sorted(H),open(D+'heads.json','w'),ensure_ascii=False)
    print('lemmas',len(L),'heads',len(H),'unk',len(U),'slikta sasaiste',bad)
