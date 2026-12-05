import json,re,collections,io,contextlib,os
os.chdir('/home/claude/freq')
with contextlib.redirect_stdout(io.StringIO()):
    exec(open('check10k.py').read())
raw=json.load(open('/home/claude/goethe_raw.json'))
ART=r'^(der/die|die/der|der|die|das|den|dem|des)\s+'
def words(s):
    s=re.sub(r'\([^)]*\)','',s); s=s.replace('“','').replace('¨','')
    chunks=[c.strip() for c in s.split(',')]
    res=[]
    first=True
    for c in chunks:
        for alt in c.split('/'):
            a=re.sub(ART,'',alt.strip()).strip()
            a=re.sub(r'^(sich)\s+','',a)
            if re.fullmatch(r'[A-Za-zÄÖÜäöüß]{3,}',a):
                if not first and re.fullmatch(r'(hat|ist|war|wurde)',a): continue
                res.append(a)
        if first and res and re.fullmatch(r'[a-zäöüß]+(en|ern|eln)',res[0]): return res[:1]
        first=False
    return res
JUNK=set('übergeordneten viertelvor auchdreivierteldrei BargeldIch sicherkälten Europäische Foren Praktika Phantasie Müesli zweitausendzwölf erstellt'.split())
G={}
PR={'A1':(6,27),'A2':(5,31),'B1':(8,103)}
HDR=set('Wochentage Wochentag Zeitangaben Ländernamen Monatsnamen Himmelsrichtungen Tageszeiten Schulfächer Zeitmaße Uhrzeit Wortgruppenliste Familienmitglieder Zusammensetzung Komposita Lernende'.lower().split())
REG=set()
for lvl in raw:
    for pg,s in raw[lvl]:
        for m in re.finditer(r'(?:A|CH)\s*:\s*([^;→]+)',s):
            for w in re.findall(r'[A-Za-zÄÖÜäöüß]{3,}',m.group(1)): REG.add(w)
        if re.search(r'\((?:A|CH|A, CH)\)',s):
            for w in words(s): REG.add(w)
REG|=set('Bancomat Bankomat Billett Pöstler Brötli Bub Coiffeur Coiffeuse Couvert Erdapfel Fauteuil Fleischhauer Führerausweis Glace grillieren Hendl Jause Zvieri Znüni Trottoir Poulet Matura Abwart Abwartin Eck Ammann Ammännin Kanton Regierungsrat Regierungsrätin Stadtpräsident Stadtpräsidentin Ständerat Nationalrat Bundesrätin Semmel Marille Kuvert Perron Sonnabend Spielgruppe Sekundarschule Orientierungsstufe Berufsmittelschule Schularbeit Ergeschoß Portmonee'.split())
REG-=set('Hausmeister Geldbörse Friseur Dose Brötchen Aufzug Bahnsteig Ecke Dessert Briefumschlag Imbiss Kindergarten Bundesrat'.split())
for lvl in ['A1','A2','B1']:
    a,b=PR[lvl]
    for pg,s in raw[lvl]:
        if not (a<=pg<=b): continue
        if s.isupper() or re.match(r'^\d',s): continue
        for w in words(s):
            if w.lower() in HDR: continue
            G.setdefault(w,lvl)
print('Goethe vārdi kopā:',len(G),collections.Counter(G.values()))
# app check
appsurf=set()
for src,L in texts.items():
    for s in L:
        for t in re.findall(r"[A-Za-zÄÖÜäöüß]+",s): appsurf.add(t.lower())
def status(w):
    k=w.lower()
    if k in voc: return 'kartīte'
    lem=surf2lem.get(k,w)
    if lem in tok2src or k in appsurf: return 'tekstā'
    return 'nav'
grow=[]
for w,l in G.items():
    st=status(w)
    rk=next((r[0] for r in rows if r[1].lower()==w.lower()),'')
    note=''
    if w in REG: note='reģionāls (A/CH)'
    elif w.endswith('in') and w[:1].isupper() and (w[:-2].lower() in voc or w[:-2].lower()[:-1] in voc or (w[:-2].lower()+'e') in voc): note='sieviešu forma (vīriešu ir)'
    elif w.endswith('in') and w[:1].isupper() and w[:-2] in G: note='sieviešu forma'
    elif w in JUNK: note='kļūda izvilkumā'
    elif w[:1].islower() and not re.search(r'(en|ern|eln)$',w) and surf2lem.get(w.lower(),w)!=w and surf2lem.get(w.lower(),w).lower()!=w.lower() and re.search(r'(en|ern|eln)$',surf2lem.get(w.lower(),'')): note='darbības vārda forma'
    elif re.fullmatch(r'ge\w+t|\w+te',w) and w[:1].islower() and st=='nav': note='darbības vārda forma?'
    grow.append([w,l,st,rk,note])
C=collections.Counter((g[1],g[2]) for g in grow)
for l in ['A1','A2','B1']: print(l,{s:C[(l,s)] for s in ['kartīte','tekstā','nav']})
json.dump(grow,open('/home/claude/goethe_vs_app.json','w'),ensure_ascii=False)
# frequency list: add goethe level
gl={w.lower():l for w,l in G.items()}
for r in rows: r.append(gl.get(r[1].lower(),'') if r[1] not in REG else '')
json.dump(rows,open('/home/claude/check10k_g.json','w'),ensure_ascii=False)
miss=[r for r in rows if r[6]=='nav' and not r[8]]
print('trūkstošie (tīrie):',len(miss),'no tiem Goethe:',collections.Counter(r[9] for r in miss if r[9]))
for l in ['A1','A2','B1']:
    print(l,'Goethe, nav lietotnē (tīrie):',len([g for g in grow if g[1]==l and g[2]=='nav' and not g[4]]),' '.join(g[0] for g in grow if g[1]==l and g[2]=='nav' and not g[4])[:2500])
C2=collections.Counter((g[1],g[2]) for g in grow if not g[4])
for l in ['A1','A2','B1']: print('tīrie',l,{x:C2[(l,x)] for x in ['kartīte','tekstā','nav']})
print(collections.Counter(g[4] for g in grow if g[2]=='nav'))
