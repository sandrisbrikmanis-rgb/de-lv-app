"""Citu kursu priekšlikumi HTML: bija → ir pilnos teikumos ar latviešu tekstu"""
import json,re,html,hashlib,glob,difflib,sys
B='/home/claude/w/es/courses/es/';IELIKTS=len(sys.argv)>1
def blocks(p):
    o=[]
    for i,s in enumerate(open(p,encoding='utf-8').read().split('\n'),1):
        if s[:2]=='@ ':o.append({})
        elif s[:1] in 'XECTI' and s[1:2]==' ':o[-1].setdefault(s[0],[]).append((i,s))
    return o
def flat(x,p=()):
    if isinstance(x,dict):
        for k,v in x.items():yield from flat(v,p+(k,))
    elif isinstance(x,list):
        for k,v in enumerate(x):yield from flat(v,p+(k,))
    else:yield p,x
K={}
def w(x):
    if isinstance(x,dict):[w(v) for v in x.values()]
    elif isinstance(x,list):[w(v) for v in x]
    elif isinstance(x,str):K[hashlib.sha1(x.encode()).hexdigest()[:12]]=x
for f in glob.glob(B+'lessons/lv/*.json')+glob.glob(B+'variants/mx/lessons/lv/*.json'):w(json.load(open(f)))
MH=dict(flat(json.load(open(B+'variants/mx/nozimes/hu.json'))));ML=dict(flat(json.load(open(B+'variants/mx/nozimes/lv.json'))));TH=dict(flat(json.load(open(B+'variants/mx/teksti/hu.json'))));TL=dict(flat(json.load(open(B+'variants/mx/teksti/lv.json'))))
def val(s):
    m=re.match(r'(?:"[^"]+": )?(".*"),?$',s.strip());return json.loads(m[1]) if m else s
def lv(f,n,a):
    if f.startswith('cards'):
        H=blocks(B+f);T=blocks(B+'cards/nozimes/txt/'+f.split('/')[-1])
        for b,c in zip(H,T):
            for k,v in b.items():
                for j,(i,s) in enumerate(v):
                    if i==n:
                        q=c[k][j][1][2:];return ' | '.join(q.split(' = ')[1:]) if k in 'EC' else q
    if f.startswith('lessons'):return K.get(re.match(r'"(\w+)"',a)[1],'')
    H,L=(MH,ML) if 'nozimes' in f else (TH,TL);v=val(a)
    return next((str(L.get(p,'')) for p,x in H.items() if x==v),'')
def mk(a,b,c):
    A=re.findall(r'\w+|\W',a);Q=re.findall(r'\w+|\W',b);r=''
    for t,i,j,k,l in difflib.SequenceMatcher(None,A,Q,autojunk=False).get_opcodes():
        s=html.escape(''.join(A[i:j]));r+=s if t=='equal' else f'<b class={c}>{s}</b>' if s else ''
    return r
cl=lambda s:re.sub('[*_]','',val(s) if s[:1]=='"' else s[2:])
R=[x.rstrip('\n').split('\t') for x in open('hu/citi-ieteikumi.tsv')]
H='<!DOCTYPE html><html lang=lv><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>Ungāru teksts citos kursos</title><style>body{font:16px/1.5 system-ui;max-width:900px;margin:24px auto;padding:0 16px;color:#222;background:#fff}div{border-top:1px solid #ccc;padding:12px 0}p{margin:3px 0}.v{color:#b00020}.j{color:#0a7a2f}small{color:#555}</style>'
H+=f'<h1>Tās pašas kļūdas spāņu un Meksikas kursā: {len(R)} vietas</h1><p>'+('Ielikts.' if IELIKTS else 'Vēl nav ielikts: gaida Tavu „jā”. Vācu kursā šādu kļūdu nav.')+'</p>';c=0;nl=0
for t,p in(('Spāņu kurss: kartītes','cards'),('Spāņu kurss: nodarbības','lessons'),('Meksikas kurss','variants')):
    q=[r for r in R if r[0].startswith(p)];H+=f'<h2>{t} ({len(q)})</h2>'
    for f,n,a,b,y in q:
        a0=b if IELIKTS and f.startswith("variants") else a
        c+=1;l=lv(f,int(n),a0);nl+=not l;u,v=cl(a),cl(b);H+=f'<div><p><strong>{c}.</strong> Latviski: {html.escape(re.sub("[*_]","",l) or "—")}</p><p>Bija: {mk(u,v,"v")}</p><p>Ir: {mk(v,u,"j")}</p><p><small>Iemesls: {html.escape(y)}</small></p></div>'
open('bib/HU/Ungāru citi kursi - priekšlikumi.html','w').write(H);print(c,'bez LV',nl)
