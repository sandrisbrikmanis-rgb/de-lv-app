import json,re,os,sys,urllib.parse
src=open('/home/claude/goethe_scripts/duden_fetch.py').read().split('res={}')[0]; exec(src)
rp=open('/home/claude/goethe_scripts/duden_reparse.py').read()
exec(rp.split('res=json.load')[0].split("exec(src)")[1])
PICK=dict(x.split('=') for x in '''Baby=Baby Deutsche=Frau Finne=Einwohner geschlossen=verschlossen kriegen=erhalten man=jemand Mexiko=Staat minus=Adverb plus=Adverb später=kuenftig_irgendwann außer=Praeposition buchen=eintragen_reservieren Europa=Kontinent Hamburger=Speise Luxemburger=Einwohner Schweizer=Einwohner Star=Beruehmtheit Suppe=Speise_Gericht_Bruehe vorn=vor_den wirklich=tatsaechlich_eigentlich Zelt=Konstruktion Zettel=Blatt absolut=Adverb Alphabet=Abc Ausdruck=Bezeichnung ausschließlich=Adverb_nur Azubi=Auszubildender einschließlich=inklusive_samt_nebst Fantasie=Einbildung_Traum Golf=Spiel inklusive=inbegriffen_mit Laster=LKW Lift=Fahrstuhl Medien=Informationsvermittlung Müsli=Speise okay=in_Ordnung_bestaetigt Plastik=Material Snack=Imbiss speziell=besonders_individuell_markant Terminal=Gebaeude tippen=beruehren Tram=Straszenbahn zukünftig=demnaechst_kuenftig wollen=moechten_wuenschen Wolf=Tier Euro=Waehrung verziehen=verformen_verbiegen Info=Information Berliner=Einwohner verloren=Partizip_von_verlieren Papa=Vater offensichtlich=deutlich hinterlassen=vererben entschieden=eindeutig Scherz=Spasz Tausend=Menge englisch=Sprache Knast=Gefaengnis durchsuchen=durchsucht Riese=Gestalt West=Himmelsrichtung betreten=Verb anstatt=Praeposition unterliegen=unterlegen albern=schlicht_Adjektiv umlegen=umgelegt Diamant=Edelstein Bestie=Raubtier Pool=Schwimmbecken durchziehen=durchgezogen verwunden=verletzen Medium=Vermittler Bande=Truppe Abdruck=zu_abdruecken ansonsten=Adverb Coach=Trainer Single=Person Biest=Tier Koma=Bewusstlosigkeit Kutsche=Pferdewagen Wurm=Kriechtier Herzog=Adliger Tattoo=Taetowierung verdorben=Adjektiv Marsch=Wanderung Kombination=Verknuepfung Perle=Schmuck Bock=Tier Kater=Tier Echo=Widerhall Check=Ueberpruefung kassieren=einfordern Karre=Fahrzeug Wende=Kehre zerrissen=gespalten_uneins Pony=Pferd Pest=Krankheit Parade=Aufmarsch ausrasten=durchdrehen'''.split())
res=json.load(open('/tmp/duden/res.json'))
for w,suf in PICK.items():
    if w not in res: continue
    alt=[a for a in res[w].get('alts',[]) if a.endswith('_'+suf) or a==suf]
    if not alt: print('no alt',w); continue
    a=alt[0]; s=get('https://www.duden.de/rechtschreibung/'+a,a+'.html')
    if not s: print('fail',w); continue
    r=res[w]; r.update(parse(s)); pl,g=plural2(s)
    if pl: r['plural']=pl
    r['grammatik']=g[:200]; r['url']='https://www.duden.de/rechtschreibung/'+a; r['homonym']=a
json.dump(res,open('/tmp/duden/res.json','w'),ensure_ascii=False); print('ok')
