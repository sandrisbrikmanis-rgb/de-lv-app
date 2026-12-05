import json,re,html,collections
exec(open('build2.py').read().split("VULG=")[0])   # rebuild freq, forms, info
VULG=set('arsch arschloch scheiße scheiß ficken fick verdammen verdammt mist hure schlampe wichser miststück bastard schwanz titte kacke pisse pissen fotze schwuchtel nutte'.split())
ranked=[l for l,_ in freq.most_common()]
surf2lem={}
for lem,fs in forms.items():
    for w in fs: surf2lem[w]=lem
D=json.load(open('/home/claude/appdump.json'))
# vocab headwords
voc={}
for lv in ['a1','a2','b1','b2','c1','c2']:
    for x in D[lv]:
        for part in re.split(r'[/,;]',x['de']):
            k=norm(part)
            if k: voc.setdefault(k,x['level'])
for v in D['verbs']:
    k=norm(v['infinitiv']['de']); voc.setdefault(k,'Verbi')
# text tokens
texts=collections.defaultdict(list)
def add(src,s):
    if s: texts[src].append(s)
for lv in ['a1','a2','b1','b2','c1','c2']:
    for x in D[lv]:
        add('vārdu kartītes',x['de']); add('vārdu kartītes',x.get('de_plural',''))
        for e in (x.get('study') or {}).get('examples',[]): add('piemēru teikumi',e.get('de',''))
for v in D['verbs']:
    for k,f in v.items():
        if isinstance(f,dict) and 'de' in f: add('verbu formas',f['de'])
for s in D['sentences']: add('teikumi',s['de'])
for k,s in D['dialogueIdMap'].items(): add('dialogi',s['de'])
for k,h in D['courseLessons'].items():
    add('kursa nodarbības',html.unescape(re.sub(r'<[^>]+>',' ',h)))
tok2src=collections.defaultdict(set)
for src,L in texts.items():
    for s in L:
        for t in re.findall(r"[A-Za-zÄÖÜäöüß]+",s):
            t=t.lower(); lem=surf2lem.get(t)
            if lem: tok2src[lem].add(src)
EN={l.split()[0]:i for i,l in enumerate(open('en_50k.txt',encoding='utf-8')) if i<20000}
VULG2=set('verdammt verflucht beschissen mistkerl hurensohn fick titte nutte schlampe penner verarschen kotzen pinkeln geil'.split())
NAMES=set('henry lee bob tommy ross charlotte klaus walker jean holm earl luk alf rom china monsieur madame mademoiselle'.split())
PART=set('umgebracht mitgebracht entschieden beeindruckt besorgt gefreut gebraucht entfernt'.split())
ERR=set('lhnen timen wart rum knarren'.split())
def lvl(r): return 'A1' if r<=1000 else 'A2' if r<=2000 else 'B1' if r<=4000 else 'B2' if r<=7000 else 'C1'
rows=[]
for i,lem in enumerate(ranked[:10000],1):
    pos=info[lem][1]; ni=info[lem][2]
    art={'m':'der','f':'die','n':'das'}.get(ni[2],'') if ni else ''
    pl=('die '+ni[1]) if ni and ni[1] else ''
    k=lem.lower()
    if k in voc: st='kartīte'; where=voc[k]
    elif lem in tok2src: st='tekstā'; where=', '.join(sorted(tok2src[lem]))
    else: st='nav'; where=''
    fl=[]
    if k in EN and not (pos=='lietv.' and pl): fl.append('angļu vārds / īpašvārds?')
    if k in VULG or k in VULG2: fl.append('rupjš')
    if lem[:1].isupper() and k in EN and 'angļu vārds / īpašvārds?' not in fl: fl.append('angļu vārds / īpašvārds?')
    if k in NAMES: fl=['īpašvārds']
    if pos!='lietv.' and (re.fullmatch(r'(\w*?)ge\w+t',lem) or k in PART) and k not in voc: fl.append('divdabis (pamatforma cita)')
    if k in ERR: fl=['kļūda avotā']
    rows.append([i,lem,art,pl,pos,lvl(i),st,where,'; '.join(fl)])
json.dump(rows,open('/home/claude/check10k.json','w'),ensure_ascii=False)
C=collections.Counter((r[5],r[6]) for r in rows)
for L in ['A1','A2','B1','B2','C1']:
    print(L,{s:C[(L,s)] for s in ['kartīte','tekstā','nav']})
print(collections.Counter(r[6] for r in rows))
clean=[r for r in rows if not r[8]]
print('tīrie:',len(clean),collections.Counter(r[6] for r in clean))
for L in ['A1','A2','B1','B2','C1']:
    c=[r for r in clean if r[5]==L]; print(L,len(c),collections.Counter(r[6] for r in c))
print('nav, bez karodziņa:',sum(1 for r in rows if r[6]=='nav' and not r[8]))
print([r[1] for r in rows if r[6]=='nav'][:120])
