"""Tulkošanas darba saraksts: python3 i18n_prep.py <l> (no repo saknes; vispirms pair.js → $W/map_<l>.json).
todo.txt = jātulko (nr|lauks|spāņu|LV), have.txt = jau ir vācu kursā. Izrunu iekavās atstāj latviešu burtiem — i18n_asm.py to pārraksta."""
import json,glob,os,re,sys
W=os.environ.get('W','/home/claude/w')
sys.path.insert(0,'courses/es/tools')
import lesson_i18n as T
lv=json.load(open('courses/es/lessons/i18n/lv.json'))
ctx={};order=[];ipa=set()
def w(x,f):
    if isinstance(x,dict):
        for k,v in x.items():
            if k in T.FIELDS and isinstance(v,str) and v:
                K=T.key(v)
                if K not in ctx: ctx[K]=(f,k,[]);order.append(K)
                if k=='ipa': ipa.add(v)
                if k=='lv' and x.get('es') and x['es'] not in ctx[K][2]: ctx[K][2].append(x['es'])
            else: w(v,f)
    elif isinstance(x,list):
        for v in x:w(v,f)
for f,d in T.files(): w(json.load(open(f)),('mx-' if 'variants' in f else '')+f.split('/')[-1][:-5])
words={a for i in ipa for a in re.split(r'[ ,/]+',i)}|set('LE-e le-ER SIge himNAsja BJEnes Ača'.split())
def ispron(t): 
    return bool(t) and all(a in words or re.search(r'^(?!MEKS)[a-zčņ-]*[A-ZČŅ]{1,}[a-zčņA-Z-]*$',a) and a not in('a, al, le, les','Jūs','Meksikā','Spānijā','Artikuli') for a in re.split(r'[ ,/]+',t)) and not re.search('[āēīšž]|^(ar|a|ir|un|to|tu|no|e|te|en|le|de)$',t)
isipa={T.key(i) for i in ipa}
if __name__=='__main__':
    pr={p for v in lv.values() for p in re.findall(r'\(([^()]*)\)',v)}
    print('PRON',sorted(p for p in pr if ispron(p)));print('NOT',sorted(p for p in pr if not ispron(p)))
    json.dump([order,ctx,sorted(isipa)],open(''+W+'/ctx.json','w'),ensure_ascii=False)
    m=json.load(open(''+W+'/map_'+sys.argv[1]+'.json'))
    n=0;a=open(''+W+'/todo.txt','w');b=open(''+W+'/have.txt','w')
    last=None
    for i,K in enumerate(order):
        if K in isipa and ctx[K][1]=='ipa': continue
        t=lv[K];f,k,es=ctx[K]
        if t in m: b.write(f'{i}|{es[0] if es else ""}|{t}|{m[t]}\n');continue
        if f!=last: a.write(f'## {f}\n');last=f
        a.write(f'{i}|{k[0] if k!="lv" else ""}|{" ¦ ".join(es[:2])}|{t}\n');n+=1
    print(n,len(order))
