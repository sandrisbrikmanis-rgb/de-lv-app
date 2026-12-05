import json,re,simplemma,collections
from german_nouns.lookup import Nouns
N=Nouns()
app=json.load(open('/home/claude/app_words.json'))
def norm(w):
    w=w.strip(); w=re.sub(r'^(sich|der|die|das)\s+','',w); w=re.sub(r'\s*\(.*?\)','',w)
    return w.lower()
appset=set()
for x in app:
    for part in re.split(r'[/,]',x['de']): appset.add(norm(part))
# hunspell stems
stems=set()
for l in open('de_DE.dic',encoding='utf-8',errors='ignore').read().split('\n')[1:]:
    s=l.split('/')[0].strip()
    if s: stems.add(s)
lowstems={s for s in stems if s[:1].islower()}
capstems={s for s in stems if s[:1].isupper()}
def noun_info(w):
    try: r=N[w]
    except Exception: return None
    for e in r:
        g=e.get('genus') or e.get('genus 1')
        if g and e.get('lemma')==w and not set(e.get('pos',[]))&{'Toponym','Vorname','Nachname','Eigenname'}:
            fl=e.get('flexion',{})
            pl=fl.get('nominativ plural') or fl.get('nominativ plural 1') or ''
            return {'n':'der','f':'die','m':'der'}.get(g, 'das' if g=='n' else g), pl, g
    return None
ART={'m':'der','f':'die','n':'das'}
freq=collections.Counter(); forms=collections.defaultdict(list); info={}
BAD=set('ja nein ok okay hey oh ah äh hm hmm mhm na tja ach wow uh huh yeah hallo bitte danke mr mrs miss sir lady baby'.split())
reads=[]
for line in open('de_50k.txt',encoding='utf-8'):
    w,c=line.split(); c=int(c)
    if not re.fullmatch(r'[a-zäöüß]{3,}',w) or w in BAD: continue
    cap=w[:1].upper()+w[1:]
    R={}
    lemN=simplemma.lemmatize(cap,lang='de')
    if lemN[:1].isupper():
        ni=noun_info(lemN)
        if ni and (cap in capstems or lemN in capstems): R['N']=(lemN,'lietv.',ni)
    lemO=simplemma.lemmatize(w,lang='de')
    if lemO[:1].islower() and lemO in lowstems:
        R['O']=(lemO,'verbs' if re.search(r'(e|el|er)n$',lemO) else 'cits',None)
    if 'N' in R and 'O' in R and w==R['N'][0].lower() and w!=R['O'][0]: del R['O']
    if 'N' in R and 'O' in R and w in lowstems and w==lemO and w!=R['N'][0].lower(): pass
    if R: reads.append((w,c,R))
uni=collections.Counter()
for w,c,R in reads:
    if len(R)==1:
        k=next(iter(R)); uni[(k,R[k][0])]+=c
for w,c,R in reads:
    if len(R)==1: cand=next(iter(R.values()))
    else:
        n=uni[('N',R['N'][0])]; o=uni[('O',R['O'][0])]
        cand=R['O'] if o>n else R['N']
    lem=cand[0]
    if len(lem)<3: continue
    freq[lem]+=c; forms[lem].append(w)
    if lem not in info: info[lem]=cand

VULG=set('arsch arschloch scheiße scheiß ficken fick verdammen verdammt mist hure schlampe wichser miststück bastard schwanz titte kacke pisse pissen fotze schwuchtel nutte idiot trottel'.split())
FUNC=set('wir man als zur beim zum vom ihr sie ich du er es uns euch mich dich mir dir sich ins im am aufs ans durchs fürs ums wem wen wessen'.split())
total=sum(freq.values())
ranked=[l for l,_ in freq.most_common()]
rk={l:i+1 for i,l in enumerate(ranked)}
def lvl(r): return 'A1' if r<=1000 else 'A2' if r<=2000 else 'B1' if r<=4000 else 'B2' if r<=7000 else 'C1' if r<=10000 else 'C2'
EN={l.split()[0]:i for i,l in enumerate(open('en_50k.txt',encoding='utf-8')) if i<20000}
rows=[]
for lem in ranked:
    if lem.lower() in appset: continue
    pos=info[lem][1]; ni=info[lem][2]
    art=ART.get(ni[2],'') if ni else ''
    pl=ni[1] if ni else ''
    if pl and art: pl='die '+pl
    fl=[]
    if lem.lower() in EN and (pos!='lietv.' or not pl): fl.append('iespējams īpašvārds / angļu vārds')
    if lem.lower() in VULG: fl.append('rupjš / sarunvaloda')
    if lem.lower() in FUNC: fl.append('funkcionāls vārds')
    fs=forms[lem]
    if pos!='lietv.' and (re.match(r'ge.+(t|en)$',lem) or lem.endswith('t') and not lem.endswith('ent') and lem not in lowstems): fl.append('iespējams divdabis')
    if re.fullmatch(r'(ein|zwei|drei|vier|fünf|sechs|sieben|acht|neun|zehn|elf|zwölf|zweit|dritt|viert|fünft|hundert|tausend)',lem.lower()): fl.append('skaitlis')
    if pos=='lietv.' and lem.lower() not in fs: fl.append('pārbaudīt pamatformu')
    if pos!='lietv.' and lem not in fs: fl.append('pārbaudīt pamatformu')
    rows.append(dict(w=lem,pos=pos,art=art,pl=pl,pm=round(freq[lem]/total*1e6,1),lvl=lvl(rk[lem]),rank=rk[lem],forms=fs[:5],fl=fl))
print(len(rows), sum(1 for r in rows[:3000] if r['fl']))
json.dump(rows[:3000],open('cand.json','w'),ensure_ascii=False)
