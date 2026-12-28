#!/usr/bin/env python3
"""4. posms: darba lapas vārdu tulkojumiem vienā izejas valodā.
python3 lang_sheet.py <l> <mape> <daļu skaits>  → <mape>/v-NN.txt (visi kursa vārdi, viena rinda vārdam)
Vajag: $W/glosses.tsv (dump_glosses.js no zara papildinajums-vardi), $W/bib/EN/tulkojumi.sqlite (Biblioteka/EN), LV: $W/delv.json (vārdnīca-de-lv RAW).
Valodām, kas nav LV: rāda arī angļu nozīmes norādi (lang/nozimes-en.tsv) un LV gala glosu (lang/lv/vardi.tsv)."""
import csv,glob,os,sys,json,re,sqlite3,collections
E=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'); W=os.environ.get('W','/home/claude/w')
rd=lambda p:list(csv.DictReader(open(p,encoding='utf-8'),delimiter='\t',quoting=3))
def words():
    R=[]
    for l in('a1','a2','b1','b2','c1','c2'):
        for p in sorted(glob.glob(f'{E}/work/out/en-{l}*.tsv')): R+=rd(p)
    return R
def full(r):
    es=r['en'].split(' • '); a=[x.strip() for x in r['en_article'].split('•')]
    return ' • '.join((x+' '+y).strip() for x,y in zip(a,es)) if len(a)==len(es) else r['en']
WK={'gr':['el'],'nb':['nb','no'],'nn':['nn','no'],'hr':['sh'],'sr':['sh'],'bs':['sh']}
def main():
    l,out,n=sys.argv[1],sys.argv[2],int(sys.argv[3]); os.makedirs(out,exist_ok=True)
    G={r['id']:r for r in rd(f'{W}/glosses.tsv')}; R=words(); col='de_gl' if l=='de' else l
    K=[r for r in R if r['rule'] not in('DUP','R3-SKIP')]
    US={r['id']:r['us'] for r in rd(f'{E}/variants/us/vardi.tsv') if r['veids']!='R'}
    D=collections.defaultdict(list)
    for r in R:
        if r['rule']=='DUP':
            for w in r['en'].split(' • '): D[w].append(r)
    H=collections.defaultdict(list)
    for r in K:
        for w in r['en'].split(' • '): H[w].append(r)
    c=sqlite3.connect(f'{W}/bib/EN/tulkojumi.sqlite'); T=collections.defaultdict(list)
    for v,x,g in c.execute('select v,t,nozime from no_es where val in (%s)'%','.join('?'*len(WK.get(l,[l]))),WK.get(l,[l])):
        T[v.lower()].append((x.replace('\u0301',''),(g or '')[:28]))
    DL=collections.defaultdict(list)
    if l=='lv':
        for x in json.load(open(f'{W}/delv.json')): DL[re.sub(r'[^\wäöüß]','',x[1].lower())].append(x[3])
    LV=S=LF={}
    if l!='lv':
        LV={r['id']:r['glosa'] for r in rd(f'{E}/lang/lv/vardi.tsv')}; S={r['id']:r['nozime'] for r in rd(f'{E}/lang/nozimes-en.tsv')}; LF={r['id']:r for r in rd(f'{E}/lang/lv/labojumi.tsv')}
    L=[]
    for r in K:
        i=r['id']; g=G[i]
        if l!='lv':
            m=LF.get(i); f=[i,full(r)+(f' (US {US[i]})' if i in US else ''),r['pos']]
            if l!='de' and (i in S or m): f.append(g['de_gl'])
            f.append('TAGAD: '+g[col])
            if i in S: f.append('NOZĪME: '+S[i])
            f.append(('LV: '+LV[i]) if not m else f"LV MAINĪTS ({m['kods']}): {G[i]['lv']} → {LV[i]}")
            h=[f"{x['id']} {G[x['id']][col]}" for w in r['en'].split(' • ') for x in H[w] if x['id']!=i]
            if h: f.append('CITUR: '+'; '.join(dict.fromkeys(h)))
            if m and m['kods'] in 'APR':
                d=[G[x['id']][col] for w in r['en'].split(' • ') for x in D[w]]
                if d: f.append('DUBL: '+'; '.join(dict.fromkeys(d)))
            if i in S or m:
                t=[f'{x} ({g2})' for w in r['en'].split(' • ') for x,g2 in T.get(w.lower(),[])]
                if t: f.append('W: '+'; '.join(dict.fromkeys(t))[:100])
            L.append('|'.join(f)); continue
        f=[i,full(r)+(f' (US {US[i]})' if i in US else ''),r['pos'],g['de_gl'],'TAGAD: '+g[col]]
        if i in S: f.append('NOZĪME: '+S[i])
        if l not in('lv','de'):
            f.append('LV: '+LV[i])
        if l=='de': f.append('LV: '+LV[i])
        if r['note'] and l=='lv': f.append('P: '+r['note'][:70])
        h=[f"{x['id']} {x['de']}"+(f" {G[x['id']]['lv']}" if l=='lv' else '') for w in r['en'].split(' • ') for x in H[w] if x['id']!=i]
        if h: f.append('CITUR: '+'; '.join(dict.fromkeys(h)))
        d=[f"{x['de']} = {G[x['id']][col]}" for w in r['en'].split(' • ') for x in D[w]]
        if d and len(H[r['en'].split(' • ')[0]])==1: f.append('DUBL: '+'; '.join(dict.fromkeys(d)))
        if l=='lv':
            v=DL.get(re.sub(r'[^\wäöüß]','',r['de'].lower()))
            if v: f.append('DE-LV: '+' / '.join(v)[:110])
        t=[f'{x} ({g2})' for w in r['en'].split(' • ') for x,g2 in T.get(w.lower(),[])]
        if t: f.append('W: '+'; '.join(dict.fromkeys(t))[:130])
        L.append('|'.join(f))
    s=-(-len(L)//n)
    for k in range(n): open(f'{out}/v-{k+1:02d}.txt','w',encoding='utf-8').write('\n'.join(L[k*s:(k+1)*s])+'\n')
    print(l,len(L),'rindas',sum(map(len,L))//1024,'KB,',n,'daļas')
if __name__=='__main__': main()
