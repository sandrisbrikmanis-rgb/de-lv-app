"""iev.py show <l> [p] | iev.py apply <l> <p> [-nr,nr noraidīt] ; labojumi: lab/<l>.tsv nr⇥teksts (mans formulējums)"""
import sys,os,re,json
W='/home/claude/w/mxt/'; m,l=sys.argv[1:3]; D='/home/claude/sv/courses/es/variants/mx/nozimes-darbs/'
def R(p): 
    f=f'{W}rev/{l}-{p}.tsv'; return [x.rstrip('\n').split('\t') for x in open(f)] if os.path.exists(f) else []
if m=='show':
    for p in sys.argv[3:] or '12':
        for r in R(p):
            if len(r)>=4: print(f"[{r[-1]}] {r[0]}\n  T: {r[1]}\n  I: {r[2]}\n  ({r[3]})")
            elif r!=['']: print('!!',r)
else:
    p=sys.argv[3]; no=set((sys.argv[4] if len(sys.argv)>4 else '').strip('-').split(','))
    f=f'{W}out/{l}-{p}.txt'; o=dict(x.rstrip('\n').split('\t') for x in open(f) if x.strip())
    lf=f'{W}lab/{l}.tsv'; LB=dict(x.rstrip('\n').split('\t') for x in open(lf)) if os.path.exists(lf) else {}
    V={};vf=f'{W}virs/{l}.json'
    if os.path.exists(vf): V=json.load(open(vf))
    n=0; log=[]
    for r in R(p):
        if len(r)<4: continue
        a,_,new=r[:3]; ok=a not in no
        log.append('\t'.join(r+['PIEŅEMTS' if ok else 'NORAIDĪTS']))
        if not ok: continue
        if a.startswith('V:'): V[a[2:].strip()]=new; n+=1; continue
        if a not in o: print('nav nr',a); continue
        if o[a].strip()!=r[1].strip(): print('teksts nesakrīt',a,'|',o[a],'|',r[1])
        o[a]=new.strip(); n+=1
    for a,t in LB.items():
        if a in o: o[a]=t
        elif a.startswith('V:'): V[a[2:]]=t
    open(f,'w').write('\n'.join(f'{a}\t{t}' for a,t in o.items())+'\n'); os.makedirs(W+'virs',exist_ok=True); json.dump(V,open(vf,'w'),ensure_ascii=False)
    os.makedirs(f'{D}tulk/{l}',exist_ok=True); open(f'{D}tulk/{l}/parbaude-{p}.tsv','w').write('\n'.join(log)+'\n')
    os.system(f'cp {f} {D}tulk/{l}/{p}.txt; cp {vf} {D}tulk/{l}/virsraksti.json; cd {D}/../../..; python3 tools/mx_nozimes.py check {l} {p} | tail -n 12')
    print('ieviesti',n)
