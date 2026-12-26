"""parbauditie.tsv, gala saraksts (vecā → galīgā rinda) un HTML pilnos teikumos"""
import glob,os,re,html,difflib,subprocess,collections
D='2026-12-26';K='kt/sr/';R='/home/claude/de-lv-app/';T='courses/en/cards/tulk/'
why=collections.defaultdict(list);wd={}
for v in('vard1f','vard2f','vard3f','vard4f'):
    for p in sorted(glob.glob(K+v+'/*.tsv')):
        for s in open(p):
            x=s.rstrip('\n').split('\t');f=os.path.basename(p)[:-4];why[f,x[3]]=why.pop((f,x[2]),[])+[x[4]]
BASE='56e52aeac'
G=[]
for p in sorted(glob.glob(R+T+'sr/*.txt')):
    f=os.path.basename(p)[:-4];a=subprocess.run(['git','-C',R,'show',f'{BASE}:{T}sr/{f}.txt'],capture_output=True,text=True).stdout.split('\n');b=open(p).read().split('\n');S=open(R+T+f'src/{f}.txt').read().split('\n');assert len(a)==len(b)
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
for g in G:a,b=d(g[5],g[6]);o.append(f'{a}\t\tEN kartītes (SR) {g[0]} {g[2]}\tlabots\t{b}\t{g[7]}\t{D}')
for s in open(K+'noraiditie.tsv'):
    x=s.rstrip('\n').split('\t')
    if len(x)>5:
        a,b=d(x[3],x[4]);o.append(f'{a}\t\tEN kartītes (SR) {x[0]} {x[1]}\tatstāts\t{b} (palīga ieteikums, noraidīts)\t{x[5]}\t{D}')
for p in ('vard1f-nod.tsv','vard2f-nod.tsv'):
    if os.path.exists(K+p):
        for s in open(K+p):
            x=s.rstrip('\n').split('\t');o.append(f'{x[1]}\t{x[0]}\tEN nodarbības (SR)\tlabots\t{x[2]}\t{x[3]}\t{D}')
for s in list(open(K+'vard1-nav.tsv'))+['\t'.join(['bez para / rasparen; puzati / puziti; pion / pešak; parking automat / parking-automat; vam / Vam','k-08, k-13:555, k-17:750, k-20:621, k-21:447, k-24, k-25, us-papildus','2. palīga jautājumi: abas formas ir pareizas vai avota nav; nemainīts'])]:
    x=s.rstrip('\n').split('\t')
    if len(x)>2:o.append(f'{x[0]}\t\tEN kartītes (SR) {x[1]}\tneapstiprināts, atstāts\t\t{x[2]}\t{D}')
open('bib/SR/parbauditie.tsv','w').write('\n'.join(o)+'\n');print('parbauditie',len(o)-1)
def mk(a,b,c):
    A=re.findall(r'\w+|\W',a);B=re.findall(r'\w+|\W',b);r=''
    for t,i,j,k,l in difflib.SequenceMatcher(None,A,B,autojunk=False).get_opcodes():
        s=html.escape(''.join(A[i:j]));r+=s if t=='equal' else f'<b class={c}>{s}</b>' if s else ''
    return r
def grp(y):
    if '„znači' in y:return 2,'Vārda forma vai pēdiņas aiz „znači”'
    return 1,'Vārdi, rakstība, nozīme un citi labojumi'
H='<!DOCTYPE html><html lang=lv><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>Serbu labojumi</title><style>body{font:16px/1.5 system-ui;max-width:900px;margin:24px auto;padding:0 16px;color:#222;background:#fff}div{border-top:1px solid #ccc;padding:12px 0}p{margin:3px 0}.v{color:#b00020}.j{color:#0a7a2f}small{color:#555}</style>'
H+=f'<h1>Serbu labojumi angļu kursā: {len(G)} rindas</h1>';c=0
S=collections.Counter()
for k,t in sorted({grp(g[7]) for g in G}):
    q=[g for g in G if grp(g[7])[0]==k];S[t]=len(q);H+=f'<h2>{t} ({len(q)})</h2>'
    for f,i,w,en,lv,u,v,y in q:c+=1;a,b=re.sub('[*_]','',u[2:]),re.sub('[*_]','',v[2:]);H+=f'<div><p><strong>{c}. {html.escape(w)}</strong> — {html.escape(en)}</p><p>Latviski: {html.escape(lv)}</p><p>Bija: {mk(a,b,"v")}</p><p>Ir: {mk(b,a,"j")}</p><p><small>Iemesls: {html.escape(y)}</small></p></div>'
NODR=[x.rstrip('\n').split('\t') for p in ('vard1f-nod.tsv','vard2f-nod.tsv') if os.path.exists(K+p) for x in open(K+p)]
SK={int(z.split(' | ')[0]):z.split(' | ') for q in range(1,6) for z in open(f'tr/sr/skats-{q}.txt').read().split('\n') if re.match(r'\d+ \|',z)}
H+=f'<h2>Nodarbības ({len(NODR)})</h2>'
for x in NODR:H+=f'<div><p><strong>{x[0]}. {html.escape(SK[int(x[0])][1])}</strong></p><p>Latviski: {html.escape(SK[int(x[0])][2])}</p><p>Bija: {mk(x[1],x[2],"v")}</p><p>Ir: {mk(x[2],x[1],"j")}</p><p><small>Iemesls: {html.escape(x[3])}</small></p></div>'
open('bib/SR/Serbu labojumi.html','w').write(H);print(S)
for g in G:
    if grp(g[7])[0]==1:print(f'{g[0]}:{g[1]} [{g[2]}] EN {g[3]} | LV {g[4]}\n  bija: {g[5][2:]}\n  ir:   {g[6][2:]}')
