"""tag.json + Sloleks → LEM.json {lemma:[šķira,{forma:[vietas]}]}, UNK, need: q-head/q-rest; TAG vietām"""
import json,re,collections,sltok
A=json.load(open('sl/A.json'));T=json.load(open('sl/tag.json'))
G={'m':'m','f':'z','n':'s'};N={'s':'e','d':'d','p':'m'};C={'n':'i','g':'r','d':'d','a':'t','l':'m','i':'o'}
POS={'N':'noun','V':'verb','A':'adjective','P':'pronoun','M':'numeral','R':'adverb','S':'preposition','C':'conjunction','Q':'particle','I':'interjection','Y':'abbreviation','X':'residual'}
def gnc(x):
    """classla xpos → (dzimte,skaitlis,locījums) JOS burtiem"""
    p=x[0]
    try:
        if p=='N':r=x[2:5]
        elif p=='A':r=x[3:6]
        elif p=='P':r=x[3:6]
        elif p=='M':r=x[3:6]
        else:return None
    except:return None
    if len(r)<3:return None
    return G.get(r[0],'-')+N.get(r[1],'-')+C.get(r[2],'-')
def score(e,x,lm):
    l,k,g,m,s=e;z=0
    if k==POS.get(x[0]):z+=4
    q=gnc(x)
    if q and q in m:z+=2
    if l==lm:z+=3
    if m.startswith('Sl') and not x.startswith('Np'):z-=5
    if x.startswith('Np') and m.startswith('Sl'):z+=3
    if s=='MANUAL':z+=1
    return z
LEM={};UNK=collections.defaultdict(list);HEAD={}
HD=set()
for x in list(sltok.cards())+list(sltok.lessons()):
    v=f'{x[0]}:{x[1]}'
    if x[2]=='@':HD.add((v,x[4]))
def run():
    kind={}
    for x in list(sltok.cards())+list(sltok.lessons()):
        t=re.sub(r'\*[^*]*\*','to',re.sub(r'\{[^}]*\}',' ',x[4])).replace('_','')
        if x[2]=='@':
            for q in t.split(' • '):kind[q.strip()]=1
        elif x[2]=='C':kind[t.split(' = ',1)[0].strip()]=1
        elif x[2]=='L' and len(t.split())<=3:kind[t.strip()]=1
    import re as _r
    for o in T['O'].values():
        # teikumus piesaista tekstiem pēc secības (tukša rinda starp tekstiem)
        S=o['s'];j=0;pos=0
        norm=lambda s:_r.sub(r'\s+','',s)
        for k in o['k']:
            target=len(norm(k));got=0;mine=[]
            while j<len(S) and got<target:
                got+=sum(len(norm(w[0])) for w in S[j]);mine.append(S[j]);j+=1
            yield k,T['U'][k],mine,kind.get(k,0),got==target
bad=0
if __name__=='__main__':
    heads=set()
    for k,V,S,h,ok in run():
        bad+=not ok
        for s in S:
            for w in s:
                f=w[0]
                if not re.match(r'[^\W\d_]',f):continue
                a=A.get(f.lower())
                if a is None:a=[]
                if not a:UNK[f]+=V;continue
                e=max(a,key=lambda e:score(e,w[2] or 'X',w[1]))
                REMAP={'ladija':'ladja','jest':'jesti','vilica':'vilice'}
                if e[0] in('ken','iC','ri'):continue
                e=[REMAP.get(e[0],e[0])]+list(e[1:])
                if e[3].startswith('Sl') and f[:1].isupper() and (w[2] or '').startswith('Np'):key=e[0]
                else:key=e[0]
                d=LEM.setdefault(key,[e[1],{}]);d[1].setdefault(f,[]).extend(V)
                if h:heads.add(key)
    json.dump(LEM,open('sl/LEM.json','w'),ensure_ascii=False);json.dump(UNK,open('sl/UNK.json','w'),ensure_ascii=False);json.dump(sorted(heads),open('sl/heads.json','w'),ensure_ascii=False)
    print('lemmas',len(LEM),'heads',len(heads),'unk',len(UNK),'slikta sasaiste',bad)
