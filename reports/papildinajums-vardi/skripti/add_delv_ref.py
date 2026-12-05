import json,sys,re
sys.path.insert(0,'/home/claude/delv')
import importlib
A=[]
for i,n in enumerate(['','2','3','4','5','6','7','8','9','10','11','12','13','14','15','16']):
    m=importlib.import_module('delv_data'+n); A+=getattr(m,'E'+n)
heads={}
for e in A:
    k=re.sub(r'[¹²*]|\s*\[.*|\s*\(.*|, sich','',e[1]).strip().lower()
    heads.setdefault(k,[]).append(e)
    for alt in k.split(', '):
        if alt!=k: heads.setdefault(alt,[]).append(e)
def short(t):
    t=re.sub(r'^\d\.\s*','',t); return re.split(r';|\s\d\.\s|\s–\s',t)[0].strip()[:60]
# IS→DE / DE→IS
raw=[l.lstrip('>').rstrip('\n').split('|') for l in open('/tmp/raw.txt') if l.strip()]
DEIS={}
for r in raw:
    if len(r)>2: DEIS.setdefault(r[0].strip().lower(),[]).append(r[2])
REC={ # vārds: (ieteikums, ieteiktais LV, IS skaidrojums)
'Auskunft':('vārdnīca','uzziņa','IS upplýsingar = informācija'),
'Ahnung':('vārdnīca','nojauta','IS hugboð, grunur = nojauta, aizdomas'),
'auspacken':('vārdnīca','izsaiņot','IS taka upp, leysa utan af = izsaiņot'),
'Anspruch':('vārdnīca','prasība','IS krafa, tilkall = prasība, pretenzija'),
'auseinander':('vārdnīca','šķirti','IS í sundur = pušu, šķirti'),
'ausfallen':('vārdnīca','nenotikt','IS falla niður = nenotikt (piem., lekcija)'),
'Wirtschaft':('vārdnīca','saimniecība','IS rekstur, búrekstur, heimilishald = saimniekošana, saimniecība'),
'Wut':('vārdnīca','niknums','IS æði, ofsareiði = niknums, liels sašutums'),
'wütend':('vārdnīca','nikns','IS bálreiður, æfur = nikns, saniknots'),
'wozu':('vārdnīca','kam','IS til hvers = kādam nolūkam'),
'wund':('vārdnīca','ievainots','IS sár, særður = ievainots, sāpīgs'),
'Zahl':('melnraksts',None,'IS tala = skaitlis'),
'ausmachen':('melnraksts',None,'IS slökkva (á) = izslēgt, nodzēst'),
'Wirt':('abi','saimnieks','IS veitingamaður; húsráðandi = restorāna turētājs; saimnieks'),
'zerstören':('abi','izpostīt','IS eyðileggja = iznīcināt, izpostīt'),
'zerbrechen':('abi','salauzt','IS brjóta / brotna = salauzt / saplīst'),
'anhaben':('abi','būt ģērbies','IS vera í, klæðast = būt ģērbies'),
'zelten':('abi','mājot teltī','IS tjalda = celt telti, dzīvot teltī'),
'Schreck':('vārdnīca (vāji)','izbailes','IS ógn (tikai IS→DE) = bailes, šausmas'),
'wobei':('nav izšķirts','turklāt','IS vārdnīcā nav'),
'Aushilfe':('nav izšķirts','izpalīgs','IS vārdnīcā nav'),
'Karre':('abi','ķerra','IS blikkbelja = (Auto) Karre — sarunvalodā vecs auto; Karren = ķerra'),
}
rows=json.load(open('/home/claude/owner_prep.json'))
st={'sakrīt':0,'atšķiras':0,'nav':0}
for w in rows:
    k=w['de'].lower(); es=heads.get(k)
    if es:
        txt=' '.join(e[3] for e in es).lower(); lv=(w.get('lv') or '').split('(')[0].strip().lower()
        w['delv_lpp']=', '.join(sorted({str(e[0]) for e in es}))
        w['delv_ekv']=short(es[0][3])
        w['delv_teksts']=' ‖ '.join(e[3] for e in es)[:300]
        w['delv_status']='sakrīt' if lv and lv in txt else 'atšķiras'
    else:
        w['delv_lpp']='';w['delv_ekv']='';w['delv_teksts']='';w['delv_status']='nav'
    if w['de'] in REC:
        r=REC[w['de']]; w['delv_status']='atšķiras'; w['ieteikums']=r[0]; w['ieteikts_lv']=r[1]; w['is_info']=r[2]
    else:
        w['ieteikums']='';w['ieteikts_lv']=None;w['is_info']=''
    st[w['delv_status']]+=1
for w in rows:
    if w['de'] in('man','nützen','Tausend','anstatt','ausfindig') and not w['ieteikums']: w['delv_status']='sakrīt'
    if w['de']=='Link': w['delv_status']='nav'; w['delv_lpp']=''; w['delv_ekv']=''; w['delv_teksts']='(vārdnīcā ir tikai link = kreiss — cits vārds)'
json.dump(rows,open('/home/claude/owner_prep.json','w'),ensure_ascii=False,indent=1)
print(st, sum(1 for w in rows if w['ieteikums']))
