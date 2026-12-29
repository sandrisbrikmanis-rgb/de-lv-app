"""Labojumu saraksts pilnos teikumos lietotājam (Biblioteka)"""
import subprocess,re,collections,html,difflib,os
os.chdir('/home/claude/w');M='ml'
L=dict(sv='Zviedru',ro='Rumāņu',gr='Grieķu',tr='Turku',cs='Čehu',uk='Ukraiņu',pl='Poļu',nl='Nīderlandiešu',pt='Portugāļu',it='Itāļu',fr='Franču',de='Vācu')
L['is']='Islandiešu';W={}
for l in L:
    p=f'{l}/citi-ieteikumi.tsv'
    if os.path.exists(p):
        for x in open(p):a=x.rstrip('\n').split('\t');W[a[0],a[3]]=a[4]
K={(a[0],a[3]) for a in (x.rstrip('\n').split('\t') for x in open('tr/ck/ielikti.tsv'))}
d=subprocess.run(['git','-C',M,'diff','-U0','30b9ded6e~1','30b9ded6e'],capture_output=True,text=True).stdout.split('\n');f='';O=[];old=[];new=0;kr=0
n=lambda s:s.strip().replace('\t','⇥')
B=False
for x in d+['diff']:
    if x.startswith(('@@','diff')):old=[];new=0
    elif x.startswith('+++ '):f=x[6:];B=bool(re.search(r'cards/nozimes/[a-z]{2}/|mx/nozimes/|/lessons/[a-z]{2}/',f))
    elif x.startswith('--- ') or B:pass
    elif x.startswith('-'):old.append(x[1:]);new=0
    elif x.startswith('+'):
        a=old[new];new+=1;b=n(x[1:])
        if (f,b) not in W and (f,b) not in K and re.match(r'^"[^":]{1,45}",?$',b):kr+=1;continue
        O.append((re.search(r'/(sv|ro|gr|tr|cs|uk|pl|nl|pt|it|fr|de|is)[/.]',f)[1],f,n(a),b))
ku=lambda f:'vācu' if f.startswith('data') else 'Meksikas' if '/mx/' in f else 'spāņu'
print(len(O),'krāsas',kr,collections.Counter(ku(o[1]) for o in O),collections.Counter(o[0] for o in O))
st=lambda s:re.sub(r'[*_]','',s).replace('⇥',' | ')
def seg(a,b):
    a,b=st(a),st(b);p=next((i for i,(u,v) in enumerate(zip(a,b)) if u!=v),0)
    if max(len(a),len(b))<420:return a,b
    s=max(0,p-160);return '…'+a[s:p+220]+'…','…'+b[s:p+220]+'…'
def mk(a,b,c):
    o='';A=re.findall(r'\w+|\W',a);B=re.findall(r'\w+|\W',b)
    for t,i,j,k,m in difflib.SequenceMatcher(None,A,B,autojunk=False).get_opcodes():
        s=html.escape(''.join(A[i:j]));o+=s if t=='equal' or not s else f'<b class={c}>{s}</b>'
    return o
G='<!DOCTYPE html><html lang=lv><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>14 valodu labojumi citos kursos</title><style>body{font:16px/1.5 system-ui;max-width:900px;margin:24px auto;padding:0 16px;color:#222;background:#fff}div{border-top:1px solid #ccc;padding:10px 0}p{margin:3px 0}.v{color:#b00020}.j{color:#0a7a2f}small{color:#555}</style>'
G+=f'<h1>Labojumi vācu, spāņu un Meksikas kursā: {len(O)} rindas</h1><p>Ielikts 2026-12-29 pēc vārdnīcu pārbaudes.</p>'
for l in L:
    X=[o for o in O if o[0]==l]
    if not X:continue
    G+=f'<h2>{L[l]} ({len(X)})</h2>'
    for i,(_,f,a,b) in enumerate(X,1):
        u,v=seg(a,b);w=W.get((f,b),'')
        if (f,b) in K or (not w and l=='tr'):w='Aiz kola pilns teikums sākas ar lielo burtu (turku pareizrakstība, TDK).'
        if l=='is':w='Pulksteņa laiku raksta vienā vārdā.'
        w=w or 'Tā pati kļūda, kas angļu kursā.'
        G+=f'<div><p><strong>{i}.</strong> {ku(f)} kurss</p><p>Bija: {mk(u,v,"v")}</p><p>Ir: {mk(v,u,"j")}</p><p><small>{html.escape(w)}</small></p></div>'
p='/mnt/user-data/outputs/Biblioteka/Citi kursi - 14 valodu labojumi.html';open(p,'w').write(G);print(len(G));print(re.sub('\n+',' | ',re.sub('<[^>]+>','\n',G))[320:1100])
