"""galai.py show <l> | apply <l> [noraidīt: 'es:lauks;…'] ; gala/<l>-mans.tsv: manas aizstāšanas (id|es, lauks, teksts)"""
import sys,os,subprocess
W='/home/claude/w/mxt/'; m,l=sys.argv[1:3]; D='/home/claude/sv/courses/es/variants/mx/nozimes-darbs/tulk/'+l+'/'
R=[x.rstrip('\n').split('\t') for x in open(f'{W}gala/{l}-lab.tsv',encoding='utf-8') if x.strip()]
if m=='show':
    for r in R:
        r+=['']*(6-len(r)); print(f"[{r[5]}] {r[0]} {r[1]}\n  B: {r[3]}\n  I: {r[2]}\n  ({r[4]})")
else:
    no=set((sys.argv[3] if len(sys.argv)>3 else '').split(';')); o=[];log=[]
    mf=f'{W}gala/{l}-mans.tsv'; MM=[x.rstrip('\n').split('\t')[:3] for x in open(mf,encoding='utf-8') if x.strip()] if os.path.exists(mf) else []
    mk={(a,b) for a,b,_ in MM}
    for r in R:
        ok=f"{r[0].split('|')[1]}:{r[1]}" not in no; k=(r[0],r[1])
        log.append('\t'.join(r+['PIEŅEMTS' if ok and k not in mk else 'MANS' if k in mk else 'NORAIDĪTS']))
        if ok and k not in mk: o.append('\t'.join([r[0],r[1],r[2].strip()]))
    o+=['\t'.join(x) for x in MM]
    open(D+'gala.tsv','w',encoding='utf-8').write('\n'.join(o)+'\n'); open(D+'gala-zurnals.tsv','w',encoding='utf-8').write('\n'.join(log)+'\n')
    print(l,'gala labojumi',len(o),'no',len(R)); subprocess.run(['python3','/home/claude/sv/courses/es/tools/mx_nozimes_buve.py','parb',l])
