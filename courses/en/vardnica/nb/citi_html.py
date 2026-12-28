"""Citu kursu priekšlikumi HTML: bija → ir pilnos teikumos ar latviešu tekstu"""
import json,re,html,difflib,sys,subprocess
E='/home/claude/w/es/';IELIKTS=len(sys.argv)>1
def js(p):return json.loads(subprocess.run(['node','-e','const fs=require("fs"),vm=require("vm");let s=fs.readFileSync(process.argv[1],"utf8");const n=s.match(/(?:const|let|var)\\s+(\\w+)\\s*=/)[1];const c={window:{}};vm.createContext(c);vm.runInContext(s+";globalThis.__r="+n,c);process.stdout.write(JSON.stringify(c.__r))',p],capture_output=True,text=True,check=True).stdout)
def flat(x,p=()):
    if isinstance(x,dict):
        for k,v in x.items():yield from flat(v,p+(k,))
    elif isinstance(x,list):
        for k,v in enumerate(x):yield from flat(v,p+(k,))
    else:yield p,x
ld=lambda p:js(p) if p.endswith('.js') else json.load(open(p))
C={}
ESLV=json.load(open('tmp/es_lv.json'))
def pair(f):
    if f not in C:
        g=f.replace('data/nb/','data/').replace('cards/nb/','cards/lv/').replace('/nb.json','/lv.json');C[f]=(list(flat(ld(E+f))),dict(flat(ld(E+g))))
    return C[f]
def blocks(p):
    o=[]
    for i,s in enumerate(open(p,encoding='utf-8').read().split('\n'),1):
        if s[:2]=='@ ':o.append({'@':[(i,s)]})
        elif s[:1] in 'XECTI' and s[1:2]==' ':o[-1].setdefault(s[0],[]).append((i,s))
    return o
def val(s):
    m=re.match(r'(?:"[^"]+": )?(".*"),?$',s.strip());return json.loads(m[1]) if m else s
def lv(f,n,a):
    if f.endswith('.txt'):
        for b,c in zip(blocks(E+f),blocks(E+'courses/es/cards/nozimes/txt/'+f.split('/')[-1])):
            for k,v in b.items():
                for j,(i,s) in enumerate(v):
                    if i==n:
                        q=c[k][j][1][2:];return q.split(' | ')[-1] if k=='@' else ' = '.join(q.split(' = ')[1:]) if k in 'EC' else q
    if 'lessons/i18n' in f:return ESLV.get(a.strip().split('"')[1],'')
    if f.endswith('vardi.tsv'):return ''
    try:H,L=pair(f)
    except Exception as e:return ''
    v=val(a);return next((str(L[p]) for p,x in H if x==v and p in L),'')
def mk(a,b,c):
    A=re.findall(r'\w+|\W',a);Q=re.findall(r'\w+|\W',b);r=''
    for t,i,j,k,l in difflib.SequenceMatcher(None,A,Q,autojunk=False).get_opcodes():
        s=html.escape(''.join(A[i:j]));r+=s if t=='equal' else f'<b class={c}>{s}</b>' if s else ''
    return r
cl=lambda s:re.sub('[*_]','',val(s) if s[:1]=='"' else s[2:])
R=[x.rstrip('\n').split('\t') for x in open('nb/citi-ieteikumi.tsv')]
H='<!DOCTYPE html><html lang=lv><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>Norvēģu teksts citos kursos</title><style>body{font:16px/1.5 system-ui;max-width:900px;margin:24px auto;padding:0 16px;color:#222;background:#fff}div{border-top:1px solid #ccc;padding:12px 0}p{margin:3px 0}.v{color:#b00020}.j{color:#0a7a2f}small{color:#555}</style>'
H+=f'<h1>Tās pašas kļūdas vācu, spāņu un Meksikas kursā: {len(R)} vietas</h1><p>'+('Ielikts.' if IELIKTS else 'Vēl nav ielikts: gaida Tavu „jā”.')+'</p>';c=nl=0
for t,q in (('Vācu kurss',[r for r in R if r[0][:4]=='data']),('Spāņu kurss',[r for r in R if r[0][:7]=='courses' and '/mx/' not in r[0]]),('Meksikas kurss',[r for r in R if '/mx/' in r[0]])):
    H+=f'<h2>{t} ({len(q)})</h2>'
    for f,n,a,b,y,g_ in q:
        c+=1;l=lv(f,int(n),b if IELIKTS and not f.endswith('.txt') else a);nl+=not l
        if f.endswith('vardi.tsv'):
            q_=a.split('⇥');l='(spāņu vārds: '+q_[3]+')';a,b='  '+q_[4],'  '+b.split('⇥')[4]
        u,v=cl(a),cl(b)
        if len(u)>600:
            k=next(j for j in range(len(u)) if u[j]!=v[j]);u,v=['…'+re.sub('<[^>]*>',' ',z[max(0,k-120):k+160])+'…' for z in(u,v)];l=''
        H+=f'<div><p><strong>{c}.</strong> Latviski: {html.escape(re.sub("[*_]","",l) or "—")}</p><p>Bija: {mk(u,v,"v")}</p><p>Ir: {mk(v,u,"j")}</p><p><small>Iemesls: {html.escape(y)}</small></p></div>'
open('bib/NB/Norvēģu citi kursi - priekšlikumi.html','w').write(H);print(c,'bez LV',nl)
