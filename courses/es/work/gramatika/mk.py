import json,glob,csv,collections,re,sys
C=[]
for f in sorted(glob.glob('/home/claude/sv/courses/es/cards/lv/k-*.json')): C+=json.load(open(f))
S={}
for c in C:
    for e in c['examples']: S.setdefault(e['es'].strip(),(e['lv'].strip(),c['id'],c['es']))
N={'RAKST_MAINA':'RAKSTIBA','NEITR':'ESO_NEITR','PIEDERIBA':'PIEDER','DAUDZSK':'DSK','LAIKAPST':'BEZPERS','AHI':'APST_VIETA','DZIMTE_VIENA':'DZIMTE_KOPDZ'}
K=collections.defaultdict(set)
for n in range(1,9):
    for l in open(f'/home/claude/w/gram/out-{n}.tsv'):
        p=l.rstrip('\n').split('\t')
        for k in p[2].split(','): K[N.get(k.strip(),k.strip())].add((p[0],p[1]))
G=[]
def g(t): G.append((t,[]))
def t(nos,kodi,ko,kur,*s): G[-1][1].append((nos,kodi.split(),ko,kur,s))
g('A. Pamati, bez kuriem grūti runāt')
t('Pagātne','PAG_INDEF PAG_PERF PAG_IMPF PAG_IZVELE DIVDABIS','Kā pateikt, kas notika: vakar izdarīju, esmu izdarījis, agrāk bija. Vecās kartītes rāda galvenokārt atsevišķas neregulāras formas, nevis pilnu likumu.','Kursā pagātnes nav vispār.',
 'Ayer empecé un libro nuevo.','He escrito una carta.','¿Quién ha roto la ventana?','Cuando era niño, vivía en Madrid.')
t('Nākotne','NAKOTNE','Kā pateikt, kas notiks (haré vai voy a hacer).','Kursā nākotnes nav vispār. Vecajās kartītēs tā tikai pieminēta.','Mañana hará buen tiempo.','La luna saldrá a medianoche.')
t('Kas notiek tieši šobrīd (estar + -ndo)','GERUND','Darbība, kas notiek šajā brīdī, un „turpināt darīt”.','Kursā nav.','El bebé está durmiendo.','¿Qué estás leyendo?','Continúo trabajando en el mismo sitio.')
t('Mans, tavs, viņa (mi, tu, su, mío)','PIEDER','Piederības vārdi un jautājums „kam pieder?”.','Kursā nav izskaidrots. Vārdi mi un tu ir tikai pieminēti (12. un 13. lekcija, lapa „Izruna”), ¿de quién es? ir vienā teikumā (16. lekcija).','Mis padres viven en Riga.','Este bolígrafo es mío.','¿De quién es este abrigo?')
t('Neviens, nekas, nekad, arī ne','NOLIEG','Noliegums ar nadie, nada, nunca, tampoco, un „vēl ne” / „vairs ne”.','Kursā ir tikai no (2. lekcija), ya no (9. lekcija), ningún un ni (11. lekcija).','No conozco a nadie aquí.','No me gusta nada.','No tengo hambre. Yo tampoco.','Todavía no he comido.','Nunca he estado en Japón.')
t('Pulkstenis un laiks','PULKSTENIS PRIEV_LAIKS','Cik ir pulkstenis, cikos, pēc desmit minūtēm, sākot no.','Kursā ir tikai de día, de noche, en verano, en enero un hace tres días (20. lekcija).','Son las ocho menos cuarto.','La reunión es a las cinco de la tarde.','Te llamo dentro de diez minutos.','A partir del lunes trabajo por la tarde.')
t('Man sāp, mani interesē, man der (kā gustar)','GUSTAR_TIPS','Vārdi, kurus lieto tāpat kā gustar (man patīk).','Kursā ir tikai pats gustar (14. lekcija).','Me duele mucho la cabeza.','¿Te interesan los deportes?','Los zapatos me quedan pequeños.')
t('Kurš un cik (cuál, ¡qué…!)','JAUTAJ IZSAUC','Jautājums „kurš?” un izsauciens „cik liels!”.','Kursā ir qué, quién, cuántos, bet nav cuál un izsaucienu.','¿Cuál es tu nombre?','¿Cuál prefieres, el rojo o el azul?','¡Qué grande es!')
t('Laikapstākļi, izsalkums','BEZPERS TENER_IZT','Līst, snieg, ir auksts; esmu izsalcis (spāniski „man ir izsalkums”).','Kursā nav. Ar tener ir tikai piederība un vecums.','Hoy llueve mucho.','Hace frío hoy.','Tengo mucha hambre.')
g('B. Teikuma daļu saistīšana')
t('Por un para','PORPARA','Divi vārdi, ko latviski bieži saka vienādi: para – mērķis, saņēmējs; por – iemesls, cena, ceļš.','Kursā nav izskaidrots. Daļa ir jaunajās kartītēs por un para.','Estudio español para trabajar en Madrid.','Lo he comprado por diez euros.','No tengo coche, por eso voy en bici.')
t('Darbības vārds ar noteiktu prievārdu','PRIEV_DARB','Domāt par, sapņot par, atkarīgs no: katram vārdam jāiemācās savs prievārds. Šī ir biežākā tēma vecajās kartītēs.','Kursā ir tikai daži: preguntar a, acercarse a, ayudar a, entrar en, salir de, dar las gracias a u. c.','Sueño con tener una casa en la playa.','El precio depende de la temporada.','No me acuerdo de su nombre.','Mi abuela no se fía de los bancos.')
t('Īpašības vārds vai lietvārds ar noteiktu prievārdu','PRIEV_IPAS PRIEV_LIETV','Apmierināts ar, bailes no.','Kursā nav.','¿Estás contento con tu trabajo?','Mi hija tiene miedo a los perros grandes.')
t('Transports un vieta','PRIEV_CITS APST_VIETA','Ar mašīnu, pie kāda mājās, tālu no; ahí ir „tur, pie tevis”, allí – „tur, tālāk”.','Kursā daļa vietas vārdu ir (3., 18., 19. un 21. lekcija), bet šo nav.','Voy al trabajo en coche.','Esta noche duermo en casa de Ana.','Vivo lejos de mis padres.','Deja la maleta ahí.')
t('Saikļi: tāpēc, tā kā, lai gan, toties, ne… ne','SAIKLI','Kā savienot divus teikumus vai vārdus; arī „nevis…, bet” (sino) un maiņa y → e, o → u.','Kursā ir tikai y, o, pero, porque un ni.','Estoy enfermo; por lo tanto, no voy a trabajar.','Como no tenía dinero, no fui.','Aunque estaba cansada, fue a trabajar.','El hotel es caro; la comida, en cambio, es barata.','No tengo ni tiempo ni dinero.')
t('Tas, ko… / tas, kas… (lo que, aquello que)','RELAT','Vārdi, kas pievieno palīgteikumu.','Kursā nav.','Lo que más me gusta de esta ciudad es el mar.','Aquello que dijiste ayer me hizo pensar.')
t('Ja (nosacījums)','SI_NOSAC','Ja nosacījums ir reāls, pēc si lieto tagadni, nevis nākotni.','Kursā likuma nav, ir tikai vārds si (lapa „Izruna”). Daļa ir jaunajā kartītē si.','Si tienes tiempo, llámame.','Coge una chaqueta por si hace frío.')
t('Darbības vārds + pamatforma: sākt, beigt, tikko, mēgt, prast','PER_INF PRIEV_INF','Tikko izdarīju, pārstāju, parasti daru, vajag; arī „bez…”, „lai…” ar pamatformu.','Kursā ir tener que, deber, poder, querer, gustar un volver a. Šo nav. Daļa ir jaunajās kartītēs acabar, dejar un saber.','Acabo de comer.','He dejado de fumar.','Hay que comprar pan.','Suelo ir al trabajo en bici.','Empiezo a trabajar mañana.','¿Sabes nadar?','Se fue sin despedirse.')
g('C. Vēlējuma forma (subjuntivo)')
t('Es gribu, lai tu… / iesaku, lai…','SUBJ_GRIBA SUBJ_FORMAS','Aiz „gribu, lai”, „vajag, lai”, „ceru, ka” darbības vārds maina formu.','Kursā nav. Ir tikai divas gatavas frāzes: ¡Que estés sano! un ¡No hables en voz baja!','Necesito que me ayudes con esto.','Quiero que me devuelvas el dinero.','Espero que tengas un buen viaje.','Te aconsejo que hables con él.')
t('Kad (nākotnē), lai, pirms','SUBJ_KAD SUBJ_PARA','Tā pati forma aiz „kad”, ja runa ir par nākotni, un aiz „lai”, „pirms”.','Kursā nav.','Cuando llegue a casa, te escribo.','Te lo explico para que lo entiendas.','Vámonos antes de que llegue tu madre.')
t('Šaubas, vēlēšanās, jūtas, „pat ja”','SUBJ_SAUBAS SUBJ_CITS','Tā pati forma aiz „šaubos, vai”, „kaut”, „žēl, ka”, „pat ja”.','Kursā nav.','Dudo que venga a la fiesta.','¡Ojalá haga buen tiempo mañana!','Siento que no puedas venir.','Aunque llueva, iremos a la playa.')
t('Nedari! (noliegta pavēle)','PAVELE_NO','Noliegtā pavēlē ir cita forma nekā parastajā: come (ēd), bet no comas (neēd).','Kursā likuma nav, ir tikai viena frāze (8. lekcija).','No te preocupes por el dinero.','No te quejes tanto.')
g('D. Vārdi ar se')
t('Vārds ar se un bez se','REFL_NOZIME REFL_CITS','Bez se – daru kaut ko citam, ar se – pats sev; dažreiz nozīme ir pavisam cita.','Kursā ir tikai formas (6., 8., 13. un 16. lekcija) un vārds llamarse (12. lekcija), bez salīdzinājuma. Daļa ir jaunajās kartītēs.','¿Cómo te llamas?','Te llamo esta tarde.','El bebé se despierta tres veces por la noche.','El ruido me despertó.')
t('Nejauši: man aizmirsās, man iekrita','REFL_NEJAUSI','Se me… rāda, ka tas notika nejauši.','Kursā nav.','Perdona, se me ha olvidado tu nombre.','Se me ha quemado la tortilla.','Se le cayeron las gafas al agua.')
t('Viens otru; darītājs nav nosaukts','REFL_SAVST REFL_BEZPERS BEZPERS_3DSK','Viņi apskāvās; reiss ir atcelts.','Kursā nav izskaidrots, 21. lekcijā ir tikai viens piemērs.','Se abrazaron en el aeropuerto.','El vuelo se ha cancelado.')
t('Kļūt','KLUT','Latviešu vārdam „kļūt” spāniski atbilst vairāki vārdi.','Kursā nav.','Mi hermano se hizo profesor.','Se puso muy nerviosa.')
g('E. Sīkāki likumi')
t('Ser un estar: cita nozīme','SERESTAR HAY_ESTAR','Viens īpašības vārds ar ser un ar estar nozīmē ko citu; pasākumi notiek ar ser; hay vai está.','Kursā ir pamatlikums (4., 10. un 15. lekcija), nozīmes maiņas nav.','Es muy orgulloso y nunca pide perdón.','Estoy muy orgulloso de mis hijos.','La sopa está sosa, pásame la sal.','Su novio es muy soso, no habla nada.','La fiesta es en mi casa.')
t('Dzimte: izņēmumi un vārdi ar divām nozīmēm','DZIMTE_IZN DZIMTE_NOZ DZIMTE_KOPDZ','Vīriešu dzimtes vārdi ar -a; el / la maina nozīmi; viens vārds abiem dzimumiem.','Kursā ir īss izņēmumu saraksts (lapa „Artikuli”).','Este programa es muy divertido.','La empresa busca capital extranjero.','Riga es la capital de Letonia.','La testigo reconoció al ladrón.')
t('Neregulāra tagadne','TAG_NEREG','Es zinu, dzirdu, redzu, atnesu, vadu: forma „es” ir neparasta.','Kursā ir daļa (tengo, vengo, voy, hago, salgo, pongo, doy, digo, cojo, sigo), bet šo nav.','Sé esquiar, pero hoy no puedo.','No oigo nada.','Traigo pan para la cena.','¿Conduces tú o conduzco yo?','No veo mucho la televisión.')
t('Burtu maiņa un uzsvara zīmes','RAKSTIBA UZSVARS','Rakstība mainās, lai skaņa paliktu tāda pati; zīme maina nozīmi (por qué – porque).','Kursā daļēji (4. un 6. lekcija, lapa „Izruna”).','Me acerqué a saludarla.','Te envío las fotos esta noche.','¿Por qué estudias español?','No voy porque tengo trabajo.')
t('Artikuls un daudzskaitlis','ARTIK DSK','Pirmdien – pirmdienās; mājās bez artikula; vārdi, kas daudzskaitlī nemainās.','Kursā ir pamatlikumi. Atšķirība „pirmdien” un „pirmdienās” un tādi vārdi kā el paraguas nav izskaidroti.','El lunes tengo un examen.','Los lunes trabajo desde casa.','Tenemos dos paraguas en casa.')
t('Īpašības vārds: forma un vieta','IPAS_FORMA IPAS_VIETA','Saīsinātas formas (algún, cualquier); vieta pirms vai aiz vārda maina nozīmi.','Kursā ir pamata saskaņošana un saīsinātās formas ningún, primer, tercer (11. un 20. lekcija). Algún, cualquier un vietas maiņas nav.','Vivimos en un piso pequeño.','Tengo un pequeño problema.','Puedes venir cualquier día.')
t('Skaitļi, daudzums, salīdzināšana','SKAITLI DAUDZ_DE SALIDZ','Rēķināšana, daļas, „litrs piena”, „vairāk nekā simts”, „jo… jo…”.','Kursā ir skaitļi 1–10 un daži lielāki, kārtas skaitļi un salīdzināšana ar más/menos… que un tan… como (6., 12. un 20. lekcija).','Dos más dos son cuatro.','Compra un litro de leche.','Cuesta más de cien euros.','Una cuarta parte de los alumnos son extranjeros.','Cuanto más lo pienso, menos lo entiendo.')
t('Tas, to (lo, eso) un divi vietniekvārdi','ESO_NEITR LE_LO VIETN_DUBULT DARB_KAM PRIEV_PIEDER','„Tas” par visu domu; kam un ko vienā teikumā.','Kursā daļēji (6. lekcija, lapa „Vietniekvārdi”).','No lo entiendo.','Eso no es verdad.','Quédate con el libro, te lo regalo.')
t('Maldinoši vārdi','VILTUS','Vārds izskatās pazīstams, bet nozīmē ko citu.','Kursā nav.','Actualmente trabajo en un hotel.','Mi hijo está constipado desde el lunes.')
t('Atsevišķi sīkumi','PAVELE_NEREG APST_MENTE KONDIC VARDDAR SASKAN TAG_PAGATNEI','Neregulāras pavēles; „reizēm” ar -mente; „es labprātāk”; veikali ar -ería.','Kursā nav vai ir daļēji.','¡Vete de aquí!','Preferiría no hablar de eso.','Ocasionalmente toma una copa de vino.','Compro el pan en la panadería de la esquina.')
T={'¿Conduces tú o conduzco yo?':'Pie stūres sēdīsies tu vai es?','No veo mucho la televisión.':'Es televizoru daudz neskatos.','Me acerqué a saludarla.':'Es piegāju viņu pasveicināt.','A partir del lunes trabajo por la tarde.':'Sākot ar pirmdienu, es strādāju pēcpusdienās.','La sopa está sosa, pásame la sal.':'Zupai trūkst sāls, padod man sāli.'}
if __name__=='__main__':
    used=set();bad=0
    L=[]
    n=0
    for gt,ts in G:
        L.append(f'\n## {gt}\n')
        for nos,ks,ko,kur,s in ts:
            n+=1; ids=set()
            for k in ks:
                assert k in K,k; used.add(k); ids|=K[k]
            L.append(f'### {n}. {nos}\n\n{ko}\n\n**Sadaļā Kurss:** {kur[len("Kursā "):][:1].upper()+kur[len("Kursā "):][1:] if kur.startswith("Kursā ") else kur}\n\n**Vecajās kartītēs:** {len(ids)}\n\n| Spāniski | Latviski |\n|---|---|')
            for x in s:
                if x not in S: print('NAV:',x); bad+=1; continue
                L.append(f'| {x} | {S[x][0]} |')
            L.append('')
    print('neizmantoti',set(K)-used,'slikti',bad,'temas',n)
    allids=set().union(*(K[k] for k in K if k not in('KURSS','VARDS'))); print('kartītes ar zudumu',len(allids))
    open('/home/claude/w/gram/saraksts.md','w').write('\n'.join(L))

    import html
    e=html.escape; H=[];n=0
    for gt,ts in G:
        H.append(f'<h2>{e(gt)}</h2>')
        for nos,ks,ko,kur,s in ts:
            n+=1; c=len(set().union(*(K[k] for k in ks))); d=c%10==1 and c%100!=11
            H.append(f'<section id="t{n}"><h3><b>{n}.</b> {e(nos)}</h3><p>{e(ko)}</p><p class="k"><strong>Sadaļa Kurss:</strong> {e(kur)}</p><div class="s">'+''.join(f'<div lang="es">{e(x)}</div><div class="lv">{e(T.get(x,S[x][0]))}</div>' for x in s)+f'</div><p class="n">Vecajās kartītēs: {c} {"kartīte" if d else "kartītes"}</p></section>')
    css=""":root{--b:#fbfaf7;--t:#20242a;--m:#5d6570;--l:#dcd8cf;--a:#0b5cad;--c:#fff}@media(prefers-color-scheme:dark){:root:not([data-theme=light]){--b:#0f141a;--t:#e8ebef;--m:#a2abb6;--l:#2b343e;--a:#6db3ff;--c:#161d25}}:root[data-theme=dark]{--b:#0f141a;--t:#e8ebef;--m:#a2abb6;--l:#2b343e;--a:#6db3ff;--c:#161d25}*{box-sizing:border-box}body{margin:0;background:var(--b);color:var(--t);font:17px/1.5 system-ui,sans-serif}main{max-width:820px;margin:auto;padding:28px 16px 80px}h1{font-size:1.7rem;line-height:1.2;margin:0 0 12px}h2{font-size:1.3rem;margin:44px 0 12px}h3{font-size:1.1rem;margin:0 0 6px}p{margin:6px 0}section{background:var(--c);border:1px solid var(--l);border-radius:10px;padding:16px;margin:12px 0}.k,.n,.i{color:var(--m)}.n{font-size:.9rem}.s{display:grid;grid-template-columns:1fr 1fr;margin:10px 0;border-top:1px solid var(--l)}.s>div{padding:8px 10px 8px 0;border-bottom:1px solid var(--l);overflow-wrap:anywhere}.s [lang=es]{color:var(--a);font-weight:600}@media(max-width:560px){.s{grid-template-columns:1fr}.s [lang=es]{border-bottom:0;padding-bottom:0}.lv{padding-top:2px!important}}"""
    intro='<p>Šī gramatika ir vecajās spāņu kartītēs, bet sadaļā Kurss tās nav vai ir tikai daļa. Izlasīta 1 021 vecā kartīte; 801 kartītē ir kaut kas no šī saraksta, 220 kartītēs nekas nepazustu.</p><p class="i">Vienā kartītē var būt vairākas tēmas, tāpēc skaitļus nevar saskaitīt kopā. Visi teikumi ir no vecajām kartītēm.</p>'
    open('/home/claude/w/gram/index.html','w').write('<!DOCTYPE html><html lang="lv"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Spāņu gramatika, kuras nav Kursā</title><style>'+css+'</style></head><body><main><h1>Spāņu gramatika, kuras nav sadaļā Kurss</h1>'+intro+''.join(H)+'</main></body></html>')
    print(n,'tēmas html',sum(len(t[4]) for g in G for t in g[1]))
