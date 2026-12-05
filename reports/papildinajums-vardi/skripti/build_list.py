import json,re
G=json.load(open('goethe_vs_app.json'))
N=json.load(open('new1402.json'))
R=json.load(open('check10k_g.json'))
excl=set(open('excl.txt').read().split())
rk={r[1]:r for r in R}
D=json.load(open('appdump.json'))
voc=set()
def norm(w):
    w=w.strip(); w=re.sub(r'^(sich|der|die|das)\s+','',w); w=re.sub(r'\s*\(.*?\)','',w); return w.lower()
for lv in ['a1','a2','b1','b2','c1','c2']:
    for x in D[lv]:
        for p in re.split(r'[/,;]',x['de']): voc.add(norm(p))
MAP={'woche':'Woche','währungen':'Währung','Farben':'Farbe','Länder':'Land','Nationalitäten':'Nationalität','Jahreszeiten':'Jahreszeit','Abkürzungen':'Abkürzung','Berufe':'Beruf','Feiertage':'Feiertag','bäckt':'backen','ändert':'ändern','drückt':'drücken','fror':'frieren','frühstückt':'frühstücken','hagelt':'hageln','löst':'lösen','dieWissenschaftlerin':None,'Firmen':'Firma','Konten':'Konto','Museen':'Museum','Früchte':'Frucht','Hinweise':'Hinweis','Fachleute':None,'Berlin':None,'ter':None,'tut':'tun','gewesen':'sein','gezogen':'ziehen','gestorben':'sterben','gefahren':'fahren','geflossen':'fließen','gefunden':'finden','gesessen':'sitzen','gesungen':'singen','getrieben':'treiben','dich':None,'ihm':None,'ihn':None,'allen':'alle','jede':'jeder','jedes':'jeder','Ihre':None,'meisten':None,'muss':'müssen','musste':'müssen','Pizzen':'Pizza','Risiken':'Risiko','Säle':'Saal','Stadien':'Stadion','Studien':'Studie','Themen':'Thema','Viren':'Virus','Zentren':'Zentrum','Währungen':'Währung','schminkt':'schminken','schätzt':'schätzen','surft':'surfen','wählt':'wählen','wählte':'wählen','übertreibt':'übertreiben','übertrieb':'übertreiben','übertrug':'übertragen','überträgt':'übertragen','umgezogen':'umziehen','viele':'viel','welche':'welcher','welches':'welcher','wenige':'wenig','Visa':'Visum','Senioren':'Senior','rasiert':'rasieren','Stiege':None,'parkieren':None,'Reception':None,'Mobilbox':None,'Schi':'Ski','Nazi':None,'Kfz':None,'Pkw':None,'Lkw':None,'tschüs':None,'umgebracht':None,'mitgebracht':None,'befohlen':None,'hergebracht':None,'eingefallen':None,'erzogen':None,'erschienen':None,'ertrunken':None,'angefasst':None,'durchgedreht':None,'Koks':None,'Ausschalten':None,'Abi':None,'Uni':None}
out=[];seen=set()
def add(w,lvl,src,rank,art='',pl='',pos='',ex=None):
    if w in MAP:
        if MAP[w] is None: return
        w=MAP[w]; rank=''; art=''; pl=''; pos=''
    k=w.lower()
    if k in seen or k in voc or w in (excl if ex is None else ex): return
    seen.add(k); out.append(dict(de=w,level=lvl,src=src,rank=rank,art=art,pl=pl,pos=pos))
for g in sorted(G,key=lambda g:(['A1','A2','B1'].index(g[1]),g[0].lower())):
    if g[4] or g[2]=='kartīte': continue
    r=rk.get(g[0]); add(g[0],g[1],'Goethe '+g[1]+(' + biežums' if r else ''),g[3] or '',r[2] if r else '',r[3] if r else '',r[4] if r else '',ex={'Indianer','Phantasie','Alptraum','Neger','Zigeuner'})
ng=len(out)
for x,_ in N:
    if len(out)>=1402: break
    add(x['w'],x['lvl'],'biežums',x['rank'],x['art'],x['pl'],x['pos'])
print('Goethe:',ng,'kopā:',len(out))
import collections; print(collections.Counter(o['level'] for o in out))
json.dump(out,open('jaunie1402.json','w'),ensure_ascii=False,indent=0)
