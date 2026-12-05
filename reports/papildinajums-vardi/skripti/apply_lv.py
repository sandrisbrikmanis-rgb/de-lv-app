"""Pievieno OWNER apstiprinātos jaunos vārdus LV master failiem data/{a1,a2,b1,b2}.js (tikai masīvu beigās; esošie ieraksti netiek mainīti, §1.2)."""
import json,re,sys
D='reports/papildinajums-vardi/'
L=json.load(open(D+'owner-lemumi-jaunie-vardi.json'))['lemumi']
# OWNER precizējums 2026-12-05 (čatā): 11 vārdiem vārdnīcas (AVOTS-DE-LV-2008) variants; pārējie kā apstiprināts failā
OWNER_FIX={'Auskunft':'uzziņa','Ahnung':'nojauta','auspacken':'izsaiņot','Anspruch':'prasība','auseinander':'šķirti',
 'ausfallen':'nenotikt','Wirtschaft':'saimniecība','Wut':'niknums','wütend':'nikns','wozu':'kam','wund':'ievainots'}
# Divdzimtes lietvārdi: pirmā Duden gramatikas rindā minētā dzimte; substantivētie īpašības vārdi — der (LV vīr. dz. tulkojums)
ART_FIX={'Deutsche':'der','Erwachsene':'der','Kranke':'der','Studierende':'der','Tote':'der',
 'Blog':'das','Laptop':'der','Link':'der','Plastik':'das','Terminal':'der','Kilo':'das','Level':'der','Safe':'der',
 'Alien':'der','Shuttle':'der','Tattoo':'der','Dschungel':'der','Radar':'das'}
PL_FIX={'Tausend':'die Tausende','Müsli':'die Müslis','Kilo':'die Kilos','Level':'die Levels','Cent':'die Cents',
 'Coach':'die Coaches','Dinner':'die Dinners','Ranger':'die Rangers','Ranch':'die Ranches','Samurai':'die Samurais'}
by={}
for x in L:
    assert x['lemums']=='APSTIPRINĀT',x
    de=x['de']; art=ART_FIX.get(de,x['art']); pl=PL_FIX.get(de,x['pl'])
    if pl.startswith('(') or not art: pl=''
    if pl and not pl.startswith('die '): pl='die '+pl
    e={'de':de}
    if art: e['de_article']=art
    if pl: e['de_plural']=pl
    e['lv']=OWNER_FIX.get(de,x['lv_lemums']); e['level']=x['level']
    by.setdefault(x['level'],[]).append(e)
for lvl,items in by.items():
    f='data/'+lvl.lower()+'.js'; s=open(f,encoding='utf-8').read()
    m=list(re.finditer(r'\n\];\s*\n',s))[-1]
    body=',\n'.join(json.dumps(e,ensure_ascii=False,indent=2) for e in items)
    body='\n'.join('  '+l for l in body.split('\n'))
    s=s[:m.start()]+',\n'+body+s[m.start():]
    open(f,'w',encoding='utf-8').write(s)
    print(f,'+',len(items))
