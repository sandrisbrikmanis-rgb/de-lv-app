"""parbauditie.tsv, gala saraksts (vecā → galīgā rinda) un HTML pilnos teikumos"""
import glob,os,re,html,difflib,subprocess,collections
D='2026-12-26';K='kt/et/';R='/home/claude/de-lv-app/';T='courses/en/cards/tulk/'
why=collections.defaultdict(list);wd={}
for v in('vard1f','vard2','vard3'):
    for p in sorted(glob.glob(K+v+'/*.tsv')):
        for s in open(p):
            x=s.rstrip('\n').split('\t');f=os.path.basename(p)[:-4];why[f,x[3]]=why.pop((f,x[2]),[])+[x[4]]
BASE='b351b8db6'
G=[]
for p in sorted(glob.glob(R+T+'et/*.txt')):
    f=os.path.basename(p)[:-4];a=subprocess.run(['git','-C',R,'show',f'{BASE}:{T}et/{f}.txt'],capture_output=True,text=True).stdout.split('\n');b=open(p).read().split('\n');S=open(R+T+f'src/{f}.txt').read().split('\n');assert len(a)==len(b)
    hs=[k for k,s in enumerate(S) if s[:2]=='@ '];n=-1
    for i,(u,v) in enumerate(zip(a,b)):
        if v[:2]=='@ ':n+=1;h=i
        if u!=v:
            s=S[hs[n]+i-h];w=S[hs[n]][2:].split(' | ')[0];cl=lambda z:re.sub(r'[_*]','',z[2:])
            if s[0]=='@':en,lv=w,s.split(' | ')[3]
            elif s[0]=='E':en,lv=cl(s).split(' = ',1)
            elif s[0]=='C':z=cl(s).split(' = ');en,lv=z[2].split(' – ',1);en=z[0]+' = '+en;lv=z[1]+' = '+lv
            else:en,lv='(skaidrojums)',cl(s)
            assert why.get((f,v)),(f,v);G.append((f,i+1,w,en,lv,u,v,' + '.join(why[f,v])))
print('mainītas rindas',len(G))
def d(a,b):
    W=lambda s:re.findall(r"„?[\w-]+“?",re.sub(r'\*[^*]*\*','',s[2:]).replace('_',''));x,y=W(a),W(b)
    r=list(dict.fromkeys((' '.join(x[i:j]),' '.join(y[k:l])) for t,i,j,k,l in difflib.SequenceMatcher(None,x,y,autojunk=False).get_opcodes() if t!='equal'));return '; '.join(p for p,_ in r),'; '.join(q for _,q in r)
o=['vards\tnr\tkurss\tspriedums\taizstaj\tavots\tdatums']
for g in G:a,b=d(g[5],g[6]);o.append(f'{a}\t\tEN kartītes (ET) {g[0]} {g[2]}\tlabots\t{b}\t{g[7]}\t{D}')
o.append(f'tisler\t631\tEN nodarbības (ET)\tatstāts\tpuusepp (1. palīga ieteikums, noraidīts)\tLV „galdnieks“; PONS carpenter = Zimmermann vai Tischler; k-01 arī „tisler“\t{D}')
for s in open(K+'vard1-nav.tsv'):
    x=s.rstrip('\n').split('\t')
    if len(x)>2:o.append(f'{x[0]}\t\tEN kartītes (ET) {x[1]}\tneapstiprināts, atstāts\t\t{x[2]}\t{D}')
open('bib/ET/parbauditie.tsv','w').write('\n'.join(o)+'\n');print('parbauditie',len(o)-1)
def mk(a,b,c):
    A=re.findall(r'\w+|\W',a);B=re.findall(r'\w+|\W',b);r=''
    for t,i,j,k,l in difflib.SequenceMatcher(None,A,B,autojunk=False).get_opcodes():
        s=html.escape(''.join(A[i:j]));r+=s if t=='equal' else f'<b class={c}>{s}</b>' if s else ''
    return r
def grp(y):
    if 'kails nominatīvs' in y.lower():return 2,'Vārda nozīme aiz „tähendab“ ielikta pēdiņās'
    if '-ma nenoteiksme neder' in y:return 3,'Darbības vārda forma aiz „tähendab“'
    return 1,'Nepareizi vai neapstiprināti vārdi, rakstība un formas'
H='<!DOCTYPE html><html lang=lv><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>Igauņu labojumi</title><style>body{font:16px/1.5 system-ui;max-width:900px;margin:24px auto;padding:0 16px;color:#222;background:#fff}div{border-top:1px solid #ccc;padding:12px 0}p{margin:3px 0}.v{color:#b00020}.j{color:#0a7a2f}small{color:#555}</style>'
H+=f'<h1>Igauņu labojumi angļu kursā: {len(G)} rindas</h1>';c=0
S=collections.Counter()
for k,t in sorted({grp(g[7]) for g in G}):
    q=[g for g in G if grp(g[7])[0]==k];S[t]=len(q);H+=f'<h2>{t} ({len(q)})</h2>'
    for f,i,w,en,lv,u,v,y in q:c+=1;a,b=re.sub('[*_]','',u[2:]),re.sub('[*_]','',v[2:]);H+=f'<div><p><strong>{c}. {html.escape(w)}</strong> — {html.escape(en)}</p><p>Latviski: {html.escape(lv)}</p><p>Bija: {mk(a,b,"v")}</p><p>Ir: {mk(b,a,"j")}</p><p><small>Iemesls: {html.escape(y)}</small></p></div>'
open('bib/ET/Igaunu labojumi.html','w').write(H);print(S)
for g in G:
    if grp(g[7])[0]==1:print(f'{g[0]}:{g[1]} [{g[2]}] EN {g[3]} | LV {g[4]}\n  bija: {g[5][2:]}\n  ir:   {g[6][2:]}')
