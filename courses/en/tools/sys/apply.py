"""python3 apply.py <l> — ieliek pārbaudītāju atradumus; izņēmumi /home/claude/w/kt/<l>/izn.json {"fails|vārds|esošā rinda (sākums)": "jaunā rinda" vai null = noraidīts}"""
import sys,re,os,json,glob
l=sys.argv[1];R=f'/home/claude/w/kt/{l}/';T=f'/home/claude/de-lv-app/courses/en/cards/tulk/{l}/';J=f'/home/claude/de-lv-app/courses/en/cards/tulk/parbaude/{l}/'
X=json.load(open(R+'izn.json')) if os.path.exists(R+'izn.json') else {};os.makedirs(J,exist_ok=True);n={'A':0,'B':0,'pieņemts':0,'ar citu tekstu':0,'noraidīts':0};used=set()
for p in sorted(glob.glob(R+'rev/*.tsv')):
    f=os.path.basename(p)[:-4];t=open(T+f+'.txt').read();out=['vards\tveids\tbija\tieteikts\tiemesls\tlemums']
    for ln in open(p):
        x=ln.rstrip('\n').split('\t')
        if len(x)<4:
            if ln.strip():print('? ',f,ln[:100])
            continue
        x+=['']*(5-len(x));w,k,a,b,why=x[:5];n[k]+=1;key=[q for q in X if q.split('|')[0]==f and q.split('|')[1]==w and a.startswith(q.split('|',2)[2])];d='pieņemts'
        if key:
            used.add(key[0]);b=X[key[0]];d='ar citu tekstu: '+b if b else 'noraidīts'
        n[d.split(':')[0]]+=1;out.append('\t'.join([w,k,a,x[3],why,d]))
        if not b:continue
        m=re.search(r'(?m)^@ '+re.escape(w)+r' \| ',t)
        if not m:print('kartītes nav',f,w);continue
        e=t.find('\n@ ',m.end());e=len(t) if e<0 else e+1;c=t[m.start():e]
        if c.count(a+'\n')!=1:print('rinda nav',f,w,a[:80]);continue
        t=t[:m.start()]+c.replace(a+'\n',b+'\n')+t[e:]
    open(T+f+'.txt','w').write(t);open(J+f+'.tsv','w').write('\n'.join(out)+'\n')
print(n,'neizmantoti izņēmumi',set(X)-used)
