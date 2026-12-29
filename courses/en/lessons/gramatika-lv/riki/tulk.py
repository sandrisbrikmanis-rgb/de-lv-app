"""Gramatikas lapu tulkošana. No jebkuras vietas:
 python3 tulk.py extract            -> /home/claude/w/egt/lv.txt (nr | LV | konteksts)
 python3 tulk.py check <l>          -> pārbauda /home/claude/w/egt/<l>.txt (nr|tulkojums)
 python3 tulk.py build <l>          -> ../../gramatika/<l>/NN-*.json
 python3 tulk.py view <l>           -> /home/claude/w/egt/<l>-view.txt (angliski, LV, tulkojums) pārbaudītājam"""
import json,glob,re,sys,os,collections
H=os.path.dirname(os.path.abspath(__file__)); SRC=os.path.dirname(H); W=os.environ.get('EGT','/home/claude/w/egt')
star=re.compile(r'\*[^*]+\*')
PR=re.compile(r'\((wēkt|pleid|WONtid|sed|et|sō|bōt|dan|gon|woz|wē|jūst tu|red|wount|GONa|kud|wud|mait|MAsnt|hūz|riSĪT)\)')
mark=lambda s:PR.sub(r'{\1}',s)   # izruna: tulkojumā paliek {…}, būvējot kļūst par (…) valodas burtiem (tools/pron.py)
PL=re.compile(r'\{[^}]*\}')
def pure(s): return not re.search(r'[^\W\d_]',star.sub('',s))
LVV=re.compile(r'(?i)[āēīūčšžģķļņ]|\b(ar|bez|artikula|pulkstenis|diena|vai|datums|gads|gadalaiks|dienas|dala|aiz|fabrika|novele|veikals|kostīms|cik|daudz|maz|daži|no|simpātisks|lietvārdu|lietvārds|tagadne|pagātne|formu)\b')
lvc=lambda x:bool(x) and not pure(x) and bool(LVV.search(star.sub('',x)))
def walk(fn):
    """fn(teksts, es, vieta, veids) -> jaunais teksts"""
    out=[]
    for f in sorted(glob.glob(SRC+'/[0-9]*.json')):
        d=json.load(open(f)); n=os.path.basename(f)[:2]
        for k in('title','pec','intro'): d[k]=fn(d[k],'',n,k)
        for s in d['sections']:
            v=n+' '+s['title']; s['title']=fn(s['title'],'',n,'virsraksts')
            for b in s['b']:
                if b['t']=='text': b['s']=fn(b['s'],'',v,'skaidrojums')
                elif b['t']=='forms':
                    b['head']=[fn(x,'',v,'tabulas galva') if lvc(x) else x for x in b['head']]
                    b['rows']=[[fn(x,'',v,'tabula') if lvc(x) else x for x in r] for r in b['rows']]
                elif b['t']=='cards': b['rows']=[[fn(r[0],r[1],v,'kartīte'),r[1]] for r in b['rows']]
                else: b['rows']=[[fn(r[0],'',v,'rinda') if b['t']=='list' and lvc(r[0]) else r[0]]+[x if pure(x) else fn(x,r[0],v,'piemērs' if b['t']=='ex' else ('saraksts' if i==0 else 'piezīme')) for i,x in enumerate(r[1:])] for r in b['rows']]
        out.append((os.path.basename(f),d))
    return out
def units():
    U=collections.OrderedDict()
    def fn(t,e,v,k): U.setdefault((mark(t),e),(v,k)); return t
    walk(fn)
    return U
def load(l):
    T={}
    for x in open(f'{W}/{l}.txt',encoding='utf-8'):
        m=re.match(r'\s*(\d+)\s*\|\s?(.*?)\s*$',x)
        if m: T[int(m[1])]=m[2]
    return T
if __name__=='__main__':
    c=sys.argv[1]; U=units(); K=list(U)
    if c=='extract':
        os.makedirs(W,exist_ok=True); o=[];last=None
        for i,(t,e) in enumerate(K,1):
            v,k=U[(t,e)]
            if v!=last: o.append('\n## '+v); last=v
            o.append(f'{i} | {t} | [{k}]'+(f' {e}' if e else ''))
        open(W+'/lv.txt','w').write('\n'.join(o)); print(len(K),'rindas',sum(len(t) for t,_ in K),'zīmes')
    else:
        l=sys.argv[2]; T=load(l) if l!='lv' else {}
    if c=='check':
        E=[];B=[]
        for i,(t,e) in enumerate(K,1):
            x=T.get(i)
            if not x: E.append(f'{i} trūkst'); continue
            if x.count('*')%2: E.append(f'{i} * skaits: {x}')
            a,b=sorted(star.findall(t)),sorted(star.findall(x))
            ad='atvie' in t or 'atvisk' in t
            if a!=b: (B if ad or U[(t,e)][1] in('skaidrojums','intro','piezīme','kartīte','piemērs') else E).append(f'{i} angļu daļa *…* atšķiras (LV {a} / {b}): {x}')
            if sorted(PL.findall(t))!=sorted(PL.findall(x)): E.append(f'{i} izruna {{…}} atšķiras: {x}')
            if x==t and re.search('[āēīūģķļņ]',t) and l not in('lt',): E.append(f'{i} nav tulkots: {x}')
            if 'Latvij' not in t and re.search(r'(?i)\b(latvi[ae]|latvisk|latvij|latvian|lettisk|lettn|lettisch|łotew|łotys|lotyš|латыш|латиш|латвий|латвій|латви|λετον|letonc|letonca|lettone|letão|letonă|lätti|latvialai|latišk|latvsk|latvijsk)',x): E.append(f'{i} pieminēta latviešu valoda: {x}')
        for i in T:
            if not 1<=i<=len(K): E.append(f'{i} lieka rinda')
        print(l,'KĻŪDAS',len(E)); print('\n'.join(E[:80])); print('BRĪDINĀJUMI (izskatīt; pielāgotos skaidrojumos drīkst)',len(B)); print('\n'.join(B[:60]))
    if c=='view':  # view <l> [tisas]: ar 'tisas' samaina vietām 3 piemēru pārus (palīga uzmanības pārbaude); atbildes .t/<l>.json
        T=dict(T)
        if 'tisas' in sys.argv:
            import random; R=random.Random(l+'2'); C=[i for i,k in enumerate(K,1) if U[k][1]=='piemērs' and i in T]; z=R.sample(C,6); os.makedirs(W+'/.t',exist_ok=True)
            for a,b in zip(z[:3],z[3:]): T[a],T[b]=T[b],T[a]
            json.dump(sorted(z),open(f'{W}/.t/{l}.json','w'))
        o=[];last=None
        for i,(t,e) in enumerate(K,1):
            v,k=U[(t,e)]
            if v!=last: o.append('\n## '+v); last=v
            o.append(f'{i} | '+(f'EN {e} | ' if e else '')+f'LV {t} | TULK {T.get(i,"—")}')
        open(f'{W}/{l}-view.txt','w').write('\n'.join(o))
    if c=='build':  # build <l>|lv -> ../gramatika/<l>/ (GB) un variants/us/lessons/gramatika/<l>/ (ASV)
        EN=os.path.join(SRC,'../..'); sys.path.insert(0,EN+'/tools')
        import pron; from pron import Pron; pron.WEAK.discard('et')  # ate: uzsvērts
        P=Pron(l) if l!='lv' else (lambda x:x); I={k:i for i,k in enumerate(K,1)}; US=json.load(open(EN+'/variants/us/gramatika.json'))
        rx=re.compile(r'\b('+'|'.join(US['vardi'])+r')\b')
        def us(x,en):  # en: viss lauks ir angliski; citādi tikai *…*
            if x in US['rindas']: return US['rindas'][x]
            if any(n in x for n in US['nemainit']): return x
            f=lambda y:rx.sub(lambda m:US['vardi'][m[1]],US['rindas'].get(y,y))
            return f(x) if en else star.sub(lambda m:f(m[0]),x)
        for v,D in (('gb',f'{EN}/lessons/gramatika/{l}'),('us',f'{EN}/variants/us/lessons/gramatika/{l}')):
            if (v,l)==('gb','lv'): continue
            os.makedirs(D,exist_ok=True)
            pl=lambda x:PL.sub(lambda m:'('+P(US['izruna'].get(m[0][1:-1],m[0][1:-1]) if v=='us' else m[0][1:-1])+')',x)
            tr=lambda t,e,q,k:pl(mark(t) if l=='lv' else T[I[(mark(t),e)]])
            for n,d in walk(tr):
                if v=='us': d['subtitle']=us(d['subtitle'],1); d['intro']=us(d['intro'],0)
                for q in d['sections']:
                    for b in q['b']:
                        if b['t']=='list': b['rows']=[[pl(mark(r[0]))]+r[1:] for r in b['rows']]
                        if v=='us':
                            if b['t']=='text': b['s']=us(b['s'],0)
                            elif b['t']!='forms': b['rows']=[[us(x,(b['t']=='cards')==(j==1) and j<2 and not (b['t']=='list' and lvc(x))) for j,x in enumerate(r)] for r in b['rows']]
                json.dump(d,open(f'{D}/{n}','w',encoding='utf-8'),ensure_ascii=False,indent=1)
        if l!='lv': open(f'{EN}/lessons/gramatika/{l}/tulk.txt','w').write('\n'.join(f'{i}|{T[i]}' for i in sorted(T)))
        print(l,'uzbūvēts')
