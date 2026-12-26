"""tag.json + SNK datubāze → LEM.json {lemma:[šķira,{forma:[vietas]},zvaigznīte]}, UNK, heads"""
from skan import *
O=json.load(open(D+'tag.json'));L={};U=collections.defaultdict(list);H=set()
P={'S':'N','A':'A','P':'P','N':'C','V':'V','G':'A','D':'D','E':'R','O':'J','T':'T','J':'I'}
KD=set()
for x in list(sktok.cards())+list(sktok.lessons()):
    t=re.sub(r'\*[^*]*\*','to',re.sub(r'\{[^}]*\}',' ',x[4])).replace('_','')
    q=t.split(' • ') if x[2]=='@' else [t.split(' = ',1)[0]] if x[2]=='C' else [t] if x[2]=='L' and len(t.split())<=3 else []
    for z in q:KD.add(re.sub(r'\s+',' ',z).strip())
def base(q):return re.split(r'[-_`;^]',q)[0] if not re.match(r'^[^\W\d]+-[^\W\d]',q) else re.split(r'(?<=\w)[_`;^]|-\d',q)[0]
for k,(V,S) in O.items():
    for s in S:
        for f,l,t,_ in s:
            if not re.match(r'[^\W\d_]',f):continue
            a=an(f);b=base(l)
            if not a:U[f]+=V;continue
            def sc(e):
                z=0
                if P.get(e[1][0])==t[0]:z+=4
                if e[0].lower()==b.lower():z+=3
                if len(e[1])>4 and e[1][0] in 'SAPNG' and t[3]+t[4]==e[1][3].upper()+e[1][4]:z+=2
                if not e[2]:z+=.5
                if e[1][0]=='G' and b.endswith('ť'):z+=1
                if ':r' in e[1] and f[0].islower():z-=5
                if e[1].startswith('SS') is False and e[1][0]=='S':z+=0
                return z
            e=max(a,key=sc);d=L.setdefault(e[0],[e[1][0],{},e[2]]);d[1].setdefault(f,[]).extend(V);d[2]=d[2] and e[2]
            if k in KD:H.add(e[0])
json.dump(L,open(D+'LEM.json','w'),ensure_ascii=False);json.dump(U,open(D+'UNK.json','w'),ensure_ascii=False);json.dump(sorted(H),open(D+'heads.json','w'),ensure_ascii=False)
print('lemmas',len(L),'virsrakstos',len(H),'nav DB',len(U),'zvaigz.',sum(v[2] for v in L.values()))
