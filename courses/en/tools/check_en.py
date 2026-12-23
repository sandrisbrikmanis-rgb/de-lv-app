#!/usr/bin/env python3
"""Pārbauda work/out/en-*.tsv un variants/us/vardi.tsv. Vajag: spylls; Hunspell en_GB un en_US mapē $EN_HUNSPELL; VarCon $EN_VARCON.
KĻŪDA = jāizlabo; PĀRSKATĪT = jāizskata."""
import os,re,glob,collections,sys
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
from spylls.hunspell import Dictionary
H=os.environ.get('EN_HUNSPELL','/home/claude/w/hs'); gb=Dictionary.from_files(H+'/en_GB'); us=Dictionary.from_files(H+'/en_US')
POS={'n','v','adj','adv','pron','prep','conj','num','art','det','int','ex'}
RULES={'','R1','R2-SYN','R2-DUP','HOM','DUP','R3-EXPR','R3-SKIP'}; CARDS={'','PAIR','FALSE','FORM','USAGE'}
E=[];W=[]
toks=lambda s:re.findall(r"[A-Za-zÀ-ÿ]+(?:['’-][A-Za-zÀ-ÿ]+)*",s)
def known(d,t): return d.lookup(t) or all(d.lookup(x) for x in t.split('-')) 
# VarCon: britu -> amerikāņu rakstība (tikai, ja britu forma nav pieļauta ASV)
vc={}
for l in open(os.environ.get('EN_VARCON','/home/claude/w/varcon.txt'),encoding='latin-1'):
    if l.startswith('#') or ':' not in l: continue
    l=l.split('|')[0]; A=set();B=set();Aall=set()
    for f in l.split(' / '):
        if ':' not in f: continue
        tags,w=f.split(':',1); w=w.strip()
        for t in tags.split():
            if t=='A':A.add(w)
            if t[0]=='A':Aall.add(w)
            if t=='B':B.add(w)
    for w in B-A:
        if A: vc[w]=min(A)
rows={}
def rd(f): 
    L=[l.rstrip('\n').split('\t') for l in open(f,encoding='utf-8')]; return L[0],L[1:]
PART=os.environ.get('EN_PART')
for f in sorted(glob.glob(R+f'/work/out/en-{PART or "*"}.tsv')):
    h,rs=rd(f); _,ins=rd(f.replace('/out/','/in/'))
    if [r[0] for r in rs]!=[r[0] for r in ins]: E.append(f+': id secība')
    for r in rs:
        if len(r)!=len(h): E.append(f'{r[0]} kolonnas');continue
        rows[r[0]]=dict(zip(h,r))
U={}
if PART or os.path.exists(R+'/variants/us/vardi.tsv'):
    if PART:
        h=['id','us','veids','avots','en'];p=f'{R}/work/dec/us-{PART}.txt';rs=[]
        for l in (open(p,encoding='utf-8') if os.path.exists(p) else []):
            x=l.rstrip('\n').split('|',3)
            if l.strip(): rs.append(x+['']*(4-len(x))+[rows.get(x[0],{}).get('en','')])
    else: h,rs=rd(R+'/variants/us/vardi.tsv')
    for r in rs:
        d=dict(zip(h,r)); U[d['id']]=d
        if d['id'] not in rows: E.append('US bez pamata '+d['id']);continue
        if rows[d['id']]['en']!=d['en']: E.append('US: pamats mainījies '+d['id'])
        if d['en']==d['us']: E.append('US = GB '+d['id'])
        if d['veids'] not in 'MPR' or not d['avots']: E.append('US veids/avots '+d['id'])
        for t in toks(d['us']):
            if not known(us,t): W.append(f"US Hunspell: {d['id']} {d['us']} ({t})")
            if t in vc: E.append(f"US slānī britu rakstība {d['id']} {t}")
by=collections.defaultdict(list)
for i,r in rows.items():
    k=f"{i} {r['de']} = {r['en']}"
    if r['pos'] not in POS: E.append('pos '+k+' '+r['pos'])
    if r['rule'] not in RULES: E.append('rule '+k+' '+r['rule'])
    if r['card'] not in CARDS: E.append('card '+k)
    if r['rule']=='R3-SKIP':
        if r['en'] or not r['note']: E.append('SKIP '+k)
        continue
    ws=r['en'].split(' • ')
    if not r['en'] or len(ws)>2: E.append('vārdu skaits '+k)
    if re.search(r"[^A-Za-zÀ-ÿ0-9 •,.'-]",r['en']): E.append('zīmes '+k)
    if any(re.match(r'(to|the|a|an) ',w) for w in ws) and r['pos'] in('n','v'): E.append('artikuls/to '+k)
    for t in toks(r['en']+' '+r['en_plural']):
        if not known(gb,t): W.append(f'GB Hunspell: {k} ({t})')
        if t in vc and t!='analyses' and i not in U and r['rule']!='DUP': E.append(f'trūkst US rakstības: {k} ({t} → {vc[t]})')
    if any(len(w.split())>4 for w in ws): W.append('garš '+k)
    if r['rule']!='DUP':
        for w in ws: by[(w,r['pos'])].append((i,r))
    elif not r['note']: E.append('DUP bez norādes '+k)
if not PART:
    for i,r in rows.items():
        if r['rule']=='DUP':
            for q in re.findall(r'[abc][12]:\d+',r['note'])[:1] or ['?']:
                if q not in rows or rows[q]['rule'] in('DUP','R3-SKIP'): E.append(f'DUP norāda uz izlaistu: {i} → {q}')
for w,v in by.items():
    if len(v)>1 and any(r['rule']!='HOM' for _,r in v): (W if sum(' • ' not in r['en'] for _,r in v if r['rule']!='HOM')<2 else E).append(f"dublikāts bez HOM/DUP: {w[0]} ← "+', '.join(f"{i} {r['de']} [{r['rule']}]" for i,r in v))
live=[r for r in rows.values() if r['rule'] not in('DUP','R3-SKIP')]
print('rindas',len(rows),'kursā paliek',len(live),dict(collections.Counter(r['rule'] for r in rows.values())),dict(collections.Counter(r['card'] for r in live)),'US',len(U))
print('KĻŪDAS',len(E));print('\n'.join(E));print('PĀRSKATĪT',len(W));print('\n'.join(W)); sys.exit(bool(E))
