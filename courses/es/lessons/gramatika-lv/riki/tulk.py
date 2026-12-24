"""Gramatikas lapu tulkošana. No jebkuras vietas:
 python3 tulk.py extract            -> /home/claude/w/gt/lv.txt (nr | LV | konteksts)
 python3 tulk.py check <l>          -> pārbauda /home/claude/w/gt/<l>.txt (nr|tulkojums)
 python3 tulk.py build <l>          -> ../../gramatika/<l>/NN-*.json
 python3 tulk.py view <l>           -> /home/claude/w/gt/<l>-view.txt (spāniski, LV, tulkojums) pārbaudītājam"""
import json,glob,re,sys,os,collections
H=os.path.dirname(os.path.abspath(__file__)); SRC=os.path.dirname(H); W='/home/claude/w/gt'
star=re.compile(r'\*[^*]+\*')
def pure(s): return not re.search(r'[^\W\d_]',star.sub('',s))
EKSTRA=('bankas karte','izeja','liels','vienreiz')  # 34. lapa: LV pirmajā ailē bez garumzīmēm; numurētas beigās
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
                elif b['t']=='forms': b['head']=[fn(x,'',v,'tabulas galva') if x and not pure(x) else x for x in b['head']]
                elif b['t']=='cards': b['rows']=[[fn(r[0],r[1],v,'kartīte'),r[1]] for r in b['rows']]
                else: b['rows']=[[fn(r[0],'',v,'rinda') if b['t']=='list' and not r[0].startswith('*') and (r[0] in EKSTRA or re.search('[āēīūčšžģķļņĀĒĪŪČŠŽĢĶĻŅ]',r[0])) else r[0]]+[x if pure(x) else fn(x,r[0],v,'piemērs' if b['t']=='ex' else ('saraksts' if i==0 else 'piezīme')) for i,x in enumerate(r[1:])] for r in b['rows']]
        out.append((os.path.basename(f),d))
    return out
def units():
    U=collections.OrderedDict()
    def fn(t,e,v,k): U.setdefault((t,e),(v,k)); return t
    walk(fn)
    for t in EKSTRA:
        if (t,'') in U: U.move_to_end((t,''))
    for k in [k for k,(v,_) in U.items() if v[:2]>='36']: U.move_to_end(k)  # papildu lapas aiz iepriekšējiem numuriem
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
        l=sys.argv[2]; T=load(l)
    if c=='check':
        E=[];B=[]
        for i,(t,e) in enumerate(K,1):
            x=T.get(i)
            if not x: E.append(f'{i} trūkst'); continue
            if x.count('*')%2: E.append(f'{i} * skaits: {x}')
            a,b=sorted(star.findall(t)),sorted(star.findall(x))
            ad='atvie' in t or 'atvisk' in t
            if a!=b: (B if ad or U[(t,e)][1] in('skaidrojums','intro','piezīme','kartīte','piemērs') else E).append(f'{i} spāņu daļa *…* atšķiras (LV {a} / {b}): {x}')
            if x==t and re.search('[āēīūģķļņ]',t) and l not in('lt',): E.append(f'{i} nav tulkots: {x}')
            if 'Latvij' not in t and re.search(r'(?i)\b(latvi[ae]|latvisk|latvij|latvian|lettisk|lettn|lettisch|łotew|łotys|lotyš|латыш|латиш|латвий|латвій|латви|λετον|letonc|letonca|lettone|letão|letonă|lätti|latvialai|latišk|latvsk|latvijsk)',x): E.append(f'{i} pieminēta latviešu valoda: {x}')
        for i in T:
            if not 1<=i<=len(K): E.append(f'{i} lieka rinda')
        print(l,'KĻŪDAS',len(E)); print('\n'.join(E[:80])); print('BRĪDINĀJUMI (izskatīt; pielāgotos skaidrojumos drīkst)',len(B)); print('\n'.join(B[:60]))
    if c=='view':
        o=[];last=None
        for i,(t,e) in enumerate(K,1):
            v,k=U[(t,e)]
            if v!=last: o.append('\n## '+v); last=v
            o.append(f'{i} | '+(f'ES {e} | ' if e else '')+f'LV {t} | TULK {T.get(i,"—")}')
        open(f'{W}/{l}-view.txt','w').write('\n'.join(o))
    if c=='build':
        D=os.path.join(os.path.dirname(SRC),'gramatika',l); os.makedirs(D,exist_ok=True); I={k:i for i,k in enumerate(K,1)}
        for n,d in walk(lambda t,e,v,k:T[I[(t,e)]]): json.dump(d,open(f'{D}/{n}','w'),ensure_ascii=False,indent=1)
        open(f'{SRC}/../gramatika/{l}/tulk.txt','w').write('\n'.join(f'{i}|{T[i]}' for i in sorted(T)))
        print(l,'uzbūvēts',D)
