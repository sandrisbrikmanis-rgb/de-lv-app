import glob,os,re,html,difflib
R='/home/claude/de-lv-app/courses/en/cards/tulk/';o=[]
def mk(a,b,c):
    A=re.findall(r'\w+|\W',a);B=re.findall(r'\w+|\W',b);r=''
    for t,i,j,k,l in difflib.SequenceMatcher(None,A,B,autojunk=False).get_opcodes():
        s=html.escape(''.join(A[i:j]));r+=s if t=='equal' else f'<b class={c}>{s}</b>' if s else ''
    return r
cl=lambda s:re.sub(r'[_*]','',s[2:])
for v in('vard1f','vard2f'):
    for p in sorted(glob.glob(f'kt/is/{v}/*.tsv')):
        b=os.path.basename(p)[:-4];S=open(R+f'src/{b}.txt').read().split('\n');T=open(R+f'is/{b}.txt').read().split('\n')
        for l in open(p):
            x=l.rstrip('\n').split('\t');i=T.index(x[3]);h=[k for k,s in enumerate(T[:i+1]) if s[:2]=='@ '];q=[k for k,s in enumerate(S) if s[:2]=='@ '][len(h)-1];s=S[q+i-h[-1]]
            if s[0]=='@':z=s.split(' | ');en,lv=z[0][2:],z[3]
            elif s[0]=='E':en,lv=cl(s).split(' = ',1)
            elif s[0]=='C':z=cl(s).split(' = ');en,lv=z[2].split(' – ',1)
            else:en,lv='(skaidrojums)',cl(s)
            o.append((x[0],en,lv,cl(x[2]),cl(x[3]),x[4]))
for l,e,v in zip(open('kt/is/vard1f-nod.tsv'),['(7. nodarbība)']*2,["4. Noliegta pavēle: don't",'Nosauc trīs pavēles: parasto, noliegto un pieklājīgo.']):
    x=l.rstrip('\n').split('\t');o.append(('7. nodarbība',e,v,re.sub('[*_]','',x[1]),re.sub('[*_]','',x[2]),x[3]))
o.sort(key=lambda r:(r[5][:25],r[0]))
h='<!DOCTYPE html><html lang=lv><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>Islandiešu labojumi</title><style>body{font:16px/1.5 system-ui;max-width:900px;margin:24px auto;padding:0 16px;color:#222;background:#fff}div{border-top:1px solid #ccc;padding:12px 0}p{margin:3px 0}.v{color:#b00020}.j{color:#0a7a2f}small{color:#555}</style><h1>Islandiešu labojumi angļu kursā: '+str(len(o))+' rinda</h1>'
for n,(w,en,lv,a,b,y) in enumerate(o,1):h+=f'<div><p><strong>{n}. {html.escape(w)}</strong> — {html.escape(en)}</p><p>Latviski: {html.escape(lv)}</p><p>Bija: {mk(a,b,"v")}</p><p>Ir: {mk(b,a,"j")}</p><p><small>Iemesls: {html.escape(y)}</small></p></div>'
open('/mnt/user-data/outputs/Islandiesu labojumi.html','w').write(h);print(len(o));print(re.sub('<[^>]+>',' ',h)[600:2200])
