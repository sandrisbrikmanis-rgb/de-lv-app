"""python3 tools/build_us_cards.py k-01 … — pielieto variants/us/cards/labojumi (ASV) un gb-labojumi (GB) pamatkartītēm un pārbauda.
Rinda: vārds⇥esošā rinda⇥jaunā rinda⇥iemesls; vai vārds⇥NAV⇥-⇥iemesls (variantā paliek viena nozīme)."""
import re,sys,os,glob,json,subprocess
from spylls.hunspell import Dictionary as D
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..')
def dic(n):return D.from_files(glob.glob(f'/home/claude/w/hs/**/{n}.dic',recursive=True)[0][:-4])
d={'us':dic('en_US'),'gb':dic('en_GB')};OK=set('seize seized Seize seizes Wi Fi th nd rd ie ing ful im ou un ment ly ent proDUCE PROduce SURvey surVEY'.split());E=0
def err(*a):
    global E;E+=1;print('E',*a)
for b in sys.argv[1:]:
    # papildus = kartītes vārdiem, kas ir tikai ASV kursā
    src=re.split(r'(?m)^(?=@ )',open('variants/us/cards/papildus.txt' if b=='papildus' else f'cards/txt/{b}.txt').read())[1:]
    for v,dd in(('us','labojumi'),)if b=='papildus' else(('us','labojumi'),('gb','gb-labojumi')):
        p=f'variants/us/cards/{dd}/{b}.tsv';R={}
        for i,l in enumerate(open(p) if os.path.exists(p) else [],1):
            x=l.rstrip('\n').split('\t')
            if len(x)!=4:err(p,i,'vajag 4 laukus');continue
            R.setdefault(x[0],[]).append(x[1:])
        out=[];nav=[];ch=0;names=[re.match(r'@ (.+?) \| ',c)[1] for c in src]
        for w in R:
            if w not in names:err(v,w,'nav šajā partijā')
        for w,c in zip(names,src):
            r=R.get(w,[])
            if any(x[0]=='NAV' for x in r):nav.append(w);continue
            for old,new,_ in r:
                if c.count(old+'\n')!=1:err(v,w,'rinda nav atrasta burtiski:',old[:80])
                elif old==new:err(v,w,'nemainīta rinda',old[:60])
                elif old[:1]!=new[:1]:err(v,w,'cits rindas veids',new[:60])
                c=c.replace(old+'\n',new+'\n')
            ch+=bool(r);h=c.split('\n')[0]
            if '(GB)' in h or '(ASV)' in h:err(v,w,'virsrakstā palika (GB)/(ASV)')
            if ' • ' not in h.split(' | ')[3]:err(v,w,'tikai viena nozīme — vajag NAV')
            for l in c.split('\n'):
                en=''
                if l[:2]=='E ':en=l[2:].split(' = ')[0]
                elif l[:2]=='C ':q=l[2:].split(' = ');en=q[2].split(' – ')[0]
                for t in re.findall(r"[A-Za-z]+(?:'[a-z]+)?",en.replace('*','')):
                    if not d[v].lookup(t) and t not in OK and (d['gb'].lookup(t) or d['us'].lookup(t)):err(v,w,'rakstība',t)
            out.append(c)
        o=f'variants/us/cards/build/{v}';os.makedirs(o,exist_ok=True);open(f'{o}/{b}.txt','w').write(''.join(out))
        r=subprocess.run([sys.executable,'tools/build_cards.py',f'{o}/{b}.txt',f'{o}/{b}.json'],capture_output=True,text=True)
        if r.returncode:err(v,b,r.stderr[-400:])
        print(b,v,'kartītes',len(out),'mainītas',ch,'NAV',nav,r.stdout.replace('\n',' ')[:600])

# 1) angļu vārds iezadzies latviešu tekstā; 2) ASV rāda tikai kartītes, kuru vārds ASV kursā ir
import collections
EN=set('movie elevator apartment vacation store truck trash highway sidewalk candy soccer'.split())
for v in('us','gb'):
    for f in glob.glob(f'variants/us/cards/build/{v}/*.txt'):
        for l in open(f):
            t=re.sub(r'„[^”]*”',' ',re.sub(r'\*[^*]+\*',' ',l))
            if t[:2]=='E ':t=t.split(' = ',1)[1]
            elif t[:2]=='C ':q=t.split(' = ');t=q[1]+' '+q[2].split(' – ')[1]
            elif t[:1]=='@':continue
            for w in re.findall(r'[^\W\d_]+',t):
                if any(w.lower().startswith(e) for e in EN):err(v,f[-8:],'angļu vārds latviešu tekstā',w)
US={l.split('\t')[0]:l.split('\t')[2] for l in list(open('variants/us/vardi.tsv'))[1:]};place={'us':collections.defaultdict(list),'gb':collections.defaultdict(list)}
for f in sorted(glob.glob('work/out/en-*.tsv')):
    for l in list(open(f))[1:]:
        x=l.split('\t')
        if x[7] in('DUP','R3-SKIP'):continue
        for w in x[2].split(' • '):place['gb'][w].append(x[0])
        for w in US.get(x[0],x[2]).split(' • '):place['us'][w].append(x[0])
for v in('gb','us'):
    C=[c for f in sorted(glob.glob(f'variants/us/cards/build/{v}/*.json')) if os.path.basename(f)[0] in'kp' for c in json.load(open(f))]
    # vārdu saraksta „the executive” (b2:734) = kartīte „executive”: ja vārds atšķiras tikai ar artikulu, saskaņo pēc kartītes id
    for c in C:
        if c['en'] not in place[v]:
            t=[w for a in('the ','a ','an ') for w in [a+c['en']] if c['id'] in place[v].get(w,[])]
            if t:place[v][c['en']]=list(place[v][t[0]])
    ok=[c for c in C if c['en'] in place[v]];no=[c['en'] for c in C if c['en'] not in place[v]]
    for c in ok:c['ids']=[c['id']] if sum(x['en']==c['en'] for x in ok)>1 else place[v][c['en']]
    json.dump(ok,open(f'variants/us/cards/build/kartites-{v}.json','w'),ensure_ascii=False,indent=0)
    n=[c['en'] for c in ok];d=[w for w in set(n) if n.count(w)>1]
    print(v,'gala kartītes',len(ok),'vārda nav kursā',no,'dubultas',d)
print('KĻŪDAS',E)
