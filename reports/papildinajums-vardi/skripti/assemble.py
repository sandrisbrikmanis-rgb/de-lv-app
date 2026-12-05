import json,re,sys,datetime
sys.path.insert(0,'/home/claude/goethe_scripts')
import lv1,lv2
LV={**lv1.LV1,**lv2.LV2}
L=json.load(open('/home/claude/jaunie1402.json'))
DU=json.load(open('/tmp/duden/res.json'))
TZ=json.load(open('/tmp/tezaurs/res.json')) if __import__('os').path.exists('/tmp/tezaurs/res.json') else {}
GP=json.load(open('/home/claude/goethe_plural.json'))
R={r[1]:r for r in json.load(open('/home/claude/check10k_g.json'))}
def clean(s):
    s=re.split(r'\s(Wussten|Blättern|Anzeige|Werbefreiheit|Im Alphabet|Häufige)',s or '')[0]
    return s.replace('⟩','').replace('>','').strip()
ART={'maskulin':'der','feminin':'die','Neutrum':'das'}
OVR={
 'Papiere':('die','','Pluralwort (Goethe: Pl.)'),'Kenntnisse':('die','','Pluralwort (Goethe: Pl.)'),'Süßigkeiten':('die','','Pluralwort (Goethe)'),
 'Schulden':('die','','Pluralwort (Goethe: Pl.)'),'Unterlagen':('die','','Pluralwort (Goethe: Pl.)'),'Zutaten':('die','','Pluralwort (Goethe: Pl.)'),
 'Personalien':('die','','Pluralwort (Goethe: Pl.)'),'Fundsachen':('die','','Pluralwort (Goethe)'),
 'Club':('der','die Clubs','Goethe: der Club, -s; Duden: Klub/Club'),'Buffet':('das','die Buffets','Goethe: das Buffet, -s'),
 'Lift':('der','die Lifte','Goethe: der Lift, -e'),'Antwortbogen':('der','die Antwortbogen','Goethe: -/¨-'),
 'Ketschup':('der','die Ketschups','Goethe: Ketschup; Duden galvenā rakstība: Ketchup'),'Flecken':('der','die Flecken','Duden: Flecken'),
 'Krankenwagen':('der','die Krankenwagen','Goethe: -'),'Kursleiter':('der','die Kursleiter','Goethe: -'),'Profisportler':('der','die Profisportler','Goethe: -'),
 'Kindertagesstätte':('die','die Kindertagesstätten','Duden'),'Sandwich':('das','die Sandwiches','Duden: das/der Sandwich, die Sandwich[e]s'),
 'Umweltschutz':('der','(ohne Plural)','Goethe: bez daudzskaitļa'),'Kranke':('der/die','die Kranken','subst. adj.'),'Studierende':('der/die','die Studierenden','subst. adj.'),
 'Abgeordneter':('der','die Abgeordneten','subst. adj. (der Abgeordnete)'),'Auszubildender':('der','die Auszubildenden','subst. adj. (der Auszubildende)'),
 'Zentrum':('das','die Zentren','Goethe -en = Zentren'),'Girokonto':('das','die Girokonten','Goethe -en = Girokonten'),
 'Couch':('die','die Couchs','Goethe: die Couch, -s; Duden: die/der Couch'),'Modul':('das','die Module','Goethe: das Modul, -e'),
 'Deutschland':('','','Eigenname, das'),'Sauce':('die','die Saucen','Duden: Sauce/Soße'),'Set':('das','die Sets','Duden: das/der Set'),
}
rows=[]
for x in L:
    w=x['de']; d=DU.get(w,{}); g=GP.get(w,{})
    wa=d.get('wortart','')
    noun=('Substantiv' in wa or 'substantiv' in wa) and 'Eigenname' not in wa
    art=''
    for k,v in ART.items():
        if k in wa: art=v
    if 'maskulin' in wa and 'Neutrum' in wa: art='der/das'
    elif 'maskulin' in wa and 'feminin' in wa: art='der/die'
    if 'substantiviertes Adjektiv' in wa: art='der/die' if w.endswith('e') else art
    pl=clean(d.get('plural',''))
    pl=re.sub(r'^(die\s+[^\s/]+).*$',r'\1',pl) if pl and pl.startswith('die') else pl
    if noun and not pl and d.get('ohne_plural'): pl='(ohne Plural)'
    # verdicts §7.160
    v=[]
    if not d.get('found') and not d.get('wortart'): v.append('NOT_IN_SOURCE')
    if d.get('alts') and len(d['alts'])>1 and not d.get('homonym'): v.append('AMBIGUOUS')
    if noun and g:
        if g.get('art') and art and g['art'] not in art.split('/'): v.append('ARTICLE_MISMATCH')
        gpl=g.get('pl','')
        if gpl and not gpl.startswith('(') and pl.startswith('die') and pl!='die '+gpl and gpl!=w: v.append('SOURCES_DISAGREE')
    if noun and not pl: v.append('MISSING_PLURAL_IN_DATA')
    if not v: v=['CONSISTENT']
    note=''
    if w in OVR:
        a2,p2,note=OVR[w]
        if a2 or w=='Deutschland': art=a2; noun=bool(a2); pl=p2
        v=['CONSISTENT (manuāli: '+note+')'] if w!='Umtausch' else v
    # level
    lvl=x['level']
    if not x['src'].startswith('Goethe'):
        r=R.get(w); rk=r[0] if r else 99999
        lvl='B2' if rk<=7000 else 'C1'
    # LV / Tezaurs
    t=TZ.get(w,{}); ws=t.get('words',{})
    LOC=json.load(open('/tmp/tezaurs/loc.json')) if __import__('os').path.exists('/tmp/tezaurs/loc.json') else {}
    nf=[k for k,c in ws.items() if c=='302' and not (k in LOC and LOC[k]['loc'] and not LOC[k]['loc'].startswith('/_search'))]
    na=[k for k,c in ws.items() if c=='NA']
    if not ws: tz='nav pārbaudīts'
    elif nf: tz='nav atrasts: '+', '.join(nf)
    elif na: tz='nav pārbaudīts (Tēzaura limits): '+', '.join(na)
    else: tz='atrasts'
    if t.get('whole')=='200': tz='atrasts (frāze)'
    rows.append(dict(de=w,art=art if noun else '',pl=pl if noun else '',wortart=wa[:60],level=lvl,src=x['src'],
        duden=d.get('url',''),bedeutung=clean(d.get('bedeutung',''))[:160],goethe_raw=g.get('raw',''),
        de_verdikts=', '.join(v),lv=LV[w],tezaurs=tz,lemums=''))
json.dump(rows,open('/home/claude/owner_prep.json','w'),ensure_ascii=False,indent=0)
import collections
print(len(rows),collections.Counter(r['level'] for r in rows))
print(collections.Counter(v for r in rows for v in r['de_verdikts'].split(', ')))
print(collections.Counter(r['tezaurs'].split(':')[0] for r in rows))
