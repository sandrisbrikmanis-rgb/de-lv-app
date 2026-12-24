import json,html,re
P=['yo','tú','él / ella','nosotros','vosotros','ellos / ellas']
def tab(*c): return {'t':'forms','head':['']+[x[0] for x in c],'rows':[[P[i]]+[x[1].split()[i] for x in c] for i in range(6)]}
def ex(*r): return {'t':'ex','rows':[list(x) for x in r]}
def tx(s): return {'t':'text','s':s}
def ls(*r): return {'t':'list','rows':[list(x) for x in r]}
D={'id':'pagePast','title':'Pagātne','subtitle':'he cantado, canté, cantaba','intro':'Spāniski pagātnei visbiežāk lieto trīs formas. Latviski bieži pietiek ar vienu: „es dziedāju”.','sections':[
 {'title':'Trīs pagātnes formas','b':[
  ls(['*he cantado*','esmu dziedājis','darbība pabeigta, bet saistīta ar tagadni: šodien, šonedēļ, jau'],['*canté*','dziedāju, nodziedāju','darbība notika un beidzās: vakar, pirmdien, pagājušajā gadā'],['*cantaba*','dziedāju (agrāk, parasti)','kā bija agrāk, kas atkārtojās vai tobrīd vēl turpinājās']),
  ex(['Hoy he comido una manzana.','Šodien es esmu apēdis ābolu.'],['Ayer comí una manzana.','Vakar es apēdu ābolu.'],['Antes comía manzanas todos los días.','Agrāk es katru dienu ēdu ābolus.']),
  tx('Tabulās *usted* lieto to pašu formu kā *él / ella*, bet *ustedes* — kā *ellos*. *vosotros* saka tikai Spānijā, Meksikā saka *ustedes*.')]},
 {'title':'Vārdiņi','b':[ls(['ayer','vakar'],['hoy','šodien'],['ya','jau'],['antes','agrāk'],['cuando','kad'],['todos los días','katru dienu'],['el año pasado','pagājušajā gadā'],['el lunes','pirmdien'],['esta semana','šonedēļ'])]},
 {'title':'*he cantado* — esmu dziedājis','b':[
  tx('Ņem *he, has, ha* … un pieliec otro vārdu: *-ar* → *-ado*, *-er* un *-ir* → *-ido*. Otrais vārds nemainās: vīrietis un sieviete saka vienādi.'),
  tab(('*haber*','he has ha hemos habéis han'),('*cantar*','cantado cantado cantado cantado cantado cantado'),('*comer*','comido comido comido comido comido comido')),
  tx('Biežākie izņēmumi:'),
  ls(['hacer → *hecho*','darīts'],['decir → *dicho*','teikts'],['escribir → *escrito*','rakstīts'],['abrir → *abierto*','atvērts'],['ver → *visto*','redzēts'],['poner → *puesto*','nolikts'],['romper → *roto*','saplēsts, salauzts'],['volver → *vuelto*','atgriezies']),
  ex(['¿Has escrito la carta?','Vai tu esi uzrakstījis vēstuli?'],['Los niños han abierto la ventana.','Bērni ir atvēruši logu.'],['Hoy no hemos estudiado.','Šodien mēs neesam mācījušies.'],['El abuelo ya ha vuelto.','Vectēvs jau ir atgriezies.']),
  tx('*he* un otro vārdu nešķir. *no* un *me, te, lo* stāv priekšā: *No lo he visto.* — Es viņu (to) neesmu redzējis.')]},
 {'title':'*canté* — notika un beidzās','b':[
  tx('Darbības vārdiem ar *-er* un *-ir* galotnes ir vienādas.'),
  tab(('*cantar*','canté cantaste cantó cantamos cantasteis cantaron'),('*comer*','comí comiste comió comimos comisteis comieron'),('*vivir*','viví viviste vivió vivimos vivisteis vivieron')),
  tx('Uzmanies ar zīmi: *canto* — es dziedu, bet *cantó* — viņš dziedāja. Formas *cantamos* un *vivimos* ir tādas pašas kā tagadnē.'),
  tx('Bieži lietotie neregulārie. Šajā formā *ser* un *ir* ir vienādi: *fui* — es biju vai es aizgāju.'),
  tab(('*ir, ser*','fui fuiste fue fuimos fuisteis fueron'),('*hacer*','hice hiciste hizo hicimos hicisteis hicieron'),('*tener*','tuve tuviste tuvo tuvimos tuvisteis tuvieron')),
  ls(['estar → *estuve*, *estuvo*','es biju, viņš bija'],['venir → *vine*, *vino*','es atnācu, viņš atnāca'],['decir → *dije*, *dijo*','es teicu, viņš teica (viņi teica — *dijeron*)'],['poner → *puse*, *puso*','es noliku, viņš nolika'],['poder → *pude*, *pudo*','es varēju, viņš varēja'],['dar → *di*, *dio*','es devu, viņš deva'],['ver → *vi*, *vio*','es redzēju, viņš redzēja']),
  ex(['Ayer compré pan y leche.','Vakar es nopirku maizi un pienu.'],['El niño abrió la puerta y salió.','Zēns atvēra durvis un izgāja ārā.'],['El lunes Pablo fue al bosque.','Pirmdien Pablo aizgāja uz mežu.'],['¿Qué hiciste ayer?','Ko tu vakar darīji?'])]},
 {'title':'*cantaba* — agrāk, parasti','b':[
  tx('*-ar* → *-aba*, *-er* un *-ir* → *-ía*. Formas *yo* un *él / ella* ir vienādas. Neregulāri ir tikai trīs darbības vārdi: *ser*, *ir* un *ver*.'),
  tab(('*cantar*','cantaba cantabas cantaba cantábamos cantabais cantaban'),('*comer*','comía comías comía comíamos comíais comían'),('*vivir*','vivía vivías vivía vivíamos vivíais vivían')),
  tab(('*ser*','era eras era éramos erais eran'),('*ir*','iba ibas iba íbamos ibais iban'),('*ver*','veía veías veía veíamos veíais veían')),
  ex(['Cuando era niño, vivía en Madrid.','Kad biju bērns, es dzīvoju Madridē. (sieviete saka *niña*)'],['El abuelo tenía un perro.','Vectēvam bija suns.'],['La casa era grande y luminosa.','Māja bija liela un gaiša.'],['Los niños jugaban en el patio todos los días.','Bērni katru dienu spēlējās pagalmā.'])]},
 {'title':'Kuru formu izvēlēties?','b':[
  tx('Latviski abos teikumos ir „mācījos”, bet spāniski formas ir dažādas:'),
  ex(['Ayer estudié mucho.','Vakar es daudz mācījos. (vakar, un tas beidzās)'],['Antes estudiaba mucho.','Agrāk es daudz mācījos. (parasti)']),
  tx('Vienā teikumā var būt abas: *-aba / -ía* rāda, kas tobrīd turpinājās, bet *canté* forma — kas pa to laiku notika.'),
  ex(['Leía un libro cuando llegó mi hermano.','Es lasīju grāmatu, kad atnāca mans brālis.'],['Los niños jugaban en el jardín cuando el gato subió al tejado.','Bērni spēlējās dārzā, kad kaķis uzkāpa uz jumta.']),
  tx('Par šodienu un nesen notikušo Spānijā parasti saka *he comprado*, Meksikā biežāk *compré*:'),
  ex(['Hoy he comprado pan.','Šodien es nopirku maizi. (Spānijā)'],['Hoy compré pan.','Šodien es nopirku maizi. (Meksikā)'])]},
 {'title':'Pārtulko','b':[{'t':'cards','rows':[['Vakar es apēdu divus ābolus.','Ayer comí dos manzanas.'],['Šodien es esmu daudz strādājis.','Hoy he trabajado mucho.'],['Kad biju bērns, man bija kaķis.','Cuando era niño, tenía un gato.'],['Marija atvēra logu.','María abrió la ventana.'],['Vai tu esi redzējis manu brāli?','¿Has visto a mi hermano?'],['Vakar mēs aizgājām uz mežu.','Ayer fuimos al bosque.'],['Agrāk vecmāmiņa dzīvoja mājā pie ezera.','Antes la abuela vivía en una casa junto al lago.'],['Ko viņš teica?','¿Qué dijo?']]}]}]}
json.dump(D,open('pagatne.json','w'),ensure_ascii=False,indent=1)
# formu pārbaude pret tabulām
V={x['infinitivo']:x for x in json.load(open('/home/claude/sv/courses/es/verbs/verbs-es.json'))}
bad=0;n=0
for s in D['sections']:
  for b in s['b']:
    if b['t']=='forms':
      for j,h in enumerate(b['head'][1:],1):
        col=[r[j] for r in b['rows']]
        for v in h.strip('*').split(', '):
          if v not in V: print('nav tabulā',v); continue
          x=V[v]; ok=[x['table'][k] for k in('presente','indefinido','imperfecto')]+[[x['forms']['participio']]*6]
          n+=1
          if col not in ok: v=='haber' or (print('ATŠĶIRAS',v,col))
    if b['t']=='list':
      for r in b['rows']:
        m=re.match(r'(\w+) → (.*)',r[0])
        if m:
          x=V[m[1]]; al=x['table']['indefinido']+[x['forms']['participio']]
          for f in re.findall(r'\*(.+?)\*',m[2]):
            n+=1
            if f not in al: print('ATŠĶIRAS',m[1],f); bad+=1
print('formas',n,'kļūdas',bad)
def m(s): return re.sub(r'\*(.+?)\*',r'<b lang="es">\1</b>',html.escape(s))
o=[]
for i,s in enumerate(D['sections']):
  q=[]
  for b in s['b']:
    if b['t']=='text': q.append(f'<p>{m(b["s"])}</p>')
    elif b['t']=='forms': q.append('<div class="w"><table><tr>'+''.join(f'<th>{m(h)}</th>' for h in b['head'])+'</tr>'+''.join('<tr>'+''.join(f'<td{" lang=es" }>{m(c)}</td>' for c in r)+'</tr>' for r in b['rows'])+'</table></div>')
    elif b['t']=='list': q.append('<div class="g">'+''.join(f'<div class="c"><span class="e" lang="es">{m(r[0])}</span><span>{m(r[1])}</span>'+(f'<small>{m(r[2])}</small>' if len(r)>2 else '')+'</div>' for r in b['rows'])+'</div>')
    elif b['t']=='ex': q.append('<div class="x">'+''.join(f'<div class="c"><span class="e" lang="es">{m(r[0])}</span><span>{m(r[1])}</span></div>' for r in b['rows'])+'</div>')
    else: q.append('<button class="f" type="button"></button><p class="h">Pieskaries kartītei, lai redzētu atbildi. Vēl viens pieskāriens — nākamā.</p>')
  o.append(f'<details{" open" if i==0 else ""}><summary><i class="n{i%6}">{i+1}.</i><span>{m(s["title"])}</span></summary><div class="b">{"".join(q)}</div></details>')
css='''*{box-sizing:border-box}body{margin:0;background:#0b1116;color:#d9e4ef;font:17px/1.5 system-ui,sans-serif}main{max-width:760px;margin:auto;padding:20px 14px 70px}h1{color:#fff;font-size:1.6rem;margin:0}.sub{color:#3fa7ff;font-weight:700;margin:4px 0 8px}.note{color:#9fb0c0;font-size:.92rem;margin:0 0 14px}p{margin:12px 0}details{background:linear-gradient(145deg,#081722,#040f18);border:1px solid #33485c;border-radius:12px;margin:0 0 12px;overflow:hidden}summary{display:flex;align-items:center;gap:12px;padding:15px;cursor:pointer;list-style:none;color:#f3f6fb;font-weight:800}summary::-webkit-details-marker{display:none}summary:after{content:"⌄";margin-left:auto}details[open] summary:after{content:"⌃"}summary:focus-visible,.f:focus-visible{outline:3px solid #ffd34d;outline-offset:-3px}i{flex:0 0 34px;height:34px;border-radius:8px;display:grid;place-items:center;font-style:normal;color:#fff}.n0{background:#d92b41}.n1{background:#2f8f25}.n2{background:#7a35e9}.n3{background:#1677c4}.n4{background:#c9501a}.n5{background:#a86a00}.b{padding:2px 15px 15px;border-top:1px solid #22313e}b,.e{color:#3fa7ff;font-weight:800}.g{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:9px;margin:12px 0}.x{display:grid;gap:9px;margin:12px 0}.c{background:#13202c;border:1px solid #30445a;border-radius:9px;padding:11px 13px;display:grid;gap:2px;align-content:start;overflow-wrap:anywhere}.c small{color:#a9bac9;font-size:.88rem}.w{overflow-x:auto;margin:12px 0;border:1px solid #30445a;border-radius:9px}table{border-collapse:collapse;width:100%;background:#13202c}th,td{text-align:left;padding:8px 10px;border-bottom:1px solid #263849;white-space:nowrap}tr:last-child td{border-bottom:0}td:first-child{color:#a9bac9}td{color:#eef4fb}@media(max-width:420px){body{font-size:16px}th,td{padding:7px 7px;font-size:.88rem}}.f{display:grid;place-content:center;width:100%;min-height:210px;margin:14px 0 6px;padding:22px;border-radius:18px;border:1px solid #5a6c7e;background:#1a1f20;color:#f4f7fb;font:800 1.45rem/1.3 system-ui;cursor:pointer;text-align:center}.f small{display:block;color:#a9bac9;font-size:.9rem;font-weight:600;margin-bottom:12px}.f.a{color:#3fa7ff}.h{color:#9fb0c0;font-size:.9rem;text-align:center;margin:0}'''
js='const C='+json.dumps(D['sections'][-1]['b'][0]['rows'],ensure_ascii=False)+';let i=0,a=0;const f=document.querySelector(".f");function r(){f.className=a?"f a":"f";f.lang=a?"es":"lv";f.innerHTML="<small>"+(i+1)+" / "+C.length+"</small>";f.append(C[i][a])}f.onclick=()=>{if(a){a=0;i=(i+1)%C.length}else a=1;r()};r();'
open('index.html','w').write(f'<!DOCTYPE html><html lang="lv"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Paraugs: Pagātne spāņu kursā</title><style>{css}</style></head><body><main><h1>{D["title"]}</h1><p class="sub" lang="es">{D["subtitle"]}</p><p>{D["intro"]}</p>{"".join(o)}<p class="note">Paraugs. Lietotnē šī lapa vēl nav ielikta.</p></main><script>{js}</script></body></html>')
