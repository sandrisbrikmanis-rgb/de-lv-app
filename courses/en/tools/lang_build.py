#!/usr/bin/env python3
"""4. posms: uzbūvē un pārbauda vienu izejas valodu.
python3 lang_build.py <l>
Ievade: vācu kursa glosas ($W/glosses.tsv, $W/sentences-glosses.tsv) + lang/<l>/labojumi.tsv (id, glosa, kods, iemesls),
 teikumi-labojumi.tsv (idx, teikums, iemesls), verbi.tsv (id … participle), lang/<l>/us.tsv (id|idx, glosa/teikums: tikai, ja ASV nozīme citāda).
Izvade: lang/<l>/vardi.tsv, teikumi.tsv, verbi.json. KĻŪDA = jāizlabo."""
import os,sys,re,json,collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lang_sheet import words,full,rd,E,W
l=sys.argv[1]; D=f'{E}/lang/{l}'; os.makedirs(D,exist_ok=True); err=[]
opt=lambda f:rd(f'{D}/{f}') if os.path.exists(f'{D}/{f}') else []
G={r['id']:r for r in rd(f'{W}/glosses.tsv')}; col='de_gl' if l=='de' else l
fix={}
for r in opt('labojumi.tsv'):
    if r['id'] in fix: err.append('labojums divreiz: '+r['id'])
    fix[r['id']]=r
K=[r for r in words() if r['rule'] not in('DUP','R3-SKIP')]; o=[]; st=collections.Counter(); see=collections.defaultdict(list)
for r in K:
    f=fix.get(r['id']); g=(f['glosa'] if f else G[r['id']][col]).strip(); s='LAB' if f else 'DE'; st[s]+=1
    if not g: err.append(f"{r['id']} tukšs")
    p=g.split(' • ')
    if len(p)>(4 if l in('bg','mk','bs','hr','sr','sk','sl','cs','pl','ru','uk') else 3) and f: err.append(f"{r['id']} vairāk par 3: {g}")
    if re.search(r'  |;|•(?! )|(?<! )•',g) and f: err.append(f"{r['id']} formāts: {g}")
    if len(set(x.lower() for x in p))<len(p): err.append(f"{r['id']} atkārtojas: {g}")
    if l not in('de',) and g.lower()==r['de'].lower()and False: err.append(r['id'])
    see[(r['en'],g.lower())].append(r['id']); o.append([r['id'],r['id'][:2].upper(),r['de'],full(r),g,s])
for (en,g),i in see.items():
    if len(i)>1: print('PĀRSKATĪT vienāds angļu vārds un glosa:',en,g,i)
x=set(fix)-{r['id'] for r in K}
if x: err.append('labojumi bez vārda: '+str(sorted(x)))
open(f'{D}/vardi.tsv','w',encoding='utf-8').write('id\tlevel\tde\ten\tglosa\tavots\n'+''.join('\t'.join(q)+'\n' for q in o))
S={r['idx']:r for r in rd(f'{W}/sentences-glosses.tsv')}; sf={r['idx']:r for r in opt('teikumi-labojumi.tsv')}; so=[]
for r in rd(f'{E}/sentences/sentences-en.tsv'):
    assert S[r['idx']]['de']==r['de']
    t=sf[r['idx']]['teikums'] if r['idx'] in sf else S[r['idx']]['de' if l=='de' else l]
    if not t.strip(): err.append('teikums tukšs '+r['idx'])
    so.append([r['idx'],r['en'],t,'LAB' if r['idx'] in sf else 'DE'])
open(f'{D}/teikumi.tsv','w',encoding='utf-8').write('idx\ten\tteikums\tavots\n'+''.join('\t'.join(q)+'\n' for q in so))
F=['infinitive','present','continuous','past','perfect','future','participle']; V=rd(f'{E}/verbs/verbs-en.tsv'); T=opt('verbi.tsv'); vo=[]
if T:
    if [r['id']+r['infinitive'] for r in V] and [r['id'] for r in V]!=[r['id'] for r in T]: err.append('verbi: secība nesakrīt')
    else:
        for v,t in zip(V,T):
            e={}
            for k in F:
                a,b=v[k],(t[k] or '').strip()
                if bool(a)!=bool(b): err.append(f"verbi {v['id']} {v['infinitive']} {k}: tukšs/lieks")
                if k=='present' and (' · ' in a)!=(' · ' in b): err.append(f"verbi {v['id']} {v['infinitive']}: personu skaits")
                e[k]={'en':a,l:b}
            vo.append({'id':v['id'],**e})
        json.dump(vo,open(f'{D}/verbi.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
else: print('verbi.tsv vēl nav')
for e in err: print('KĻŪDA',e)
print(f'{l}: {len(o)} vārdi {dict(st)}, {len(so)} teikumi ({len(sf)} laboti), {len(vo)} darbības vārdi; kļūdas {len(err)}')
