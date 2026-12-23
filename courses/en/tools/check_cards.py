"""python3 tools/check_cards.py k-01 [k-02 …] — būvē cards/txt/k-NN.txt → cards/lv/k-NN.json un pārbauda."""
import json,re,glob,sys,subprocess,os
from spylls.hunspell import Dictionary as D
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..')
lv=D.from_files('/home/claude/w/lvh/lv_LV');gb=D.from_files(glob.glob('/home/claude/w/hs/**/en_GB.dic',recursive=True)[0][:-4]);us=D.from_files(glob.glob('/home/claude/w/hs/**/en_US.dic',recursive=True)[0][:-4])
W=r"[^\W\d_]+(?:'[a-z]+)?"
OK=set(open('tools/check_cards_ok.txt').read().split()) if os.path.exists('tools/check_cards_ok.txt') else set()
E=0
for b in sys.argv[1:]:
    r=subprocess.run([sys.executable,'tools/build_cards.py',f'cards/txt/{b}.txt',f'cards/lv/{b}.json'],capture_output=True,text=True)
    print(b,r.stdout.strip(),r.stderr.strip()[-500:])
    if r.returncode:E+=1;continue
    C=json.load(open(f'cards/lv/{b}.json'))
    want=[l[3:].split(' | ')[0] for l in open(f'cards/darbs/{b}.txt') if l.startswith('## ')] if os.path.exists(f'cards/darbs/{b}.txt') else [c['en'] for c in C]
    got=[c['en'] for c in C]
    if want!=got:E+=1;print('E secība/skaits: trūkst',[w for w in want if w not in got],'lieki',[w for w in got if w not in want])
    seen={}
    for f in glob.glob('cards/lv/*.json'):
        if f.endswith(b+'.json'):continue
        for c in json.load(open(f)):
            for e in c['examples']:seen[e['en']]=c['en']
    for c in C:
        n=c['en'];ent=[];lvt=[]
        for e in c['examples']:
            if e['en'] in seen:print('E piemērs jau ir kartītē',seen[e['en']],'|',n,'|',e['en']);E+=1
            seen[e['en']]=n;ent.append(e['en']);lvt.append(e['lv'])
            if e['en'][-1] not in '.?!' or e['lv'][-1] not in '.?!':print('W pieturzīme',n,e)
        for x in c['comparison']:
            q=x['example'].split(' – ');ent+=[q[0],x['word']];lvt+=[' '.join(q[1:]),x['meaning']]
            if x['word'].lower()==n.lower():print('W salīdzina ar sevi',n)
        for k in('explanation','tip','important'):
            for t,a in zip(c[k],c['sectionAccents'][k]):
                for z in sorted(a.get('blue',[]),key=len,reverse=True):ent.append(z);t=t.replace(z,' ')
                lvt.append(t)
        A=c['sectionAccents'];pr=[(t,a) for k in('explanation','tip','important') for t,a in zip(c[k],A[k])]+[(e[l],a[l]) for e,a in zip(c['examples'],A['examples']) for l in('en','lv')]
        for t,a in pr:
            for z in sum(a.values(),[]):
                if not re.search(r'(?<!\w)'+re.escape(z)+r'(?!\w)',t):print('E izcēlums vārda daļai (lietotnē nekrāsosies)',n,z);E+=1
        for m in c['translation'].split(' • '):
            if not m[:1].isupper():print('W virsraksts ar mazo burtu',n,m)
        for t in ent:
            for w in re.findall(W,t.replace('’',"'")):
                if not(gb.lookup(w) or us.lookup(w)) and w not in OK:print('W angļu rakstība',n,w)
        for t in lvt:
            for w in re.findall(W,t):
                if len(w)>1 and not lv.lookup(w) and not lv.lookup(w.lower()) and w not in OK:print('W latviešu rakstība',n,w)
        for t in c['explanation']+c['tip']+c['important']+[e['lv'] for e in c['examples']]:
            if '"' in t or '“' in t and '„' not in t:print('W pēdiņas',n,t)
print('KĻŪDAS',E)
