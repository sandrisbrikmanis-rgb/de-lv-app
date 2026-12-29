"""TR: aiz kola pilns teikums ar mazo burtu vācu, spāņu un Meksikas kursā (avota faili zarā w/ml). → tr/ck/<n>.txt lasīšanai, tr/ck/visi.json"""
import re,glob,json,os,collections
B='/home/claude/w/ml/';E=B+'courses/es/'
F=sorted(glob.glob(E+'cards/nozimes/tulk/tr/*.txt'))+sorted(glob.glob(E+'cards/tr/*.json'))+glob.glob(E+'lang/tr/*.tsv')+[E+'lessons/i18n/tr.json',E+'variants/mx/teksti/tr.json']+sorted(glob.glob(E+'variants/mx/nozimes-darbs/tulk/tr/*.txt'))+[E+'variants/mx/nozimes-darbs/kopeji.tsv']+sorted(glob.glob(B+'data/tr/*.js'))
TR=re.compile('[ığşçöüİâ]|\\b(ve|bir|bu|ile|için|değil|da|de|ne|var|yok)\\b');O=[];C=collections.Counter()
for f in F:
    if not os.path.exists(f) or 'labojumi' in f:continue
    for i,s in enumerate(open(f,encoding='utf-8',newline='').read().split('\n'),1):
        if 'kopeji' in f and not s.startswith('tr\t'):continue
        for m in re.finditer(r'(?<=[^\s"\\]): (?=(.+))',s):
            r=re.split(r'(?<=[.!?;]) |(?<!\\)"|\\n|\t|<|•| = | – ',m[1])[0]
            k=re.sub(r'^(<[^>]+>|[_«»(“”„\'‘’]+)+','',r)
            if not k[:1].islower() or k[0]=='*':continue
            if len(re.findall(r"[^\W\d_]+",k))<2:continue
            if not re.match('[a-zçğıiöşüâîû]',k):continue
            O.append([f[len(B):],i,m.end(),s[max(0,m.start()-70):m.end()].lstrip()+'¦'+r[:220]]);C[f[len(B):].split('/')[0]+('/mx' if '/mx/' in f else '')+'/'+os.path.basename(f)[:4]]+=1
os.makedirs('/home/claude/w/tr/ck',exist_ok=True);json.dump(O,open('/home/claude/w/tr/ck/visi.json','w'),ensure_ascii=False)
U=collections.OrderedDict()
for n,o in enumerate(O):U.setdefault(re.sub('[*_]','',o[3]),[]).append(n)
L=[f'{j}\t{t}' for j,t in enumerate(U)];json.dump(list(U.values()),open('/home/claude/w/tr/ck/grupas.json','w'))
N=230
for p in glob.glob('/home/claude/w/tr/ck/*.txt'):os.remove(p)
for a in range(0,len(L),N):open(f'/home/claude/w/tr/ck/{a//N+1:02d}.txt','w').write('\n'.join(L[a:a+N])+'\n')
print(len(O),'unikāli',len(L),dict(C.most_common(60)))
