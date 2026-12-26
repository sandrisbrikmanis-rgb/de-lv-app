from slan import *
import saraksti_sl as Z,stils;Z.subidx()
H=set(json.load(open(D+'heads.json')));o=[]
enw=set()
for p in glob.glob(sltok.R+'cards/tulk/src/*.txt'):
    for s in open(p):enw|={x.lower() for x in re.findall(r"[A-Za-z']+",' '.join(re.findall(r'\*([^*]+)\*',s))+' '+(s[2:].split(' = ')[0] if s[:1] in 'EC' else '')+(s[2:].split(' | ')[0] if s[:1]=='@' else ''))}
REAL=set(open(D+'q4sp.txt').read().split('\n'))
for l,(k,f) in sorted(LEM.items()):
    if ent(l) or l.lower() in Z.SUB or ent(l.lower(),'134') or k in('abbreviation','residual'):continue
    if l[:1].isupper() and l.lower() not in REAL and not (FQ.get(l.lower(),0)>30 and re.search('[a-zčšž]{5}',l) and l.lower() not in enw):continue
    if l in enw and not re.search('[čšž]',l):continue
    v=sum(f.values(),[]);st='/'.join(sorted({r[4] for x in f for r in A.get(x.lower(),[]) if r[0]==l}))
    e=ent(l);q=RES.get(l.lower()) or [];cita=','.join({lapa('133',i)[0] for i in q})
    o.append(f"{l}\t{k}\t{'virsraksts/nozīme' if l in H else 'teikumos'}\t×{len(v)}\tSloleks {st}\tcita rakstība: {cita or '-'}\tcitas Fran vārdn.: {', '.join(x[:20] for x in irs(l)[:5]) or '-'}\tViki: {'; '.join(x[1][:50] for x in KG.get(l.lower(),[])[:2])}\t{' '.join(v[:4])}\t{stils.ctx(v[0])}")
U=json.load(open(D+'UNK.json'))
for w,v in U.items():
    if w.lower() not in enw and (re.search('[čšžj]',w) or len(w)>6):o.append(f"{w}\tNAV Sloleks\t\t×{len(v)}\t\t\t{', '.join(x[:20] for x in irs(w)[:5])}\t\t{' '.join(v[:3])}\t{stils.ctx(v[0])}")
open(D+'L3-nav.txt','w').write('\n'.join(o));print('L3',len(o))
# violetie piemēros
heads={}
o=[]
for b,Q in Z.SL.items():
    en=None
    for i,s in enumerate(Q,1):
        if s[:2]=='@ ':en,_,h=s[2:].partition(' | ');HL={l for w in cw(h) for l in lem(w)}
        elif s[:2]=='E ':
            for v in re.findall('_([^_]+)_',s):
                ws=cw(v)
                if ws and not any(set(lem(w))&HL for w in ws) and not hit(en,v):o.append(f"{b}:{i}\t{en}\t{h}\tVIOLETS: {v}\t{s}")
open(D+'L2-violetie.txt','w').write('\n'.join(o));print('L2 viol',len(o))
